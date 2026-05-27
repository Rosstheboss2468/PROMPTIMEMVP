"""Local read cache for Airtable data — SQLite-backed, disposable."""

import json
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Any

import structlog

from .tables import Table

log = structlog.get_logger()

DEFAULT_CACHE_PATH = Path("data/cache.db")


class AirtableCache:
    """Local SQLite cache for Airtable table snapshots.

    This is a read-only cache. It is disposable — rebuilt from Airtable on restart.
    It is NOT the source of truth. Airtable is.
    """

    def __init__(self, db_path: Path = DEFAULT_CACHE_PATH):
        db_path.parent.mkdir(parents=True, exist_ok=True)
        self._conn = sqlite3.connect(str(db_path))
        self._conn.row_factory = sqlite3.Row
        self._init_schema()

    def _init_schema(self):
        self._conn.executescript("""
            CREATE TABLE IF NOT EXISTS records (
                table_name TEXT NOT NULL,
                record_id TEXT NOT NULL,
                fields TEXT NOT NULL,
                synced_at TEXT NOT NULL,
                PRIMARY KEY (table_name, record_id)
            );
            CREATE TABLE IF NOT EXISTS sync_log (
                table_name TEXT NOT NULL,
                synced_at TEXT NOT NULL,
                record_count INTEGER NOT NULL
            );
            CREATE INDEX IF NOT EXISTS idx_records_table ON records(table_name);
        """)
        self._conn.commit()

    def upsert_records(self, table: Table, records: list[dict[str, Any]]):
        """Upsert records from an Airtable sync."""
        now = datetime.utcnow().isoformat()
        rows = [
            (table.value, r["id"], json.dumps(r.get("fields", {})), now)
            for r in records
        ]
        self._conn.executemany(
            "INSERT OR REPLACE INTO records (table_name, record_id, fields, synced_at) VALUES (?, ?, ?, ?)",
            rows,
        )
        self._conn.execute(
            "INSERT INTO sync_log (table_name, synced_at, record_count) VALUES (?, ?, ?)",
            (table.value, now, len(records)),
        )
        self._conn.commit()
        log.info("cache_upserted", table=table.value, count=len(records))

    def query(self, table: Table, field_filters: dict[str, Any] | None = None) -> list[dict]:
        """Query cached records with optional field-level filters."""
        cursor = self._conn.execute(
            "SELECT record_id, fields FROM records WHERE table_name = ?",
            (table.value,),
        )
        results = []
        for row in cursor:
            fields = json.loads(row["fields"])
            if field_filters:
                match = all(
                    self._field_matches(fields.get(k), v)
                    for k, v in field_filters.items()
                )
                if not match:
                    continue
            results.append({"id": row["record_id"], "fields": fields})
        return results

    @staticmethod
    def _field_matches(field_value: Any, filter_value: Any) -> bool:
        """Check if a field value matches a filter. Supports contains for lists/strings."""
        if field_value is None:
            return False
        if isinstance(field_value, list):
            return filter_value in field_value
        if isinstance(field_value, str) and isinstance(filter_value, str):
            return filter_value.lower() in field_value.lower()
        return field_value == filter_value

    def get_last_sync(self, table: Table) -> str | None:
        cursor = self._conn.execute(
            "SELECT synced_at FROM sync_log WHERE table_name = ? ORDER BY synced_at DESC LIMIT 1",
            (table.value,),
        )
        row = cursor.fetchone()
        return row["synced_at"] if row else None

    def record_count(self, table: Table) -> int:
        cursor = self._conn.execute(
            "SELECT COUNT(*) as cnt FROM records WHERE table_name = ?",
            (table.value,),
        )
        return cursor.fetchone()["cnt"]

    def close(self):
        self._conn.close()
