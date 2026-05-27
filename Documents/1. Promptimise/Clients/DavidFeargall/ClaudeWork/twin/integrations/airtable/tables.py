"""Airtable table definitions matching BRD Section 6 schemas."""

from enum import Enum


class Table(str, Enum):
    """All tables in base app0P2B4Nmqp1QMQN."""
    ALL_COMPANIES = "All Companies"
    CANDIDATES = "Candidates"
    CLIENTS = "Clients"
    POSITIONS = "Positions"
    WAVES = "Waves"
    DEALS = "Deals"
    INDUSTRY_TAGS = "Industry Tags"


# Field counts per BRD Section 6 — validated in Sprint 0.1 schema audit
EXPECTED_FIELD_COUNTS = {
    Table.ALL_COMPANIES: 242,
    Table.CANDIDATES: 317,
    Table.CLIENTS: 31,
    Table.POSITIONS: 17,
    Table.WAVES: 19,
    Table.DEALS: 19,
    Table.INDUSTRY_TAGS: 8,
}

# Sync intervals: high-change tables get 2h, stable get 4h
HIGH_CHANGE_TABLES = {Table.WAVES, Table.DEALS, Table.CANDIDATES}
STABLE_TABLES = {Table.ALL_COMPANIES, Table.CLIENTS, Table.POSITIONS, Table.INDUSTRY_TAGS}

# Key fields per table for the matching engine and briefing
POSITION_KEY_FIELDS = [
    "Position Name", "Role name", "Status", "Company", "City",
    "# roles", "% of base", "BaseLow", "Base High",
    "Retainer paid", "$$ on table", "Close Probability",
    "3rd party %", "Forecast", "Net forecast",
]

WAVE_KEY_FIELDS = [
    "Search / proj status", "Review status", "Email status",
    "#infolder", "URL4 project/sheet", "Joel Search. Comments",
    "Joel email comments",
]

CANDIDATE_MATCHING_FIELDS = [
    "Candidate", "First name", "Title", "Function", "Level_Tags",
    "Finance Level", "City", "State", "Country", "Region",
    "ALL INDUSTRY Tags", "ALL VERTICAL Tags", "ALL PERSONA Tags",
    "Base Salary deets", "OTE Comp deets", "Remote tolerance",
    "Tenure Rating", "latest tenure", "Gender", "Diversity_Tags",
    "Colleges", "Skill Tags", "Platform_exposure", "Visa",
    "irish affinity", "Irish?", "Expat Tags", "Country affinity",
    "notes for dinner", "Invite", "CFO event",
    "open_to_opps", "Date_open_to_opps",
    "Activelinkcurrentfirm", "Check firm flag",
    "Glenborn Rating", "Glenborn Comments",
]

DEAL_KEY_FIELDS = [
    "Stage", "FK comments", "Cand owner", "Client owner",
    "Base Salary", "OTE Comp",
]

CLIENT_KEY_FIELDS = [
    "Client_ID", "All Companies", "Client contacts", "Owner",
    "Next FU date", "Last FU date", "Last #jobs check",
    "PriorityBD", "Status", "FU notes", "Position Names",
]

COMPANY_KEY_FIELDS = [
    "Company_name", "core industry tag", "parent tag", "vertical tag",
    "persona/functional tag", "City", "State", "Country",
    "# Employees", "Funding Stage", "Website",
]

INDUSTRY_TAG_FIELDS = ["Tag name"]
