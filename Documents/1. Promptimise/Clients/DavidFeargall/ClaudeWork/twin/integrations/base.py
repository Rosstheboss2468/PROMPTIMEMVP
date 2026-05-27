"""Base classes for all integration connectors."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

import structlog

log = structlog.get_logger()


class WritePermission(str, Enum):
    AUTONOMOUS = "autonomous"
    GATED = "gated"
    DRAFT_ONLY = "draft_only"
    BLOCKED = "blocked"


@dataclass
class WritePayload:
    """A proposed write to an external system, pending approval."""
    connector_name: str
    operation: str  # e.g. "update_record", "create_draft", "publish_post"
    target: str  # e.g. table name, endpoint
    record_id: str | None = None
    fields: dict[str, Any] = field(default_factory=dict)
    old_values: dict[str, Any] = field(default_factory=dict)
    rationale: str = ""
    created_at: datetime = field(default_factory=datetime.utcnow)
    approved: bool = False
    approved_at: datetime | None = None
    executed: bool = False


class ApprovalGate:
    """Enforces the trust model — no write executes without approval."""

    def __init__(self):
        self._pending: list[WritePayload] = []

    def submit(self, payload: WritePayload) -> str:
        """Submit a write for approval. Returns a payload ID."""
        self._pending.append(payload)
        payload_id = f"wp_{len(self._pending)}_{payload.connector_name}"
        log.info("write_submitted", connector=payload.connector_name,
                 operation=payload.operation, target=payload.target)
        return payload_id

    def approve(self, index: int) -> WritePayload:
        """Approve a pending write."""
        payload = self._pending[index]
        payload.approved = True
        payload.approved_at = datetime.utcnow()
        log.info("write_approved", connector=payload.connector_name,
                 operation=payload.operation)
        return payload

    def get_pending(self) -> list[WritePayload]:
        return [p for p in self._pending if not p.approved]


class IntegrationClient(ABC):
    """Base class for all external system connectors."""

    name: str
    write_permission: WritePermission

    def __init__(self, approval_gate: ApprovalGate):
        self._gate = approval_gate

    @abstractmethod
    async def health_check(self) -> bool:
        """Check if the external system is reachable."""
        ...

    async def _submit_write(self, operation: str, target: str,
                            fields: dict, old_values: dict | None = None,
                            record_id: str | None = None,
                            rationale: str = "") -> WritePayload:
        """Submit a write through the approval gate."""
        if self.write_permission == WritePermission.BLOCKED:
            raise PermissionError(f"{self.name}: write operations are blocked")

        payload = WritePayload(
            connector_name=self.name,
            operation=operation,
            target=target,
            record_id=record_id,
            fields=fields,
            old_values=old_values or {},
            rationale=rationale,
        )

        if self.write_permission == WritePermission.AUTONOMOUS:
            payload.approved = True
            payload.approved_at = datetime.utcnow()
        else:
            self._gate.submit(payload)

        return payload
