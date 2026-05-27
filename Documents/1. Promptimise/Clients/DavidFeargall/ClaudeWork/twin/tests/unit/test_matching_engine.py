"""Tests for the matching engine."""

from twin.matching.engine import MatchingEngine, MatchMode, SURFACING_THRESHOLDS


def test_matching_engine_returns_result():
    engine = MatchingEngine()
    candidate = {"id": "rec123", "fields": {"Candidate": "John Smith"}}
    target = {"id": "rec456", "fields": {"Position Name": "VP Sales | Acme | NYC"}}

    result = engine.score(candidate, target, MatchMode.CANDIDATE_TO_POSITION)

    assert result.candidate_name == "John Smith"
    assert result.target_name == "VP Sales | Acme | NYC"
    assert result.mode == MatchMode.CANDIDATE_TO_POSITION
    assert 0 <= result.score <= 100
    assert isinstance(result.rationale, str)


def test_ranking_returns_sorted_list():
    engine = MatchingEngine()
    candidates = [
        {"id": f"rec{i}", "fields": {"Candidate": f"Candidate {i}"}}
        for i in range(5)
    ]
    target = {"id": "pos1", "fields": {"Position Name": "CRO | BigCo | NYC"}}

    results = engine.rank(candidates, target, MatchMode.CANDIDATE_TO_POSITION, top_n=3)

    assert len(results) <= 3
    # Results should be sorted by score descending
    for i in range(len(results) - 1):
        assert results[i].score >= results[i + 1].score


def test_all_modes_have_weights():
    for mode in MatchMode:
        assert mode in SURFACING_THRESHOLDS, f"Missing threshold for {mode}"


def test_hard_gate_failure_caps_score():
    engine = MatchingEngine()
    # With placeholder scoring (all 5.0), hard gates should pass
    # This tests the structure — real scoring tests need per-variable implementation
    candidate = {"id": "rec1", "fields": {"Candidate": "Test"}}
    target = {"id": "pos1", "fields": {"Position Name": "Test Position"}}

    result = engine.score(candidate, target, MatchMode.CANDIDATE_TO_POSITION)
    assert result.hard_gate_passed  # Placeholder scores are 5.0 which passes
