"""Morning briefing generator — builds the 6-lane daily briefing from live Airtable data.

Implements Block 2, Section 1 of the expanded BRD.
"""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Any

import structlog

from twin.integrations.airtable import AirtableCache, Table

log = structlog.get_logger()


class BriefingLane(str, Enum):
    FINANCE = "finance"
    SEARCH_STRATEGY = "search_strategy"
    BD_CLIENT = "bd_client"
    CONNECTIONS = "connections"
    DIN_DI_DIVF = "din_di_divf"
    PERSONAL = "personal"


@dataclass
class BriefingItem:
    """A single item in a briefing lane."""
    lane: BriefingLane
    title: str
    context: str
    suggested_action: str
    confidence: float  # 0-1
    source_record_id: str | None = None
    source_table: str | None = None
    urgency: str = "normal"  # normal, high, critical
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class Briefing:
    """Complete morning briefing — all 6 lanes."""
    generated_at: datetime
    lanes: dict[BriefingLane, list[BriefingItem]]

    @property
    def total_items(self) -> int:
        return sum(len(items) for items in self.lanes.values())

    def to_dict(self) -> dict:
        return {
            "generated_at": self.generated_at.isoformat(),
            "total_items": self.total_items,
            "lanes": {
                lane.value: [
                    {
                        "title": item.title,
                        "context": item.context,
                        "suggested_action": item.suggested_action,
                        "confidence": item.confidence,
                        "urgency": item.urgency,
                    }
                    for item in items
                ]
                for lane, items in self.lanes.items()
            },
        }


class BriefingGenerator:
    """Generates the morning briefing from cached Airtable data."""

    MAX_ITEMS_PER_LANE = 7

    def __init__(self, cache: AirtableCache):
        self._cache = cache

    def generate(self) -> Briefing:
        """Build the full 6-lane briefing."""
        log.info("briefing_generation_start")
        lanes = {
            BriefingLane.FINANCE: self._build_finance_lane(),
            BriefingLane.SEARCH_STRATEGY: self._build_search_strategy_lane(),
            BriefingLane.BD_CLIENT: self._build_bd_client_lane(),
            BriefingLane.CONNECTIONS: self._build_connections_lane(),
            BriefingLane.DIN_DI_DIVF: self._build_din_di_divf_lane(),
            BriefingLane.PERSONAL: self._build_personal_lane(),
        }
        briefing = Briefing(generated_at=datetime.utcnow(), lanes=lanes)
        log.info("briefing_generation_complete", total_items=briefing.total_items)
        return briefing

    def _build_finance_lane(self) -> list[BriefingItem]:
        """Finance lane: pipeline health, net forecast, stalled positions."""
        items = []
        positions = self._cache.query(Table.POSITIONS)

        active = [p for p in positions if p["fields"].get("Status") in ("Active", "active", None)]

        # Sort by net forecast descending
        active.sort(key=lambda p: float(p["fields"].get("Net forecast", 0) or 0), reverse=True)

        # Top 3 by net forecast
        for pos in active[:3]:
            f = pos["fields"]
            items.append(BriefingItem(
                lane=BriefingLane.FINANCE,
                title=f.get("Position Name", "Unknown Position"),
                context=f"Net forecast: ${f.get('Net forecast', 0):,.0f} | Prob: {f.get('Close Probability', 0)}%",
                suggested_action="Review pipeline progress",
                confidence=0.9,
                source_record_id=pos["id"],
                source_table=Table.POSITIONS.value,
            ))

        # TODO: Stalled positions (14+ days unchanged)
        # TODO: Retainer overdue (30+ days, not paid)
        # TODO: Week-over-week net forecast delta

        return items[:self.MAX_ITEMS_PER_LANE]

    def _build_search_strategy_lane(self) -> list[BriefingItem]:
        """Search strategy lane: waves pending review, sourcing health."""
        items = []
        waves = self._cache.query(Table.WAVES, {"Review status": "Owner TO Start"})

        for wave in waves:
            f = wave["fields"]
            items.append(BriefingItem(
                lane=BriefingLane.SEARCH_STRATEGY,
                title=f"Wave pending review: {f.get('Search / proj status', 'Unknown')}",
                context=f"Pool: {f.get('#infolder', 0)} candidates",
                suggested_action="Review wave and provide feedback",
                confidence=0.95,
                source_record_id=wave["id"],
                source_table=Table.WAVES.value,
                urgency="high",
            ))

        # Missing company queue count
        missing = self._cache.query(Table.CANDIDATES, {"Check firm flag": True})
        if len(missing) > 20:
            items.append(BriefingItem(
                lane=BriefingLane.SEARCH_STRATEGY,
                title=f"Missing-company queue: {len(missing)} records",
                context="Candidates with unlinked employer records — no tag inheritance",
                suggested_action="Assign Joel cleanup batch",
                confidence=0.8,
                urgency="normal",
            ))

        return items[:self.MAX_ITEMS_PER_LANE]

    def _build_bd_client_lane(self) -> list[BriefingItem]:
        """BD/Client lane: follow-ups due, prospect outreach."""
        items = []
        clients = self._cache.query(Table.CLIENTS)
        today = datetime.utcnow().strftime("%Y-%m-%d")

        for client in clients:
            f = client["fields"]
            next_fu = f.get("Next FU date", "")
            if next_fu and next_fu <= today:
                items.append(BriefingItem(
                    lane=BriefingLane.BD_CLIENT,
                    title=f"Follow-up due: {f.get('Client_ID', 'Unknown')}",
                    context=f"Priority: {f.get('PriorityBD', 'N/A')} | Last contact: {f.get('Last FU date', 'N/A')}",
                    suggested_action="Draft follow-up email",
                    confidence=0.9,
                    source_record_id=client["id"],
                    source_table=Table.CLIENTS.value,
                    urgency="high" if (f.get("PriorityBD") or 0) >= 7 else "normal",
                ))

        items.sort(key=lambda i: i.urgency == "high", reverse=True)
        return items[:self.MAX_ITEMS_PER_LANE]

    def _build_connections_lane(self) -> list[BriefingItem]:
        """Connections lane: cross-entity match suggestions. Phase 2 implementation."""
        # TODO: Run matching engine nightly, surface top 1-3 connections
        return []

    def _build_din_di_divf_lane(self) -> list[BriefingItem]:
        """DIN/DI/DIVF lane: entity-specific items. Phase 2-3 implementation."""
        # TODO: DIN project milestones, DI event follow-ups, DIVF email triage
        return []

    def _build_personal_lane(self) -> list[BriefingItem]:
        """Personal lane: social, events, logistics. Phase 3 implementation."""
        # TODO: Calendar events, social follow-ups, content curation
        return []
