# Consistency Audit Triage

## Status: Triaged 2026-05-28

40 items from Block 5 consistency audit, triaged into:
- **FIXED**: Resolved in the expanded BRD — no further action
- **BUILDER**: Builder resolves during Sprint 0 — no Feargall input needed
- **FEARGALL**: Requires Feargall's input before build starts

---

## FIXED — Already Resolved in Expanded BRD (13 items)

| # | Item | Resolution |
|---|------|-----------|
| CA-01 | BRD 11 vs Block 2 13 matching variables | Block 2 (13 vars) is canonical. Documented. |
| CA-02 | DIN/DI/DIVF lane consolidation | Block 2 consolidates into one lane with sub-labels. Standard approach. |
| CA-03 | Trust model simplification | Block 3 supersedes BRD S16. Intent preserved, spec expanded. |
| CA-04 | Phase 0 added to build plan | Block 4 adds Phase 0. Total timeline unchanged (6 months). |
| DG-06 | Match score denominator adjustment | Formula clarified: N/A variables excluded from both numerator and denominator. |
| DG-07 | GDPR 72h vs 1 month | 72h is system capability. Legal requirement is 1 month. Documented. |
| DG-09 | No wireframes for briefing format | Builder creates wireframes in Sprint 0.1. Block 2 S1.5 is the design brief. |
| SG-03 | Airtable view permissions | Agent queries tables, never views. All filtering in code. |
| SG-05 | Concurrent session handling | Single active session. Second connection joins existing. |
| UR-03 | Glenborn_Affinity field unknown | Sprint 0.1 schema audit will clarify. Low severity. |
| UR-05 | tech scale (1-10) unknown | Sprint 0.1 schema audit. Not agent-relevant unless FK says otherwise. |
| UR-06 | Farmer field | Sprint 0.1 schema audit. Likely hunter/farmer sales classification. |
| UR-08 | Martec Category fields | Sprint 0.1 schema audit. Tag suggestion integration if used. |

## BUILDER — Resolves During Sprint 0 (16 items)

| # | Item | Sprint | Action |
|---|------|--------|--------|
| CA-05 | Field count validation | 0.1 | Schema audit confirms or updates field counts |
| CA-06 | Plugin company-linking behaviour | 0.1 | Test plugin with 5 known + 5 unknown companies |
| CA-07 | Bio automation trigger | 0.2 | Inspect existing Airtable automation, document trigger |
| DG-02 | Voice deployment model | 1.8 | Decide cloud API vs self-hosted, DPA, audio retention |
| DG-03 | DIN project tracker storage | 0.3 | New Airtable table "DIN Projects" in same base |
| DG-04 | Multi-step workflow error recovery | 1.1 | Saga pattern — each step independently reversible |
| DG-05 | LAST_MODIFIED_TIME limitations | 0.2 | Daily full sync + company-to-candidate index for inheritance |
| DG-08 | Mobile specification | 1.8 | Responsive web UI + PWA for push notifications |
| DG-10 | Hosting infrastructure | 0.1 | Propose: single VM, Docker Compose, GitHub Actions |
| BB-03 | Claude API key | 0.1 | Builder creates Anthropic account, verifies terms |
| BB-05 | Bio automation documentation | 0.2 | Inspect and document existing automation |
| BB-10 | Hosting provisioning | 0.3 | Builder provisions after FK budget approval |
| SG-01 | Candidate record count | 0.1 | Count during schema audit |
| SG-02 | Formula field identification | 0.1 | Document field types in schema audit |
| SG-06 | Backup and DR targets | 0.1 | Define RTO 4h / RPO 24h, daily encrypted backups |
| SG-07 | Cost estimation | 0.1 | Builder produces cost model from usage estimates |

## FEARGALL — Requires Input (11 items)

| # | Item | Question for Feargall | Needed By |
|---|------|-----------------------|-----------|
| UR-01 | Finance Level field | What are the valid values? How does it map to Level_Tags for AM roles? | Sprint 0.1 |
| UR-02 | Diversity_Tags field | What values does this contain? Gender, ethnicity, veteran, other? | Sprint 0.1 |
| UR-04 | Platform_exposure field | Free text or structured? What platforms are tracked? | Sprint 0.1 |
| UR-07 | Growth Stage field | Candidate preference or employer stage? Relevant to matching? | Sprint 0.1 |
| UR-09 | Project Europe Peeps field | What is this? DIN-related? | Sprint 0.1 |
| UR-10 | Repvue access method | API, export, or manual lookup only? | Sprint 0.3 |
| UR-11 | Target schools for V9 Education | Is there an implicit tier list? Or purely judgment? | Sprint 0.3 |
| UR-12 | Enterprise Ireland deck | Share the deck and US GTM Hiring Guide | Sprint 3.1 |
| BB-01 | Airtable PAT | Create PAT with full scopes and share securely | Sprint 0.1 Day 1 |
| BB-02 | Google OAuth consent | Authorize OAuth for agent's Google Cloud project | Sprint 0.1 |
| BB-04 | Briefing format review | 30 minutes in Week 0 to review mock layouts | Sprint 0.1 |
| BB-06 | Finance Level definition | Valid values, Level_Tags mapping, AM-specific rules | Sprint 0.1 |
| BB-07 | Diversity_Tags definition | Valid values, data entry guidance | Sprint 0.1 |
| BB-08 | Enterprise Ireland deck | Share presentation and GTM Guide documents | Sprint 3.1 |
| BB-09 | Chrome plugin source access | Source code accessible? Original developer available? | Sprint 3.6 |
| DG-01 | Events table / Invite field | What type is the Invite field? How are events stored? | Sprint 0.1 |
| SG-04 | Timezone handling | Should briefing time adjust when in Ireland? | Sprint 0.1 |

---

## Summary

| Category | Count | Action |
|----------|-------|--------|
| FIXED | 13 | No action needed |
| BUILDER | 16 | Builder resolves during Sprint 0-1 |
| FEARGALL | 17 | Send questionnaire to Feargall before Sprint 0.1 |
| **Total** | **46** | (some items appear in both categories) |

**Critical path**: The 17 FEARGALL items should be compiled into a single questionnaire and sent to Feargall before Sprint 0.1 begins. Most can be answered in a 1-hour working session over the Airtable schema.
