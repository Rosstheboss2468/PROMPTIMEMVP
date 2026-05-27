# Feargall Digital Twin — BRD Expansion Plan

## Goal
Take the 18-section BRD v3.0 and execute all 25 expansion prompts against it. Output: a fully fleshed-out, builder-ready BRD a developer can implement from day one.

## Agent Assignments

### Block 1 — Technical Foundation (Prompts 1-4)
**Output**: `sections/block1_technical_foundation.md`
- System Architecture Overview (orchestration, LLM gateway, memory store, integration bus, Airtable as MDM, voice stack, web UI, connectors — bought vs built)
- Data Model & Storage (every entity: Candidates, Companies, Positions, Waves, Deals, Clients, Contacts, Tasks, Events, Communications, Content Items, Domains, Trust Rules — source, ownership, sync, retention + logical ERD)
- Integration Specifications (Airtable, LinkedIn Recruiter, LinkedIn public, Gmail, Google Calendar, WhatsApp, Dropbox, WordPress, Sendgrid, YAMM, Brdg, Luma, Circle, Zoom/phone, Otter — API, auth, scope, rate limits, fallback, MVP vs later)
- Authentication, Authorisation & Session Management (SSO V1, session continuity, multi-user model, domain access control, V2 upgrade path)

### Block 2 — Core Functional Specs (Prompts 5-10)
**Output**: `sections/block2_core_functional_specs.md`
- Morning Briefing Full Spec (6 lanes with triggers, queries, ranking, item format, sample JSON, review UI, exception handling)
- Voice Interaction Spec (wake pattern, ambient listening, meeting capture, transcription, diarisation, post-call summaries, STT/TTS stack, latency targets)
- Matching & Connection Logic Full Algorithm (Modes 1-6 with input signals, weights, scoring formulas, tie-breakers, output format, thresholds, feedback loops, Tenure Rating algorithm)
- Communication Drafting Engine (all outbound formats — InMail, DM, email, WhatsApp, Brdg, follow-ups, BD outreach, content — with templates, tone matching, tracking)
- Workflow Automation (Airtable view creation, candidate cycling, missing-company queue, tag suggestions, boolean strings, auto-anonymise JDs, YAMM/Sendgrid segments, cycler watchlist, InMail templates)
- Information Ingestion Pipeline (voice notes, diary photos, emails, Word docs, WhatsApp, recordings, LinkedIn articles, newsletters, calendar — capture, OCR, entity extraction, routing, dedupe)

### Block 3 — Cross-Cutting & Operational (Prompts 11-16)
**Output**: `sections/block3_cross_cutting_operational.md`
- Content Engine Full Spec (30+ article library, 2 video ideas per article, batch rule, Enterprise Ireland memos, CFO/COO Summit tracker, curation feeds, LinkedIn copy, newsletter snippets)
- Notification & Alerting (every trigger event — stalled deals, BD follow-ups, candidate replies, calendar conflicts, DIVF inbound, monetisation flags, tax residency, social follow-ups — condition, channel, urgency, snooze)
- Trust & Autonomy Phased Gating (criteria/metrics/cadence to move Draft-only -> Selective -> Full delegation, rollback, audit logs, override UX)
- Security, Privacy & Compliance (anonymisation pipeline, encryption, audit logging, data residency, GDPR, retention, breach response, DPAs, US recruiting PII law)
- Multi-User & Team Model (Joe/Marisa/Joel access resolution — own instance vs shared vs read-only, task delegation, deal visibility, owner field semantics)
- Entity-Specific Workflows (Glenborn, DIN, DI, DIVF, Personal — data flags, twin behaviours, commercial vs NFP, monetisation flags, DIVF monitoring, personal lane)

### Block 4 — Build, Test, Operate (Prompts 17-22)
**Output**: `sections/block4_build_test_operate.md`
- Sprint-Level Build Plan (Phase 0 data prep + Phases 1-3 broken into weekly sprints with deliverables, dependencies, acceptance criteria, demo scenarios, sign-off gates)
- Acceptance Criteria & Test Scenarios (Given/When/Then for morning briefing, matching modes 1-6, comms drafting, workflow automation, ingestion — plus edge cases)
- Operational Runbook (daily/weekly/monthly maintenance, model fine-tuning cadence, Airtable schema change protocol, API deprecation handling, incident response)
- Success Metrics & KPIs (time saved, briefing acceptance rate, match hit rate, forecast accuracy, BD compliance, cycle time, content cadence — dashboard spec)
- Risks, Assumptions & Dependencies (LinkedIn ToS, Airtable 25K+ scaling, voice latency, hallucination, adoption risk, team change management, vendor concentration — likelihood, impact, mitigation, owner)
- Open Items Resolution (all Section 18 TBCs resolved: Tenure rating, DIVF portfolio, DIN entity flag, Irish affinity backfill, briefing format, Joe/Marisa access, tax residency, Brdg, WordPress/Sendgrid — marked PROPOSED)

### Block 5 — Final Pass (Prompts 23-25)
**Output**: `sections/block5_final_pass.md`
- Glossary & Reference (every term, acronym, entity — Waves, Deals, Modes 1-6, RAG, DI/DIN/DIVF, cycler, plugin, tag inheritance, boolean string, OTE, MBO, PEO, EIN, etc.)
- Executive Summary (1 page — what/why, two-layer model, 3-phase build, trust model, dependencies, V1 definition of done)
- Consistency Audit (contradictions, undefined references, detail-level gaps, builder blockers — numbered remediation list)

## Assembly
Once all 5 agents complete, blocks are assembled into a single unified document: `ExpandedBRD_v4.md`

## Source Material
- `FullBRD` — BRD v3.0 text
- `Glenborn_Digital_Twin_BRD_v3_0.pdf` — formatted PDF version (same content)
- `BRD.txt` — the 25 expansion prompts
