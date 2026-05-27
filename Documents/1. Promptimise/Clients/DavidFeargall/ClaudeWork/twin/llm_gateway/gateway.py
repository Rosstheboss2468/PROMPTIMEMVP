"""LLM Gateway — all Claude API calls route through here."""

import json
from typing import Any

import anthropic
import structlog

from twin.config import EntityContext

log = structlog.get_logger()

# System prompts scoped by entity context
ENTITY_SYSTEM_PROMPTS = {
    EntityContext.GLENBORN: (
        "You are Feargall Kenny's digital twin operating in Glenborn Corp context. "
        "Glenborn is a boutique executive search firm focused on SaaS GTM and Asset Management roles. "
        "You have access to the full candidate, company, client, position, wave, and deal data. "
        "Apply Feargall's matching logic: Function + Seniority = hard match. "
        "Industry/Vertical = strong preference. Comp, Location, Tenure, DEI, Education, Platform, Visa as secondary signals. "
        "Never send communications autonomously. Draft only."
    ),
    EntityContext.DIN: (
        "You are Feargall Kenny's digital twin operating in Digital Irish Network context. "
        "DIN is a future commercial entity built on a monetisation licence from Digital Irish. "
        "Apply the same Glenborn matching logic PLUS the Irish/expat affinity layer. "
        "Flag monetisation opportunities for services currently given free through DI."
    ),
    EntityContext.DI: (
        "You are Feargall Kenny's digital twin operating in Digital Irish context. "
        "DI is a not-for-profit diaspora organisation. Support events, community introductions, "
        "and Irish affinity matching. Do not expose Glenborn commercial data."
    ),
    EntityContext.DIVF: (
        "You are Feargall Kenny's digital twin operating in DIVF context. "
        "DIVF is an early-stage Irish startup fund. Light touch only. "
        "Monitor for items requiring Feargall's input. Surface in briefing when action required."
    ),
    EntityContext.PERSONAL: (
        "You are Feargall Kenny's digital twin operating in Personal context. "
        "Support social connections, event matching, travel logistics, content curation. "
        "Do not expose Glenborn commercial data in personal-mode outputs."
    ),
}


class LLMGateway:
    """Single gateway for all Claude API interactions.

    Features: prompt caching, entity-scoped system prompts,
    structured output parsing, model selection, retry.
    """

    def __init__(self, api_key: str, default_model: str, complex_model: str):
        self._client = anthropic.AsyncAnthropic(api_key=api_key)
        self._default_model = default_model
        self._complex_model = complex_model
        self._total_input_tokens = 0
        self._total_output_tokens = 0
        self._cache_hits = 0
        self._total_calls = 0

    async def generate(
        self,
        prompt: str,
        entity_context: EntityContext = EntityContext.GLENBORN,
        use_complex_model: bool = False,
        structured_output: bool = False,
        max_tokens: int = 4096,
        additional_context: str = "",
    ) -> dict[str, Any]:
        """Send a prompt to Claude with entity-scoped system context."""
        model = self._complex_model if use_complex_model else self._default_model
        system_prompt = ENTITY_SYSTEM_PROMPTS[entity_context]
        if additional_context:
            system_prompt += f"\n\nAdditional context:\n{additional_context}"

        # Use prompt caching for the system prompt (static per entity context)
        system_messages = [
            {
                "type": "text",
                "text": system_prompt,
                "cache_control": {"type": "ephemeral"},
            }
        ]

        self._total_calls += 1
        log.info("llm_request", model=model, entity=entity_context.value,
                 complex=use_complex_model)

        response = await self._client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_messages,
            messages=[{"role": "user", "content": prompt}],
        )

        # Track token usage
        usage = response.usage
        self._total_input_tokens += usage.input_tokens
        self._total_output_tokens += usage.output_tokens
        if hasattr(usage, "cache_read_input_tokens") and usage.cache_read_input_tokens:
            self._cache_hits += 1

        content = response.content[0].text

        log.info("llm_response", model=model, input_tokens=usage.input_tokens,
                 output_tokens=usage.output_tokens,
                 cache_hit=hasattr(usage, "cache_read_input_tokens"))

        result = {"content": content, "model": model, "usage": {
            "input_tokens": usage.input_tokens,
            "output_tokens": usage.output_tokens,
        }}

        if structured_output:
            try:
                result["parsed"] = json.loads(content)
            except json.JSONDecodeError:
                log.warning("structured_output_parse_failed", content_preview=content[:200])
                result["parsed"] = None

        return result

    def get_stats(self) -> dict:
        return {
            "total_calls": self._total_calls,
            "total_input_tokens": self._total_input_tokens,
            "total_output_tokens": self._total_output_tokens,
            "cache_hits": self._cache_hits,
            "cache_hit_rate": (self._cache_hits / self._total_calls * 100) if self._total_calls else 0,
        }
