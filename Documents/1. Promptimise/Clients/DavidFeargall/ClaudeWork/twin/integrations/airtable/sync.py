"""Orchestrates periodic sync from Airtable to local cache."""

from datetime import datetime, timedelta

import structlog

from .cache import AirtableCache
from .client import AirtableClient
from .tables import HIGH_CHANGE_TABLES, Table

log = structlog.get_logger()


class AirtableSync:
    """Orchestrates periodic sync from Airtable to local cache."""

    def __init__(self, client: AirtableClient, cache: AirtableCache, settings):
        self._client = client
        self._cache = cache
        self._settings = settings

    async def full_sync(self) -> dict:
        """Full sync all 7 tables. Returns {table: record_count}."""
        results = {}
        for table in Table:
            count = await self.sync_table(table)
            results[table.value] = count
        log.info("full_sync_complete", results=results)
        return results

    async def incremental_sync(self) -> dict:
        """Sync only records modified since last sync.

        HIGH_CHANGE_TABLES are synced on the 2h interval.
        STABLE_TABLES are only synced on the 4h interval (i.e., when
        enough time has passed since their last sync).
        """
        results = {}
        now = datetime.utcnow()

        for table in Table:
            last_sync_str = self._cache.get_last_sync(table)
            if last_sync_str is None:
                # Never synced — do a full pull for this table
                count = await self.sync_table(table)
                results[table.value] = count
                continue

            last_sync = datetime.fromisoformat(last_sync_str)

            if table in HIGH_CHANGE_TABLES:
                interval = timedelta(seconds=self._settings.high_change_sync_interval)
            else:
                interval = timedelta(seconds=self._settings.stable_sync_interval)

            if now - last_sync < interval:
                log.debug("incremental_skip", table=table.value, reason="not due yet")
                continue

            count = await self.sync_table(table, since=last_sync_str)
            results[table.value] = count

        log.info("incremental_sync_complete", results=results)
        return results

    async def sync_table(self, table: Table, since: str | None = None) -> int:
        """Sync a single table. Returns record count.

        If `since` is provided, only fetches records modified after that ISO timestamp
        using LAST_MODIFIED_TIME() filterByFormula.
        """
        formula = None
        if since:
            formula = f"LAST_MODIFIED_TIME() > '{since}'"

        records = await self._client.list_records(table, formula=formula)
        if records:
            self._cache.upsert_records(table, records)

        log.info(
            "sync_table_complete",
            table=table.value,
            record_count=len(records),
            incremental=since is not None,
        )
        return len(records)
