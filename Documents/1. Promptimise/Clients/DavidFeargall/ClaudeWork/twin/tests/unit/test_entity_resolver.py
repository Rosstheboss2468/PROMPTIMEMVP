"""Tests for entity context resolution."""

from twin.config import EntityContext
from twin.orchestration.entity_resolver import EntityResolver


def test_default_context_is_glenborn():
    resolver = EntityResolver()
    assert resolver.current == EntityContext.GLENBORN


def test_explicit_switch_to_din():
    resolver = EntityResolver()
    result = resolver.resolve("switch to DIN")
    assert result == EntityContext.DIN
    assert resolver.current == EntityContext.DIN


def test_explicit_switch_to_divf():
    resolver = EntityResolver()
    result = resolver.resolve("switch to DIVF")
    assert result == EntityContext.DIVF


def test_keyword_detection_glenborn():
    resolver = EntityResolver()
    result = resolver.resolve("Show me the candidate pipeline for the search Joel is running")
    assert result == EntityContext.GLENBORN


def test_keyword_detection_divf():
    resolver = EntityResolver()
    result = resolver.resolve("Check if Marty sent anything about the fund portfolio")
    assert result == EntityContext.DIVF


def test_context_is_sticky():
    resolver = EntityResolver()
    resolver.resolve("switch to DIN")
    # Ambiguous input should keep current context
    result = resolver.resolve("what's the latest?")
    assert result == EntityContext.DIN


def test_force_context():
    resolver = EntityResolver()
    resolver.force(EntityContext.PERSONAL)
    assert resolver.current == EntityContext.PERSONAL


def test_personal_keywords():
    resolver = EntityResolver()
    result = resolver.resolve("Any good articles in my newsletter about golf this week?")
    assert result == EntityContext.PERSONAL
