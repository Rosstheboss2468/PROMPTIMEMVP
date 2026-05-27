"""Airtable REST API client with rate limiting and approval gate."""

from typing import Any

import httpx
import structlog
from tenacity import retry, stop_after_attempt, wait_exponential

from ..base import ApprovalGate, IntegrationClient, WritePermission
from .tables import (
    Table,
    EXPECTED_FIELD_COUNTS,
    COMPANY_KEY_FIELDS,
    CANDIDATE_MATCHING_FIELDS,
    CLIENT_KEY_FIELDS,
    DEAL_KEY_FIELDS,
    INDUSTRY_TAG_FIELDS,
    POSITION_KEY_FIELDS,
    WAVE_KEY_FIELDS,
)

log = structlog.get_logger()

AIRTABLE_API_URL = "https://api.airtable.com/v0"
RATE_LIMIT_DELAY = 0.2  # 5 req/sec = 200ms between requests


class AirtableClient(IntegrationClient):
    """Connector for Airtable base app0P2B4Nmqp1QMQN."""

    name = "airtable"
    write_permission = WritePermission.GATED

    def __init__(self, pat: str, base_id: str, approval_gate: ApprovalGate):
        super().__init__(approval_gate)
        self._pat = pat
        self._base_id = base_id
        self._http = httpx.AsyncClient(
            base_url=f"{AIRTABLE_API_URL}/{base_id}",
            headers={"Authorization": f"Bearer {pat}"},
            timeout=30.0,
        )

    async def health_check(self) -> bool:
        try:
            resp = await self._http.get(f"/{Table.POSITIONS.value}", params={"maxRecords": 1})
            return resp.status_code == 200
        except httpx.HTTPError:
            return False

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
    async def list_records(
        self,
        table: Table,
        fields: list[str] | None = None,
        formula: str | None = None,
        max_records: int | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch records from a table with optional filtering."""
        records = []
        params: dict[str, Any] = {}
        if fields:
            params["fields[]"] = fields
        if formula:
            params["filterByFormula"] = formula
        if max_records:
            params["maxRecords"] = max_records

        offset = None
        while True:
            if offset:
                params["offset"] = offset

            resp = await self._http.get(f"/{table.value}", params=params)
            resp.raise_for_status()
            data = resp.json()

            records.extend(data.get("records", []))
            offset = data.get("offset")
            if not offset:
                break

            log.debug("airtable_paginating", table=table.value, records_so_far=len(records))

        log.info("airtable_list", table=table.value, count=len(records))
        return records

    async def get_record(self, table: Table, record_id: str) -> dict[str, Any]:
        """Fetch a single record by ID."""
        resp = await self._http.get(f"/{table.value}/{record_id}")
        resp.raise_for_status()
        return resp.json()

    async def update_record(
        self,
        table: Table,
        record_id: str,
        fields: dict[str, Any],
        old_values: dict[str, Any] | None = None,
        rationale: str = "",
    ):
        """Submit a record update through the approval gate."""
        payload = await self._submit_write(
            operation="update_record",
            target=table.value,
            record_id=record_id,
            fields=fields,
            old_values=old_values,
            rationale=rationale,
        )
        return payload

    async def execute_approved_write(self, record_id: str, table: Table, fields: dict):
        """Execute a write that has been approved. Called after approval gate clears."""
        resp = await self._http.patch(
            f"/{table.value}/{record_id}",
            json={"fields": fields},
        )
        resp.raise_for_status()
        log.info("airtable_write_executed", table=table.value, record_id=record_id)
        return resp.json()

    async def validate_schema(self) -> dict:
        """Fetch live schema from Airtable metadata API and compare against expected field counts.

        Uses GET /meta/bases/{base_id}/tables which requires the schema.bases:read PAT scope.
        Returns {table_name: {"expected": N, "actual": M, "status": "ok"|"mismatch", "missing_key_fields": [...]}}.
        """
        # Key fields lookup per table
        key_fields_map = {
            Table.ALL_COMPANIES: COMPANY_KEY_FIELDS,
            Table.CANDIDATES: CANDIDATE_MATCHING_FIELDS,
            Table.CLIENTS: CLIENT_KEY_FIELDS,
            Table.POSITIONS: POSITION_KEY_FIELDS,
            Table.WAVES: WAVE_KEY_FIELDS,
            Table.DEALS: DEAL_KEY_FIELDS,
            Table.INDUSTRY_TAGS: INDUSTRY_TAG_FIELDS,
        }

        # Metadata API uses a different base URL than the records API
        meta_url = f"https://api.airtable.com/v0/meta/bases/{self._base_id}/tables"
        resp = await self._http.get(
            meta_url,
            headers={"Authorization": f"Bearer {self._pat}"},
        )
        resp.raise_for_status()
        meta_tables = resp.json().get("tables", [])

        # Build lookup: table name -> list of field names
        actual_schema: dict[str, list[str]] = {}
        for t in meta_tables:
            actual_schema[t["name"]] = [f["name"] for f in t.get("fields", [])]

        results = {}
        for table in Table:
            expected_count = EXPECTED_FIELD_COUNTS.get(table, 0)
            actual_fields = actual_schema.get(table.value, [])
            actual_count = len(actual_fields)
            status = "ok" if actual_count == expected_count else "mismatch"

            # Check which key fields are missing
            required_fields = key_fields_map.get(table, [])
            missing = [f for f in required_fields if f not in actual_fields]

            results[table.value] = {
                "expected": expected_count,
                "actual": actual_count,
                "status": status,
                "missing_key_fields": missing,
            }

        log.info("schema_validated", results=results)
        return results

    async def close(self):
        await self._http.aclose()
