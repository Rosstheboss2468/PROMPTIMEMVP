# Feargall Kenny -- Pre-Sprint 0.1 Questionnaire

**Purpose**: 17 items from the BRD consistency audit require your input before the builder can begin Sprint 0.1. Most can be answered in a single working session over the Airtable base.

**How to respond**: Type your answer next to each item. For field questions, a screenshot of the Airtable field config is also helpful.

---

## A. Airtable Field Definitions (answer during schema walkthrough)

### A1. Finance Level field (UR-01)
**Table**: Candidates
**Question**: What are the valid values for `Finance Level`? How does it map to `Level_Tags` for Asset Management roles specifically?
**Why it matters**: The matching engine (V2 seniority scoring) needs to know valid values to score correctly.

> _Your answer:_

### A2. Diversity_Tags field (UR-02)
**Table**: Candidates
**Question**: What values does `Diversity_Tags` contain? (e.g., Gender, Ethnicity, Veteran, Disability, other?)
**Why it matters**: V8 DEI matching variable needs the value taxonomy.

> _Your answer:_

### A3. Platform_exposure field (UR-04)
**Table**: Candidates
**Question**: Is this free text or structured (select/multiselect)? What platforms are tracked? (e.g., Salesforce, HubSpot, Snowflake, etc.)
**Why it matters**: V10 platform scoring needs to know the format to parse and compare.

> _Your answer:_

### A4. Growth Stage field (UR-07)
**Table**: Candidates
**Question**: Does this represent the candidate's preference for employer stage (startup/growth/enterprise), or the stage of their current employer? Is it relevant to matching?
**Why it matters**: Determines whether it's used in V3 industry or V4 vertical scoring.

> _Your answer:_

### A5. Project Europe Peeps field (UR-09)
**Table**: Candidates
**Question**: What is this field? Is it DIN-related (people connected to a "Project Europe" initiative)?
**Why it matters**: May need to be included in DIN/Irish Affinity matching.

> _Your answer:_

### A6. Finance Level definition (BB-06)
**Table**: Candidates
**Question**: (Same as A1 -- if already answered above, skip.) Valid values and any AM-specific rules.

> _Your answer:_

### A7. Diversity_Tags definition (BB-07)
**Table**: Candidates
**Question**: (Same as A2 -- if already answered above, skip.) Valid values and data entry guidance.

> _Your answer:_

---

## B. External Systems & Access

### B1. Airtable Personal Access Token (BB-01) -- CRITICAL PATH
**Needed by**: Sprint 0.1, Day 1
**Action**: Create a PAT at airtable.com/create/tokens with these scopes:
- `data.records:read` (all tables)
- `data.records:write` (all tables)
- `schema.bases:read`

Share the token securely (NOT via email/Slack -- use 1Password, Keybase, or an encrypted channel).

> _Token shared via:_

### B2. Google OAuth consent (BB-02)
**Action**: The builder will create a Google Cloud project. You will need to authorize OAuth access for Gmail (read/draft), Calendar (read), and Drive (read) when prompted.
**Question**: Is there a specific Google Workspace account to use, or a personal Gmail?

> _Your answer:_

### B3. Repvue access method (UR-10)
**Needed by**: Sprint 0.3
**Question**: Does Repvue offer an API? Or is it export-only (CSV)? Or manual lookup only?

> _Your answer:_

### B4. Chrome plugin source access (BB-09)
**Needed by**: Sprint 3.6
**Question**: Is the source code for the Glenborn Chrome plugin accessible? Is the original developer available for questions?

> _Your answer:_

---

## C. Briefing & UX Preferences

### C1. Briefing format review (BB-04)
**Needed by**: Sprint 0.1 (30-minute session)
**Action**: The builder will prepare a mock briefing layout showing all 6 lanes. You review and give feedback on: lane ordering, item density, level of detail, and whether voice summary format works.
**Question**: Preferred time for this 30-minute review session?

> _Your answer:_

### C2. Timezone handling (SG-04)
**Question**: When you travel to Ireland, should the morning briefing time adjust to Irish time (e.g., still arrive at 6am local)? Or stay on New York time?

> _Your answer:_

---

## D. Content & Data Sources

### D1. Target schools for V9 Education scoring (UR-11)
**Needed by**: Sprint 0.3
**Question**: Is there an implicit tier list for colleges/universities used in candidate evaluation? Or is education scoring purely Feargall's judgment (no predefined tiers)?

> _Your answer:_

### D2. Enterprise Ireland deck (UR-12 / BB-08)
**Needed by**: Sprint 3.1
**Action**: Share the Enterprise Ireland GTM presentation and the US GTM Hiring Guide document. These feed the GTM Advisory matching mode.

> _Shared via:_

### D3. Events table / Invite field (DG-01)
**Needed by**: Sprint 0.1
**Question**: In the Candidates table, what type is the `Invite` field? (checkbox, text, linked record?) How are events stored and tracked?

> _Your answer:_

---

## Summary

| Priority | Items | Needed By |
|----------|-------|-----------|
| **Day 1** | B1 (Airtable PAT) | Sprint 0.1 start |
| **Week 1** | A1-A7, B2, C1, C2, D3 | Sprint 0.1 |
| **Sprint 0.3** | B3, D1 | Sprint 0.3 |
| **Later** | B4, D2 | Sprint 3.1+ |

**Total time estimate**: ~1 hour for field walkthrough (A1-A7, D3) + 30 min briefing review (C1) + admin tasks (B1, B2).
