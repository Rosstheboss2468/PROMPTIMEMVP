"""Central agent — the orchestration loop."""

from dataclasses import dataclass, field
from datetime import datetime

import structlog

from twin.config import EntityContext, Settings
from twin.integrations.base import ApprovalGate
from twin.integrations.airtable import AirtableClient, AirtableCache
from twin.llm_gateway import LLMGateway
from .entity_resolver import EntityResolver

log = structlog.get_logger()


@dataclass
class Turn:
    """A single conversation turn."""
    role: str  # "user" or "assistant"
    content: str
    entity_context: EntityContext
    timestamp: datetime = field(default_factory=datetime.utcnow)


class Agent:
    """Feargall's Digital Twin — central orchestration.

    Receives user intent (voice or text), resolves entity context,
    plans tool calls, executes workflows, enforces trust policy.
    """

    def __init__(self, settings: Settings):
        self._settings = settings
        self._entity_resolver = EntityResolver()
        self._approval_gate = ApprovalGate()
        self._history: list[Turn] = []

        # Initialize core components
        self._llm = LLMGateway(
            api_key=settings.anthropic_api_key,
            default_model=settings.default_model,
            complex_model=settings.complex_model,
        )
        self._airtable = AirtableClient(
            pat=settings.airtable_pat,
            base_id=settings.airtable_base_id,
            approval_gate=self._approval_gate,
        )
        self._cache = AirtableCache()

        log.info("agent_initialized", default_model=settings.default_model)

    @property
    def entity_context(self) -> EntityContext:
        return self._entity_resolver.current

    @property
    def pending_approvals(self) -> list:
        return self._approval_gate.get_pending()

    async def process(self, user_input: str) -> str:
        """Process a user message and return the agent's response."""
        # Step 1: Resolve entity context
        entity = self._entity_resolver.resolve(user_input)
        log.info("turn_start", entity=entity.value, input_preview=user_input[:100])

        # Step 2: Record user turn
        self._history.append(Turn(role="user", content=user_input, entity_context=entity))

        # Step 3: Build conversation context
        recent_history = self._format_history(last_n=10)

        # Step 4: Generate response via LLM
        prompt = f"{recent_history}\n\nUser: {user_input}"
        result = await self._llm.generate(
            prompt=prompt,
            entity_context=entity,
            use_complex_model=self._needs_complex_model(user_input),
        )

        response = result["content"]

        # Step 5: Record assistant turn
        self._history.append(Turn(role="assistant", content=response, entity_context=entity))

        log.info("turn_complete", entity=entity.value,
                 tokens_in=result["usage"]["input_tokens"],
                 tokens_out=result["usage"]["output_tokens"])

        return response

    async def approve_write(self, index: int) -> str:
        """Approve a pending write operation."""
        payload = self._approval_gate.approve(index)
        if payload.connector_name == "airtable" and payload.record_id:
            from twin.integrations.airtable.tables import Table
            table = Table(payload.target)
            result = await self._airtable.execute_approved_write(
                record_id=payload.record_id,
                table=table,
                fields=payload.fields,
            )
            payload.executed = True
            return f"Write executed: {payload.target} / {payload.record_id}"
        return f"Approved but execution not implemented for {payload.connector_name}"

    def _needs_complex_model(self, user_input: str) -> bool:
        """Use Opus for matching, advisory, and complex analysis."""
        complex_keywords = ["match", "suggest", "introduce", "connect", "advisory",
                           "mode 1", "mode 2", "mode 3", "mode 4", "mode 5", "mode 6",
                           "career advice", "positioning", "gtm"]
        return any(kw in user_input.lower() for kw in complex_keywords)

    def _format_history(self, last_n: int = 10) -> str:
        """Format recent conversation history for LLM context."""
        recent = self._history[-last_n:] if len(self._history) > last_n else self._history
        lines = []
        for turn in recent:
            prefix = "User" if turn.role == "user" else "Assistant"
            lines.append(f"{prefix}: {turn.content}")
        return "\n".join(lines)

    async def health_check(self) -> dict:
        """Check all system components."""
        checks = {
            "airtable": await self._airtable.health_check(),
            "llm_stats": self._llm.get_stats(),
            "entity_context": self._entity_resolver.current.value,
            "history_length": len(self._history),
            "pending_approvals": len(self.pending_approvals),
        }
        return checks

    async def shutdown(self):
        """Clean shutdown."""
        await self._airtable.close()
        self._cache.close()
        log.info("agent_shutdown")
