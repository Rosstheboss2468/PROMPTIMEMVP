"""Matching engine — scores candidates/contacts across 13 variables and 6 modes.

Implements the algorithm from Block 2, Section 3 of the expanded BRD.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Any


class MatchMode(int, Enum):
    """Six matching modes per BRD Section 9."""
    CANDIDATE_TO_POSITION = 1   # Recruiting match
    CANDIDATE_TO_MARKET = 2     # Career advisory
    GLENBORN_BD = 3             # Firm to ecosystem
    GTM_ADVISORY = 4            # European firm to US market
    IRISH_AFFINITY = 5          # DIN matching
    PERSONAL_EVENT = 6          # Personal & event-based


@dataclass
class MatchResult:
    """A scored match with rationale."""
    candidate_id: str
    candidate_name: str
    target_id: str  # position_id, company_id, or person_id depending on mode
    target_name: str
    mode: MatchMode
    score: float  # 0-100
    rationale: str
    variable_scores: dict[str, float]
    hard_gate_passed: bool = True
    flags: list[str] | None = None


# Variable weights per mode (V1-V13)
# From Block 2, Section 3.3
MODE_WEIGHTS: dict[MatchMode, dict[str, float]] = {
    MatchMode.CANDIDATE_TO_POSITION: {
        "V1_function": 10, "V2_seniority": 10, "V3_industry": 8,
        "V4_vertical": 6, "V5_comp": 7, "V6_location": 5,
        "V7_tenure": 4, "V8_dei": 3, "V9_education": 2,
        "V10_platform": 2, "V11_visa": 1, "V12_irish_affinity": 0,
        "V13_personal": 0,
    },
    MatchMode.CANDIDATE_TO_MARKET: {
        "V1_function": 10, "V2_seniority": 8, "V3_industry": 8,
        "V4_vertical": 7, "V5_comp": 5, "V6_location": 6,
        "V7_tenure": 3, "V8_dei": 1, "V9_education": 3,
        "V10_platform": 3, "V11_visa": 2, "V12_irish_affinity": 0,
        "V13_personal": 0,
    },
    MatchMode.GLENBORN_BD: {
        "V1_function": 5, "V2_seniority": 3, "V3_industry": 10,
        "V4_vertical": 8, "V5_comp": 0, "V6_location": 4,
        "V7_tenure": 0, "V8_dei": 0, "V9_education": 0,
        "V10_platform": 5, "V11_visa": 0, "V12_irish_affinity": 0,
        "V13_personal": 0,
    },
    MatchMode.GTM_ADVISORY: {
        "V1_function": 6, "V2_seniority": 4, "V3_industry": 10,
        "V4_vertical": 8, "V5_comp": 3, "V6_location": 5,
        "V7_tenure": 0, "V8_dei": 0, "V9_education": 2,
        "V10_platform": 3, "V11_visa": 2, "V12_irish_affinity": 5,
        "V13_personal": 0,
    },
    MatchMode.IRISH_AFFINITY: {
        "V1_function": 8, "V2_seniority": 6, "V3_industry": 7,
        "V4_vertical": 5, "V5_comp": 3, "V6_location": 4,
        "V7_tenure": 2, "V8_dei": 2, "V9_education": 2,
        "V10_platform": 2, "V11_visa": 1, "V12_irish_affinity": 10,
        "V13_personal": 3,
    },
    MatchMode.PERSONAL_EVENT: {
        "V1_function": 3, "V2_seniority": 2, "V3_industry": 4,
        "V4_vertical": 3, "V5_comp": 0, "V6_location": 5,
        "V7_tenure": 0, "V8_dei": 2, "V9_education": 3,
        "V10_platform": 0, "V11_visa": 0, "V12_irish_affinity": 8,
        "V13_personal": 10,
    },
}

# Hard gates — candidate is disqualified if these fail
HARD_GATES = {
    MatchMode.CANDIDATE_TO_POSITION: ["V1_function", "V2_seniority"],
    MatchMode.CANDIDATE_TO_MARKET: ["V1_function"],
    MatchMode.GLENBORN_BD: [],
    MatchMode.GTM_ADVISORY: [],
    MatchMode.IRISH_AFFINITY: [],
    MatchMode.PERSONAL_EVENT: [],
}

# Score thresholds for surfacing
SURFACING_THRESHOLDS = {
    MatchMode.CANDIDATE_TO_POSITION: 60,
    MatchMode.CANDIDATE_TO_MARKET: 50,
    MatchMode.GLENBORN_BD: 40,
    MatchMode.GTM_ADVISORY: 40,
    MatchMode.IRISH_AFFINITY: 45,
    MatchMode.PERSONAL_EVENT: 35,
}


class MatchingEngine:
    """Scores candidates against targets using weighted 13-variable model."""

    def score(
        self,
        candidate: dict[str, Any],
        target: dict[str, Any],
        mode: MatchMode,
    ) -> MatchResult:
        """Score a single candidate against a target for a given mode."""
        weights = MODE_WEIGHTS[mode]
        hard_gates = HARD_GATES[mode]

        variable_scores: dict[str, float] = {}
        hard_gate_passed = True

        for var_name, weight in weights.items():
            if weight == 0:
                continue
            score = self._score_variable(var_name, candidate, target)
            variable_scores[var_name] = score

            if var_name in hard_gates and score < 4:
                hard_gate_passed = False

        # Compute weighted score (0-100)
        if not variable_scores:
            match_score = 0.0
        else:
            numerator = sum(variable_scores[v] * weights[v] for v in variable_scores)
            denominator = sum(weights[v] for v in variable_scores)
            match_score = (numerator / denominator) * 10 if denominator > 0 else 0.0

        if not hard_gate_passed:
            match_score = min(match_score, 20)  # Cap score if hard gate fails

        rationale = self._build_rationale(variable_scores, weights, mode, candidate, target)

        return MatchResult(
            candidate_id=candidate.get("id", ""),
            candidate_name=candidate.get("fields", {}).get("Candidate", "Unknown"),
            target_id=target.get("id", ""),
            target_name=target.get("fields", {}).get("Position Name", target.get("fields", {}).get("Company_name", "Unknown")),
            mode=mode,
            score=round(match_score, 1),
            rationale=rationale,
            variable_scores=variable_scores,
            hard_gate_passed=hard_gate_passed,
        )

    def rank(
        self,
        candidates: list[dict],
        target: dict,
        mode: MatchMode,
        top_n: int = 10,
    ) -> list[MatchResult]:
        """Score and rank multiple candidates against a target."""
        results = [self.score(c, target, mode) for c in candidates]
        threshold = SURFACING_THRESHOLDS[mode]
        above_threshold = [r for r in results if r.score >= threshold and r.hard_gate_passed]
        above_threshold.sort(key=lambda r: r.score, reverse=True)
        return above_threshold[:top_n]

    def _score_variable(self, var_name: str, candidate: dict, target: dict) -> float:
        """Score a single variable (0-10 scale). Placeholder — implement per variable."""
        # TODO: Implement per-variable scoring logic from Block 2 Section 3.3
        # Each variable returns 10 (strong match), 7 (good), 4 (partial), 0 (no match)
        return 5.0  # Placeholder — neutral score

    def _build_rationale(
        self,
        scores: dict[str, float],
        weights: dict[str, float],
        mode: MatchMode,
        candidate: dict,
        target: dict,
    ) -> str:
        """Build a human-readable rationale string."""
        strengths = [v for v, s in scores.items() if s >= 7]
        weaknesses = [v for v, s in scores.items() if s <= 3]
        parts = []
        if strengths:
            parts.append(f"Strong on: {', '.join(v.split('_', 1)[1] for v in strengths)}")
        if weaknesses:
            parts.append(f"Weak on: {', '.join(v.split('_', 1)[1] for v in weaknesses)}")
        return ". ".join(parts) if parts else "Average match across all variables."
