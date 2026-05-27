"""Entity context resolver — classifies user input into one of 5 entity contexts."""

import re

from twin.config import EntityContext

# Keyword patterns for entity detection
_ENTITY_PATTERNS: dict[EntityContext, list[str]] = {
    EntityContext.GLENBORN: [
        r"\bglenborn\b", r"\brecruit", r"\bcandidate", r"\bsearch\b",
        r"\bposition\b", r"\bdeal\b", r"\bwave\b", r"\bpipeline\b",
        r"\bclient\b", r"\bbd\b", r"\bbusiness dev", r"\bfee\b",
        r"\bplacement\b", r"\bjoel\b", r"\bjoe\b", r"\bmarisa\b",
        r"\bboolean\b", r"\binmail\b", r"\bcycler\b",
    ],
    EntityContext.DIN: [
        r"\bdin\b", r"\bdigital irish network\b", r"\bmonetis",
        r"\bdavid beatty\b", r"\bconcierge\b", r"\bincubator\b",
    ],
    EntityContext.DI: [
        r"\bdigital irish\b", r"\bdiaspora\b", r"\bgavin\b",
        r"\bsarah\b", r"\bgene\b", r"\bjack\b",
        r"\birish event\b", r"\bcommunity\b",
    ],
    EntityContext.DIVF: [
        r"\bdivf\b", r"\bfund\b", r"\bportfolio\b", r"\bstartup fund\b",
        r"\bmarty\b", r"\bmarius\b", r"\bdarragh\b",
        r"\binvestor call\b", r"\bfunding request\b",
    ],
    EntityContext.PERSONAL: [
        r"\bpersonal\b", r"\bfamily\b", r"\bdeirdre\b",
        r"\beast hampton\b", r"\bireland trip\b", r"\bgolf\b",
        r"\btennis\b", r"\bdinner\b", r"\bsocial\b",
        r"\bcontent\b", r"\barticle\b", r"\bnewsletter\b",
    ],
}

# Explicit switch commands
_SWITCH_COMMANDS = {
    "switch to glenborn": EntityContext.GLENBORN,
    "switch to din": EntityContext.DIN,
    "switch to di": EntityContext.DI,
    "switch to divf": EntityContext.DIVF,
    "switch to personal": EntityContext.PERSONAL,
    "glenborn mode": EntityContext.GLENBORN,
    "din mode": EntityContext.DIN,
    "di mode": EntityContext.DI,
    "divf mode": EntityContext.DIVF,
    "personal mode": EntityContext.PERSONAL,
}


class EntityResolver:
    """Resolves entity context from user input.

    Priority: explicit switch command > keyword match > current context (sticky).
    Default: Glenborn.
    """

    def __init__(self):
        self._current = EntityContext.GLENBORN

    @property
    def current(self) -> EntityContext:
        return self._current

    def resolve(self, user_input: str) -> EntityContext:
        """Classify user input and update current context."""
        lowered = user_input.lower().strip()

        # Check explicit switch commands first (longest match wins)
        for command, entity in sorted(_SWITCH_COMMANDS.items(), key=lambda x: len(x[0]), reverse=True):
            if command in lowered:
                self._current = entity
                return self._current

        # Score each entity by keyword matches
        scores: dict[EntityContext, int] = {}
        for entity, patterns in _ENTITY_PATTERNS.items():
            score = sum(1 for p in patterns if re.search(p, lowered))
            if score > 0:
                scores[entity] = score

        if scores:
            best = max(scores, key=scores.get)
            # Only switch if strong signal (2+ matches) or explicit entity name
            if scores[best] >= 2 or any(
                re.search(p, lowered) for p in _ENTITY_PATTERNS[best][:2]
            ):
                self._current = best

        return self._current

    def force(self, entity: EntityContext):
        """Explicitly set context (e.g. from UI selector)."""
        self._current = entity
