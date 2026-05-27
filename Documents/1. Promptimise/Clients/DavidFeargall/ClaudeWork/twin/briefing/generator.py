"""Morning briefing generator — builds the 6-lane daily briefing from live Airtable data.

Implements Block 2, Section 1 of the expanded BRD.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from typing import Any

import structlog

from twin.integrations.airtable import AirtableCache, Table

log = structlog.get_logger()

LANE_HEADERS: dict[str, tuple[str, str]] = {
    "finance": ("\U0001f4ca", "FINANCE"),
    "search_strategy": ("\U0001f50e", "SEARCH STRATEGY"),
    "bd_client": ("\U0001f91d", "BD/CLIENT"),
    "connections": ("\U0001f517", "CONNECTIONS"),
    "din_di_divf": ("\U0001f1ee\U0001f1ea", "DIN/DI/DIVF"),
    "personal": ("\U0001f464", "PERSONAL"),
}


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

    def format_text(self) -> str:
        """Format the briefing as readable text for CLI / voice output."""
        date_str = self.generated_at.strftime("%B %d, %Y")
        lines: list[str] = [
            f"=== MORNING BRIEFING \u2014 {date_str} ===",
            "",
        ]

        lane_order = [
            BriefingLane.FINANCE,
            BriefingLane.SEARCH_STRATEGY,
            BriefingLane.BD_CLIENT,
            BriefingLane.CONNECTIONS,
            BriefingLane.DIN_DI_DIVF,
            BriefingLane.PERSONAL,
        ]

        for lane in lane_order:
            items = self.lanes.get(lane, [])
            emoji, label = LANE_HEADERS[lane.value]
            lines.append(f"{emoji} {label} ({len(items)} item{'s' if len(items) != 1 else ''})")

            if not items:
                lines.append("  No items.")
            else:
                for item in items:
                    urgency_tag = f"[{item.urgency.upper()}]"
                    lines.append(f"  {urgency_tag} {item.title}")
                    lines.append(f"    {item.context}")
                    lines.append(f"    \u2192 {item.suggested_action}")
                    lines.append("")

            lines.append("")

        lines.append(f"Total items: {self.total_items}")
        return "\n".join(lines)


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

    @classmethod
    def generate_sample(cls) -> Briefing:
        """Create a realistic sample briefing with hardcoded data for design review (BB-04)."""
        now = datetime.utcnow()

        finance_items = [
            BriefingItem(
                lane=BriefingLane.FINANCE,
                title="VP Sales | Acme Corp | NYC",
                context="Net forecast: $45,000 | Prob: 80%",
                suggested_action="Review pipeline progress",
                confidence=0.9,
                source_record_id="rec_sample_001",
                source_table="Positions",
                urgency="high",
            ),
            BriefingItem(
                lane=BriefingLane.FINANCE,
                title="CRO | TechScale Ltd | London",
                context="Net forecast: $62,000 | Prob: 60%",
                suggested_action="Follow up on shortlist presentation",
                confidence=0.85,
                source_record_id="rec_sample_002",
                source_table="Positions",
            ),
            BriefingItem(
                lane=BriefingLane.FINANCE,
                title="STALLED: Head of Ops | Nexion Group | Dublin",
                context="Active 22 days with no deal activity. Net forecast: $28,000",
                suggested_action="Check in with client on timeline",
                confidence=0.75,
                source_record_id="rec_sample_003",
                source_table="Positions",
                urgency="high",
            ),
            BriefingItem(
                lane=BriefingLane.FINANCE,
                title="Retainer overdue: CFO Search | Emerald Ventures",
                context="Position opened 38 days ago. Retainer not yet received.",
                suggested_action="Send retainer reminder to billing contact",
                confidence=0.95,
                source_record_id="rec_sample_004",
                source_table="Positions",
                urgency="critical",
            ),
        ]

        search_items = [
            BriefingItem(
                lane=BriefingLane.SEARCH_STRATEGY,
                title="Wave pending review: VP Sales | Acme Corp W3",
                context="Pool: 42 candidates | 8 new since last review",
                suggested_action="Review wave and provide feedback",
                confidence=0.95,
                source_record_id="rec_sample_010",
                source_table="Waves",
                urgency="high",
            ),
            BriefingItem(
                lane=BriefingLane.SEARCH_STRATEGY,
                title="Wave pending review: CRO | TechScale W1",
                context="Pool: 18 candidates | Initial sourcing round",
                suggested_action="Review wave and calibrate profile",
                confidence=0.9,
                source_record_id="rec_sample_011",
                source_table="Waves",
                urgency="high",
            ),
            BriefingItem(
                lane=BriefingLane.SEARCH_STRATEGY,
                title="Missing-company queue: 34 records",
                context="Candidates with unlinked employer records \u2014 no tag inheritance",
                suggested_action="Assign Joel cleanup batch",
                confidence=0.8,
            ),
        ]

        bd_items = [
            BriefingItem(
                lane=BriefingLane.BD_CLIENT,
                title="Follow-up due: Meridian Partners",
                context="Priority: 9/10 | Last contact: 2026-05-14",
                suggested_action="Draft follow-up email re: Q3 hiring plans",
                confidence=0.9,
                source_record_id="rec_sample_020",
                source_table="Clients",
                urgency="high",
            ),
            BriefingItem(
                lane=BriefingLane.BD_CLIENT,
                title="Follow-up due: Nordic Ventures",
                context="Priority: 7/10 | Last contact: 2026-05-20",
                suggested_action="Send intro deck and availability",
                confidence=0.85,
                source_record_id="rec_sample_021",
                source_table="Clients",
            ),
            BriefingItem(
                lane=BriefingLane.BD_CLIENT,
                title="Prospect signal: Galway BioTech",
                context="LinkedIn post mentions VP Ops departure",
                suggested_action="Reach out with capability intro",
                confidence=0.7,
            ),
        ]

        connections_items = [
            BriefingItem(
                lane=BriefingLane.CONNECTIONS,
                title="Match: Siobhan Kelly (DIN) \u2194 CRO search at TechScale",
                context="Former CRO at SaaS scale-up, Irish diaspora network, London-based",
                suggested_action="Introduce to TechScale search or add to long-list",
                confidence=0.82,
            ),
            BriefingItem(
                lane=BriefingLane.CONNECTIONS,
                title="Match: Declan Murphy (DIVF) \u2194 Meridian Partners",
                context="VC partner with portfolio overlap \u2014 3 shared sector tags",
                suggested_action="Forward Meridian intro to Declan",
                confidence=0.75,
            ),
        ]

        din_items = [
            BriefingItem(
                lane=BriefingLane.DIN_DI_DIVF,
                title="DIN: Annual summit planning \u2014 speaker confirmations due",
                context="3 speakers unconfirmed for June 15 event",
                suggested_action="Send confirmation reminders today",
                confidence=0.9,
                urgency="high",
            ),
            BriefingItem(
                lane=BriefingLane.DIN_DI_DIVF,
                title="DI: Cork Tech Week follow-up",
                context="12 new contacts from Tuesday panel \u2014 not yet in CRM",
                suggested_action="Import contacts and tag with event source",
                confidence=0.85,
            ),
            BriefingItem(
                lane=BriefingLane.DIN_DI_DIVF,
                title="DIVF: 4 flagged inbound emails",
                context="2 warm intros, 1 investment memo, 1 event invite",
                suggested_action="Triage and respond to warm intros first",
                confidence=0.8,
            ),
        ]

        personal_items = [
            BriefingItem(
                lane=BriefingLane.PERSONAL,
                title="Calendar: Lunch with Sean O'Brien \u2014 12:30pm",
                context="Shelbourne Hotel, Dublin. Quarterly catch-up.",
                suggested_action="Prep talking points on DIN expansion",
                confidence=1.0,
            ),
            BriefingItem(
                lane=BriefingLane.PERSONAL,
                title="Content: Irish Times op-ed draft due Friday",
                context="Topic: diaspora professional networks. 800 words.",
                suggested_action="Block 1hr writing time tomorrow AM",
                confidence=0.9,
            ),
        ]

        return Briefing(
            generated_at=now,
            lanes={
                BriefingLane.FINANCE: finance_items,
                BriefingLane.SEARCH_STRATEGY: search_items,
                BriefingLane.BD_CLIENT: bd_items,
                BriefingLane.CONNECTIONS: connections_items,
                BriefingLane.DIN_DI_DIVF: din_items,
                BriefingLane.PERSONAL: personal_items,
            },
        )

    def _build_finance_lane(self) -> list[BriefingItem]:
        """Finance lane: pipeline health, net forecast, stalled positions, retainer tracking."""
        items = []
        positions = self._cache.query(Table.POSITIONS)
        now = datetime.utcnow()
        stall_threshold = timedelta(days=14)
        retainer_threshold = timedelta(days=30)

        active = [p for p in positions if p["fields"].get("Status") in ("Active", "active", None)]

        # Sort by net forecast descending
        active.sort(key=lambda p: float(p["fields"].get("Net forecast", 0) or 0), reverse=True)

        # Top 3 by net forecast
        for pos in active[:3]:
            f = pos["fields"]
            items.append(BriefingItem(
                lane=BriefingLane.FINANCE,
                title=f.get("Position Name", "Unknown Position"),
                context=f"Net forecast: ${float(f.get('Net forecast', 0) or 0):,.0f} | Prob: {int(f.get('Close Probability', 0) or 0)}%",
                suggested_action="Review pipeline progress",
                confidence=0.9,
                source_record_id=pos["id"],
                source_table=Table.POSITIONS.value,
            ))

        # Stalled positions: active but no deal activity in 14+ days
        for pos in active:
            f = pos["fields"]
            # Check "Last Activity Date" if available; fall back to "Last Modified"
            # TODO: Confirm exact field name with Airtable schema — "Last Activity Date"
            # may be a formula field or may need to be derived from linked records.
            last_activity_str = (
                f.get("Last Activity Date")
                or f.get("Last Modified")
                or f.get("lastModifiedTime")
            )
            if not last_activity_str:
                continue
            try:
                last_activity = datetime.fromisoformat(
                    last_activity_str.replace("Z", "+00:00")
                ).replace(tzinfo=None)
            except (ValueError, AttributeError):
                continue

            if (now - last_activity) >= stall_threshold:
                net_forecast = float(f.get("Net forecast", 0) or 0)
                items.append(BriefingItem(
                    lane=BriefingLane.FINANCE,
                    title=f"STALLED: {f.get('Position Name', 'Unknown Position')}",
                    context=(
                        f"Active {(now - last_activity).days} days with no deal activity. "
                        f"Net forecast: ${net_forecast:,.0f}"
                    ),
                    suggested_action="Check in with client on timeline",
                    confidence=0.75,
                    source_record_id=pos["id"],
                    source_table=Table.POSITIONS.value,
                    urgency="high",
                ))

        # Retainer overdue: position 30+ days old with retainer not paid
        for pos in active:
            f = pos["fields"]
            retainer_paid = f.get("Retainer paid") or f.get("Retainer Paid")
            if retainer_paid:
                continue  # retainer is paid, skip

            # Determine position age from created date
            created_str = (
                f.get("Created Date")
                or f.get("Created")
                or f.get("createdTime")
                or pos.get("createdTime")
            )
            if not created_str:
                continue
            try:
                created = datetime.fromisoformat(
                    created_str.replace("Z", "+00:00")
                ).replace(tzinfo=None)
            except (ValueError, AttributeError):
                continue

            if (now - created) >= retainer_threshold:
                days_old = (now - created).days
                items.append(BriefingItem(
                    lane=BriefingLane.FINANCE,
                    title=f"Retainer overdue: {f.get('Position Name', 'Unknown Position')}",
                    context=f"Position opened {days_old} days ago. Retainer not yet received.",
                    suggested_action="Send retainer reminder to billing contact",
                    confidence=0.95,
                    source_record_id=pos["id"],
                    source_table=Table.POSITIONS.value,
                    urgency="critical",
                ))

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
                context="Candidates with unlinked employer records \u2014 no tag inheritance",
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
                    urgency="high" if int(f.get("PriorityBD") or 0) >= 7 else "normal",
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
