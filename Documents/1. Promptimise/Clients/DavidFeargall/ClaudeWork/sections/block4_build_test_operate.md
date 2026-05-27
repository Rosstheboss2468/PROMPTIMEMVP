# Block 4 -- Build, Test, Operate

Personal Agent / Digital Twin for Feargall Kenny
Builder-Ready Technical Specification
Version 1.0 | May 2026 | CONFIDENTIAL

---

## 1. Sprint-Level Build Plan

### 1.1 Overview

The build is organised into one preparatory phase (Phase 0) and three delivery phases, broken into weekly sprints. Phase 0 resolves data preparation and open TBCs that block downstream development. Phases 1-3 align with the BRD Section 17 phased build plan but decompose each phase into weekly deliverables with explicit acceptance criteria, dependencies, and sign-off gates.

**Sprint cadence:** 1-week sprints. Monday start. Friday demo + sign-off.

**Roles:**
- **Builder**: Development team (engineering).
- **FK**: Feargall Kenny (product owner, acceptance authority).
- **Joel**: Sourcing associate (data quality, workflow validation).
- **David Beatty**: DIN validation (Phase 3 only).

### 1.2 Phase 0 -- Data Preparation & TBC Resolution (Weeks 0-2)

Phase 0 runs before feature development. Its purpose is to establish the data foundation, resolve all open TBCs that block Phase 1, and validate integration access.

#### Sprint 0.1 (Week 0)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Airtable schema audit** | Programmatic extraction of all 7 table schemas from base `app0P2B4Nmqp1QMQN`. Document every field name, type, options (for dropdowns/multi-selects), and linked-record relationships. Identify any schema deviations from BRD Section 6. | Schema export matches BRD field counts (All Companies: 242, Candidates: 317, Clients: 31, Positions: 17, Waves: 19, Deals: 19, Industry Tags: ~8). Discrepancies documented with resolution plan. | Airtable PAT with `schema.bases:read` scope provisioned. |
| **Entity flag field creation** | Add `entity_flag` multi-select field to All Companies, Candidates, and Clients tables. Values: Glenborn, DIN, DI, DIVF. | Field exists in all 3 tables. Default value for existing records: Glenborn. DIN/DI/DIVF records identifiable by backfill criteria defined. | FK approves field placement and default logic. |
| **Integration credential provisioning** | Create and test all API credentials: Airtable PAT, Google OAuth (Gmail, Calendar, Drive), Claude API key, WordPress application password. Store in secrets manager. | Each credential tested with a read-only API call. OAuth flow completes successfully. Credentials stored encrypted. | FK provisions Google OAuth consent, Airtable admin access, WordPress admin access. |
| **Morning briefing format validation** | Present 3 mock briefing layouts (text-only, card-based, hybrid) to FK for format approval. | FK signs off on one format. Lane order confirmed. Item format confirmed. | FK available for 30-minute review session. |

**Demo scenario (Sprint 0.1):** Display the extracted Airtable schema side-by-side with BRD Section 6. Walk through each table, highlighting any field-count discrepancies. Show the entity_flag field in Airtable. Demonstrate each API credential connecting successfully to its target system.

**Sign-off gate:** FK confirms schema audit is accurate, entity_flag field is correctly placed, and briefing format is selected. All integration credentials are operational.

#### Sprint 0.2 (Week 1)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Irish affinity field backfill plan** | Audit `irish affinity`, `Irish?`, and `Expat Tags` fields across Candidates table. Report: how many records populated, how many blank, proposed backfill strategy (manual vs. rule-based from `Country affinity`, name heuristics, existing DI event lists). | Report delivered with record counts. Backfill strategy approved by FK. Target: 80%+ of known Irish/expat contacts populated within 4 weeks. | Joel provides list of known Irish contacts. FK confirms known DI membership list. |
| **TBC resolution -- tenure rating algorithm** | Locate prior Claude chat on tenure rating. Compare against proposed algorithm (Block 2, Section 3.5). Confirm or revise with FK. | Algorithm spec signed off by FK. Confirmed: input fields, scoring thresholds, sales-candidate adjustment, flag definitions. | FK locates prior Claude chat or confirms Block 2 algorithm is authoritative. |
| **TBC resolution -- DIVF portfolio firm list** | Extract DIVF portfolio firms from email threads (Gmail search: DIVF senders, 'portfolio', 'fund'). Present structured list to FK. Decision: own Airtable view or separate tracking. | Portfolio firm list delivered (name, status, last update date). FK decides Airtable approach. | Gmail OAuth operational. FK provides sender list for DIVF team. |
| **TBC resolution -- Joe/Marisa access model** | Present V2 multi-user spec (Block 3, Section 5) to FK. Confirm: do Joe and Marisa interact with the twin directly, or only through Feargall? Decision documented. | FK decision documented and signed. If direct access: V2 auth upgrade scoped. If indirect-only: V1 single-user model confirmed. | FK available for decision. |
| **Airtable read cache -- initial sync** | Build Airtable connector. Execute full table sync for all 7 tables. Load into local SQLite cache. Validate record counts match Airtable. | All 7 tables synced. Record counts match Airtable UI within 1% (accounting for concurrent edits). Sync completes within 15 minutes. Cache queryable. | Airtable PAT operational. Rate limiter implemented (5 req/sec). |

**Demo scenario (Sprint 0.2):** Show the local SQLite cache with all 7 tables loaded. Run a sample query: "All candidates where Function_Tags contains 'Sales' AND City = 'New York'" and return results. Display the Irish affinity audit report. Walk FK through the tenure rating algorithm and get verbal sign-off.

**Sign-off gate:** All Sprint 0.2 TBCs resolved with documented decisions. Airtable cache operational. Irish affinity backfill plan approved.

#### Sprint 0.3 (Week 2)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **TBC resolution -- tax residency tracking** | Confirm with FK: does the 184-day NYC/NYS threshold sit in Personal lane of morning briefing or as a separate output? Define data source (Google Calendar location data). | Decision documented. If Personal lane: item format spec'd. If separate: output format spec'd. | FK decision. |
| **TBC resolution -- LinkedIn article library** | FK shares 30+ articles. Ingest into Google Drive watched folder. Index metadata. Test content extraction for 3 sample articles. | Articles accessible. Metadata indexed. 3 articles extracted and summarised as proof of pipeline. | FK provides article files or LinkedIn URLs. |
| **TBC resolution -- Brdg/intro platform evaluation** | Research Brdg API (or equivalent). Document: API availability, Airtable integration feasibility, cost, double opt-in workflow. Recommend build vs buy vs defer. | Evaluation document delivered. FK approves recommendation: integrate Phase 3 / defer / alternative approach. | Builder research. |
| **TBC resolution -- WordPress API access** | Confirm WordPress setup. Test WP REST API: create a draft post, update it, delete it. Document endpoint URLs, auth method, and post taxonomy. | Successful create/update/delete cycle on a test post. API documented. | FK provides WordPress admin credentials. |
| **TBC resolution -- SendGrid integration** | Confirm SendGrid account. Test API: create a contact list, add contacts, create a campaign draft. Document workflow. | Successful test cycle. Workflow documented. | FK provides SendGrid API key or account access. |
| **TBC resolution -- cycler URL watchlist** | Joel provides current cycler URL watchlist. Document: count of URLs, overlap with active Waves, last refresh dates. | Watchlist documented. Overlap analysis complete. | Joel provides watchlist export. |
| **TBC resolution -- InMail template library** | Joel provides current InMail templates. Index by role type, tone, and Wave linkage. | Template library indexed. At least 5 templates catalogued. | Joel provides templates. |
| **TBC resolution -- CFO/COO Summit lists** | FK provides sponsor re-engagement list, CFO save-the-date list, speaker shortlist. Ingest into CFO Summit tracker data model (Block 3, Section 1.4). | Lists loaded into tracker. Pipeline counts match FK's expectations. | FK provides lists. |
| **LLM Gateway prototype** | Build LLM Gateway wrapper around Claude API. Implement: prompt construction with system prompt injection, structured output parsing, prompt caching, retry logic. Test with 3 sample prompts (briefing generation, matching, email drafting). | 3 sample prompts return structured JSON responses. Prompt caching confirmed operational (cache hit on repeated system prompt). Retry logic handles 429 responses. | Claude API key operational. |

**Demo scenario (Sprint 0.3):** Live demo of LLM Gateway: send a matching prompt with candidate data and position data, receive a structured match score with rationale. Show prompt caching metrics (first call vs cached call latency). Display all TBC resolution documents. Walk through WordPress and SendGrid test results.

**Sign-off gate:** ALL Section 18 TBCs resolved (see Section 6 of this document for full resolution register). LLM Gateway operational. Phase 1 development unblocked.

---

### 1.3 Phase 1 -- Core Agent (Weeks 3-10)

Phase 1 delivers: morning briefing (all 6 lanes), Airtable read across all tables, Wave toggle reader, Finance pipeline summary, BD tickler follow-up alerts, basic email drafting, Joel task instruction drafting.

#### Sprint 1.1 (Week 3)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Orchestration layer skeleton** | Core agent loop: receive text input, resolve entity context, plan tool calls, execute, return structured response. State machine for conversation flow. | Agent accepts text input, identifies entity context (Glenborn by default), executes a tool call (Airtable read), returns formatted response. Session state persists across turns. | Phase 0 complete. |
| **Entity context resolver** | Given a user input, classify entity context: Glenborn / DIN / DI / DIVF / Personal. Uses keyword detection, conversation history, and explicit entity switch commands ("switch to DIN"). | Correctly classifies 20 test inputs across all 5 entities. Handles ambiguous inputs by defaulting to Glenborn with clarification prompt. | LLM Gateway operational. |
| **Airtable incremental sync** | Extend initial sync to incremental: poll for modified records since last sync using `LAST_MODIFIED_TIME()` filter. 2-hour cycle for high-change tables, 4-hour for stable. | Incremental sync detects and updates records modified since last sync. Cache reflects current Airtable state within sync window. | Full sync operational (Sprint 0.2). |

**Demo scenario (Sprint 1.1):** Text conversation with agent: "What's the status of the Keychain search?" Agent resolves Glenborn context, queries Positions and Waves tables, returns structured answer. "Switch to DIVF" -- agent confirms context switch.

#### Sprint 1.2 (Week 4)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Finance lane** | Full implementation per Block 2, Section 1.2 (Lane 1). Queries Positions table. Computes net forecast, stalled positions (14+ days), retainer overdue (30+ days), week-over-week delta. | Finance lane generates correct output for current Airtable data. Top 3 deals by net forecast match manual verification. Stalled position count matches manual check. Delta computed against prior-week snapshot. | Airtable sync operational. Working memory store for weekly snapshots. |
| **Search Strategy lane** | Full implementation per Block 2, Section 1.2 (Lane 2). Queries Waves (Review status = 'Owner TO Start'), Deals (stalled 10+ days), Candidates (missing-company queue count). | Waves pending review count matches Airtable filter. High-pool/low-conversion waves correctly identified. Missing-company queue count accurate. | Airtable sync operational. |
| **Working memory -- weekly snapshots** | Implement pipeline snapshot storage. Every Sunday midnight: snapshot total net forecast, position status distribution, wave counts, deal stage distribution. Store 8 weeks rolling. | Weekly snapshot stored and retrievable. Delta computation between current and prior-week snapshot returns correct values. | Redis or SQLite working memory store. |

**Demo scenario (Sprint 1.2):** Generate Finance and Search Strategy lanes from live Airtable data. Walk FK through each item. Verify top deals, stalled positions, and pending waves against Airtable UI.

#### Sprint 1.3 (Week 5)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **BD/Client lane** | Full implementation per Block 2, Section 1.2 (Lane 3). Queries Clients table for follow-ups due, careers-page checks overdue, high-priority gone-cold. | Follow-ups due today match Airtable `Next FU date` filter. Careers-page overdue count correct. Top-priority cold prospects identified. | Airtable sync operational. |
| **DIN/DI/DIVF lane** | Implementation per Block 2, Section 1.2 (Lane 5). DIN: project milestone surfacing. DI: event prep alerts. DIVF: email triage (keyword-based). | DI event alerts fire for Calendar events tagged DI within 14 days. DIVF email triage correctly classifies action vs informational. DIN project milestones surface when due. | Gmail integration operational. Calendar sync operational. |
| **Gmail integration** | Gmail connector: OAuth flow, inbox polling (15-minute cycle), entity classification (Glenborn / DIN / DI / DIVF / Personal), priority scoring, content extraction (subject, sender, date, first 2000 chars). | Inbox poll returns new messages. Entity classification accuracy >= 85% on a 50-message test set (FK validates). Priority scoring ranks action-required above informational. | Google OAuth operational (Sprint 0.1). |

**Demo scenario (Sprint 1.3):** Full 4-lane briefing (Finance, Search Strategy, BD/Client, DIN/DI/DIVF) from live data. Show Gmail classification results for 10 recent emails. FK validates entity classification accuracy.

#### Sprint 1.4 (Week 6)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Connections lane** | Implementation per Block 2, Section 1.2 (Lane 4). Basic matching engine: Mode 1 scoring (candidate to position) using the variable scoring framework from Block 2, Section 3. Nightly match run against active positions. Top 1-3 connections surfaced. | Match scores computed correctly for 10 test candidate-position pairs (FK validates scores and rationale strings). Rationale strings include per-variable breakdown. | Matching algorithm implemented. Airtable sync operational. |
| **Personal lane** | Implementation per Block 2, Section 1.2 (Lane 6). Calendar integration (today + 7 days). Social follow-up detection (notes_for_dinner/Invite updated in 7 days). Content placeholder (no ingestion pipeline yet). | Today's calendar events surfaced. Social follow-ups within 48-hour window detected. Content section shows placeholder: "Content pipeline not yet active." | Calendar sync operational. |
| **Briefing assembly and delivery** | All 6 lanes assembled into single briefing payload. Briefing generation triggered at 06:00 ET (cron). Stored as draft. Delivered via Web UI on session open. | Full 6-lane briefing generates without errors from live data. Briefing payload matches JSON spec (Block 2, Section 1.4). UI displays all lanes with item counts. | All 6 lanes operational. Web UI skeleton. |

**Demo scenario (Sprint 1.4):** Full 6-lane morning briefing from live data. FK reviews every lane, validates item accuracy. Agent explains rationale for top connection suggestion. FK provides feedback on match quality.

**Sign-off gate (Phase 1 Milestone 1 -- Briefing):** FK signs off that the morning briefing is generating accurate, useful output from live data. Briefing format approved for daily use.

#### Sprint 1.5 (Week 7)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Communication Drafting Engine -- client email** | Implement Block 2, Section 4.2.1. Draft follow-up emails for BD lane items. Draft cold outreach for signal-triggered items. Tone: professional, direct, relationship-forward per Feargall voice profile. | 5 draft emails generated from BD lane items. FK rates >= 3/5 on tone accuracy, personalisation, and actionability. Revision rate < 40% (first draft is usable with minor edits). | LLM Gateway operational. BD lane operational. |
| **Communication Drafting Engine -- WhatsApp to Joel** | Implement Block 2, Section 4.2.4. Draft task instructions from Search Strategy lane items. Short, directive, numbered format. | 5 draft WhatsApp messages generated from Search Strategy items. FK rates >= 4/5 on clarity and actionability. Joel confirms format matches his expectations. | LLM Gateway operational. Search Strategy lane operational. |
| **Draft review UI** | Web UI component for reviewing and editing draft communications. Show: recipient, subject, body, template type, triggering briefing item. Edit controls: inline text editing, "shorter"/"warmer"/"add detail" regeneration buttons. Action: "Create Gmail draft" / "Copy to clipboard" / "Discard". | UI displays drafts correctly. Edit regeneration produces visibly different output. "Create Gmail draft" creates a draft in FK's Gmail (verified in Gmail UI). | Web UI skeleton. Gmail draft creation API. |

**Demo scenario (Sprint 1.5):** From the morning briefing BD lane, FK selects a follow-up due item. Agent drafts a follow-up email. FK reviews in draft UI, requests "make it shorter." Agent regenerates. FK approves and creates Gmail draft. Verify draft appears in Gmail.

#### Sprint 1.6 (Week 8)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Communication Drafting Engine -- candidate email** | Implement Block 2, Section 4.2.2. Initial outreach, role briefing, and follow-up templates. | 5 candidate emails drafted. FK rates >= 3/5 on tone and specificity. Client name correctly anonymised in initial outreach. | LLM Gateway operational. |
| **Communication Drafting Engine -- introduction email** | Implement Block 2, Section 4.2.5. Direct introduction format. Rationale included (why these two people should meet). | 3 introduction emails drafted from Connections lane items. Each includes specific rationale. FK rates >= 3/5. | Connections lane operational. |
| **Airtable write -- approval gate** | Implement gated write workflow: agent prepares write payload, presents diff to FK ("Update [field] on [record] from [old] to [new]"), FK approves, agent executes write and logs. | 5 write operations executed through approval gate. Each logged with timestamp, fields changed, old/new values. Audit log queryable. | Airtable PAT with write scope. Audit log store. |

**Demo scenario (Sprint 1.6):** FK reviews Connections lane, approves an introduction. Agent drafts introduction email showing both parties and rationale. FK edits and approves. Then FK says "Mark the Keychain wave as reviewed." Agent presents the Airtable write diff. FK approves. Agent writes to Airtable. Verify in Airtable UI.

#### Sprint 1.7 (Week 9)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Notification system** | Implement Block 3, Section 2. Urgency levels P1-P4. Notification catalogue: Finance alerts (F1-F6), Search alerts (S1-S6), BD alerts (B1-B6). Snooze mechanics. | Notifications fire correctly for 10 test scenarios (stalled position, follow-up due, retainer overdue, etc). Snooze defers notification by correct interval. Escalation fires after snooze limit. | All 6 briefing lanes operational. Working memory. |
| **Trust model -- Phase 1 enforcement** | Implement Block 3, Section 3. All write actions at Phase 1 (Draft). Autonomous reads operational. Approval gate on all writes. Phase promotion metrics tracking (approval count, rejection count, days elapsed). | No write action executes without FK approval. Metrics accurately count approvals and rejections per action category. | Airtable write gate operational. |
| **Audit log** | Full audit logging per Block 3, Section 3.6. Write actions logged with full before/after. Read actions on Critical PII fields logged. | Audit log contains entries for all actions taken during testing. Filterable by action category, date, target system. Exportable as CSV. | Working memory store. |

**Demo scenario (Sprint 1.7):** Trigger a stalled-position notification (modify a test position's status date to 15 days ago). Verify notification appears. Snooze it. Verify re-fire after snooze window. Show the audit log for all write actions taken during the demo.

#### Sprint 1.8 (Week 10)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Voice interface -- push-to-talk** | Implement Block 2, Section 2. Deepgram STT (streaming). ElevenLabs TTS (streaming). Push-to-talk activation. End-to-end voice loop: speak -> transcribe -> orchestrate -> respond via TTS. | Voice loop latency: < 2s for cache-hit queries, < 3.5s for LLM-required responses. Transcription accuracy >= 95% on FK's speech (test with 20 utterances). TTS intelligible and natural-sounding. | Deepgram and ElevenLabs API keys. WebSocket infrastructure. |
| **Voice-to-visual handoff** | When response contains structured data (tables, match lists, draft emails), agent speaks summary and pushes full content to Web UI. | For a briefing request via voice, agent reads lane summaries while UI displays full briefing. For a draft email, agent reads first sentence while UI shows full draft. | Voice interface operational. Web UI operational. |
| **Phase 1 integration test** | End-to-end test: FK opens session via voice. Agent delivers morning briefing (voice + UI). FK drills into BD lane, requests a follow-up email draft. Reviews and approves. Marks a wave as reviewed (Airtable write). All actions logged. | Full workflow completes without errors. FK rates overall experience >= 3/5. | All Phase 1 components operational. |

**Demo scenario (Sprint 1.8):** FK opens a session. "Good morning. What's my briefing?" Agent delivers via voice, with full UI display. FK: "Read me the finance lane." Agent reads top 3 items. FK: "Draft a follow-up to TechVenture." Agent drafts. FK: "Make it shorter." Agent regenerates. FK: "Approve that." Gmail draft created. FK: "Mark Wave 3 as reviewed." Agent presents diff, FK approves, Airtable updated.

**Sign-off gate (Phase 1 Complete):** FK confirms all Phase 1 deliverables are operational and producing useful output. Daily briefing approved for production use. Voice interface approved. Communication drafting meets tone expectations. All Phase 1 acceptance criteria met.

---

### 1.4 Phase 2 -- Matching & Automation (Weeks 11-18)

Phase 2 delivers: full Mode 1 recruiting match, Mode 3 BD intro drafting, bio generation pipeline integration, boolean string generation, DIVF email monitoring, missing-company queue, Airtable view filter helper, YAMM/SendGrid segment support.

#### Sprint 2.1 (Week 11)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Full Mode 1 matching engine** | Complete candidate-to-position matching per Block 2, Section 3.3-3.4 (Mode 1). All 11 variables scored. Hard gates on Function (V1) and Seniority (V2). Weighted scoring. Threshold: >= 60 strong, 45-59 potential, < 45 weak. | 20 candidate-position pairs scored. FK validates: scores directionally correct for 18/20 (90%). Hard gates correctly disqualify candidates with wrong function or seniority. Rationale strings accurate. | Airtable sync with all required fields. Matching algorithm framework from Sprint 1.4. |
| **Match output with rationale** | Every match includes a human-readable rationale string per Block 2, Section 3.7. Per-variable scores displayed. | FK can read and understand rationale for each match. Rationale correctly identifies the strongest and weakest match dimensions. | Mode 1 engine operational. |

#### Sprint 2.2 (Week 12)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Mode 3 BD matching** | Glenborn BD matching per Block 2, Section 3.4 (Mode 3). Industry fit, vertical fit, BD priority, trigger signals, relationship strength, candidate depth. | 10 target firms scored for BD fit. FK validates 8/10 directionally correct. Trigger signals (funding, headcount) correctly boost scores. | PeerSignal/Crunchbase integration (read). Airtable sync. |
| **Mode 3 intro drafting** | Cold outreach and warm outreach email drafting triggered by Mode 3 scores. References specific trigger signals. | 5 BD outreach emails drafted. Each references the specific trigger signal (e.g. "Following your recent Series B..."). FK rates >= 3/5 on relevance and tone. | Communication Drafting Engine. Mode 3 engine. |
| **Boolean string generation** | Implement Block 2, Section 5.5. Given a Position, generate precise + broad + adjacent boolean strings. Incorporate Joel Search Comments history. Drift warnings. | 5 positions produce 3 string variants each. FK validates: precise string is on-target, broad string has appropriate coverage, adjacent string is creative but relevant. Drift warnings reference actual Joel comments. | Airtable sync (Waves table with Joel Search Comments). LLM Gateway. |

#### Sprint 2.3 (Week 13)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Bio generation pipeline integration** | Connect to existing Claude API bio automation in Airtable. Agent reads bio pipeline status (Bio Ready toggle, Chat GPT bio field, Final Bio to Customer). Agent can trigger bio generation for a candidate on FK instruction. | Agent correctly reads bio pipeline status for 10 candidates. On instruction, agent triggers bio generation (via Airtable automation). Generated bio appears in Chat GPT bio field. | Existing Airtable automation. Airtable write gate. |
| **Missing-company queue** | Implement Block 2, Section 5.3. Standing queue: candidates where Check firm flag = true OR Current_firm populated but Activelinkcurrentfirm is null. Fuzzy matching suggestions. | Queue count matches manual Airtable filter. Top 10 queue items include fuzzy-match suggestions with confidence scores. Suggestions with confidence > 0.9 are accurate 90% of the time. | Airtable sync. Fuzzy matching library (Levenshtein or similar). |
| **DIVF email monitoring** | Implement Block 3, Section 6.5. Gmail triage for DIVF senders. Keyword classification: action vs informational. Surface in briefing DIN/DI/DIVF lane. | 20 DIVF emails correctly classified (action vs informational). FK validates: action items surfaced correctly, informational items suppressed from daily briefing. | Gmail integration. Entity classification. |

#### Sprint 2.4 (Week 14)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Airtable view creation helper** | Implement Block 2, Section 5.1. Given a Position, generate Airtable filter formula from matching criteria. Estimate pool size. Suggest expansions. | 3 positions produce filter formulas. Pool size estimates within 20% of actual Airtable count. Expansion suggestions are relevant (FK validates). | Airtable sync. Matching engine. |
| **Candidate cycling workflow** | Implement Block 2, Section 5.2. Pre-cycle: prioritised URL list for cycler. Post-cycle: detect changes (title, city, open-to-opps, missing company). Generate cleanup queue as structured task list. | Post-cycle cleanup queue correctly identifies title changes, city changes, and newly-open-to-opps candidates from a test cycler sweep. | Airtable sync (detect modified records). |

#### Sprint 2.5 (Week 15)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **YAMM/SendGrid segment workflow** | Implement Block 2, Section 5.7. Agent generates Airtable filter from FK's natural-language segment description. Reports pool size and email coverage. Drafts email copy. Exports to Google Sheets (YAMM) or SendGrid contact list. | 3 segment queries return correct candidate pools. Email copy drafted. Google Sheets export contains correct merge fields. SendGrid contact list created via API. | SendGrid integration. Google Sheets API. Communication Drafting Engine. |
| **Feedback loop -- match calibration** | Implement Block 2, Section 3.8. Capture FK accept/reject/override signals on match suggestions. Store in long-term memory. | 10 feedback signals captured and stored. Agent can report: "You've approved 8 of 10 Mode 1 matches this week. Average score of approved matches: 72." | Long-term memory store (vector store or structured DB). |

#### Sprint 2.6 (Week 16)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Airtable webhooks** | Register webhooks for Candidates, Waves, Deals tables. On change, invalidate affected records in local cache and trigger immediate re-sync. | Webhook fires within 60 seconds of Airtable record change. Cache updates within 90 seconds of change. Polling fallback operational if webhook fails. | Airtable PAT with `webhook:manage` scope. |
| **Meeting capture mode** | Implement Block 2, Section 2.6-2.7. Streaming transcription with diarisation. Post-call summary: action items, entity mentions, push-to-action payloads. | 2 test meetings captured. Transcripts accurate. Post-call summary identifies action items and entity mentions. Push-to-action payloads correctly pre-fill Airtable records. | Deepgram streaming (from Sprint 1.8). Diarisation enabled. |

#### Sprint 2.7 (Week 17)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **InMail template management** | Implement Block 2, Section 5.9. Template library indexed. Template selection suggestions per wave. Template refresh flagging (> 90 days). | Template library contains all Joel-provided templates. Agent suggests appropriate template for 5 test waves. Refresh alerts fire for templates > 90 days old. | Joel provides templates (Sprint 0.3). |
| **Cycler watchlist management** | Implement Block 2, Section 5.8. Add-to-watchlist suggestions for search views. Remove-for-placed/rejected. Monthly cleanup prompt. | Agent correctly identifies candidates not on watchlist. Removal suggestions include all placed/mismatched candidates. | Cycler watchlist data (Sprint 0.3). |

#### Sprint 2.8 (Week 18)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Phase 2 integration test** | End-to-end: FK requests a match for an active position. Agent scores candidates, presents ranked list with rationale. FK approves top match, agent drafts outreach email. FK requests a boolean string for a new search. Agent generates 3 variants. FK requests a candidate segment for mass email. Agent generates filter, pool, and copy. | Full workflow completes without errors. FK rates matching accuracy >= 4/5 and drafting quality >= 3/5. | All Phase 2 components operational. |
| **Trust model -- Phase 2 promotion evaluation** | Review all action categories against Phase 2 promotion criteria (Block 3, Section 3.3). Present promotion-eligible categories to FK. | Metrics accurately reported for each action category. FK makes promotion decisions. At least 2 categories promoted to Phase 2 (Selective Autonomy). | Sufficient action history (accumulated during Phases 1-2). |

**Sign-off gate (Phase 2 Complete):** FK confirms Mode 1 matching produces useful ranked candidates. Mode 3 BD matching identifies correct targets. Boolean strings are actionable. Communication drafting quality is acceptable. Bio pipeline integration works. DIVF email monitoring reduces FK's email triage time.

---

### 1.5 Phase 3 -- Advanced Features (Weeks 19-26)

Phase 3 delivers: Mode 2 career advisory, Mode 4 European firm advisory, Mode 5 Irish/expat affinity matching, Mode 6 event pre-brief and post-event capture, content curation pipeline, CFO/COO Summit tracking, proactive tag suggestions, auto-anonymise JD, plugin enhancements spec, DIN entity flag and project tracking.

#### Sprint 3.1 (Week 19)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Mode 2 -- career advisory** | Candidate-to-market matching per Block 2, Section 3.4 (Mode 2). Target company list from All Companies. Positioning narrative (function/seniority/industry lead). LinkedIn/resume optimisation advice. | 3 career advisory outputs generated. FK validates: target company lists are relevant, positioning advice follows Feargall's IP rules (function stability, industry/vertical change risk, location constants). | All Companies table synced. Mode 1 engine (reused with Mode 2 weights). |
| **Mode 4 -- European firm GTM advisory** | Advisory output per Block 2, Section 3.4 (Mode 4) and Block 3, Section 1.3. Structured memo: US readiness, location recommendation, first hire profile, scaling timeline, comp benchmarks. | 3 advisory memos generated for test firms. FK validates: recommendations follow his IP framework. Comp benchmarks accurate (2026 ranges). Location recommendations match vertical-to-city mapping. | LLM Gateway. Mode 4 IP framework in system prompt. |

#### Sprint 3.2 (Week 20)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Mode 5 -- Irish/expat affinity matching** | Implement Block 2, Section 3.4 (Mode 5). V12 Irish Affinity activated with weight 8. Sub-signals scored (expat, generation, geographic origin, university, organisations). | 10 DIN connection suggestions generated. FK validates: Irish affinity scores are directionally correct. Irish expats score highest. Sub-signals (shared university, same county) correctly boost scores. | Irish affinity fields backfilled (Sprint 0.2 plan executed). Mode 1/3 engine with V12 activated. |
| **Mode 6 -- event matching** | Implement Block 2, Section 3.4 (Mode 6). V13 Personal Signals scored. Pre-event briefing from guest list. Post-event follow-up queue. | Given a 20-person guest list, agent generates pre-event briefing with prioritised introduction suggestions. Post-event: follow-up queue generated within 48-hour window. FK validates introduction quality. | Calendar sync. Personal signal data in Candidates table. |

#### Sprint 3.3 (Week 21)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Content curation pipeline** | Implement Block 3, Section 1.5. RSS feed ingestion for newsletters. Manual URL/screenshot ingestion. Article summarisation. Relevance scoring. Entity extraction. | 10 content items ingested (5 RSS, 5 manual). Summaries accurate. Relevance scores match FK's judgment for 8/10. Entity matches cross-referenced against Airtable. | LLM Gateway. RSS feed configuration. |
| **LinkedIn post drafting** | Implement Block 3, Section 1.6. Share-with-commentary, original thought post, event recap, article promotion. Anti-pattern enforcement (no "excited to share", no hashtag spam). | 5 LinkedIn posts drafted. FK rates >= 3/5 on voice accuracy. Zero anti-pattern violations. | Content pipeline. Communication Drafting Engine. |

#### Sprint 3.4 (Week 22)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Tag suggestion workflow** | Implement Block 2, Section 5.4. New company: suggest core tag, parent tag, vertical, persona. Existing company audit: surface under-tagged or outdated. Ecosystem map ingestion: OCR + batch company extraction. | 10 new companies tagged with suggestions. FK validates: 8/10 core tag suggestions are correct. 1 ecosystem map processed with company extraction. | LLM Gateway. Industry Tags table synced. OCR capability (Claude vision). |
| **CFO/COO Summit tracker** | Implement Block 3, Section 1.4. Full data model. Morning briefing integration (sponsor follow-ups, speaker outreach, save-the-date alerts). | Summit tracker loaded with FK's data (from Sprint 0.3). Briefing items surface for overdue sponsor follow-ups. FK validates alert timing and content. | Summit lists (Sprint 0.3). Notification system. |

#### Sprint 3.5 (Week 23)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Auto-anonymise JD workflow** | Implement Block 2, Section 5.6. On Position status change to Active, strip client identity, present anonymised JD draft. On approval, post to WordPress. 14-day refresh timer. On Close/Hold, archive. | 3 JDs anonymised. Client name, address, and named executives removed. Generic framing applied. WordPress post created successfully. Refresh timer fires after 14 days. | WordPress API (Sprint 0.3). Positions table sync. |
| **DIN entity flag and project tracking** | Entity flag field operational (from Sprint 0.1). DIN project tracker (Block 3, Section 6.3) fully functional. David Beatty communications drafted. | DIN-flagged records correctly filtered. 2 DIN projects tracked with milestones. Agent drafts DIN communication for FK to send to David Beatty. | Entity flag field. DIN project data model. |

#### Sprint 3.6 (Week 24)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Article library ingestion** | Ingest FK's 30+ articles per Block 3, Section 1.2. Batch processing. Structured summaries. Video topic generation (2 per article). Master index. | All articles ingested. 60+ video topics generated. Master index delivered with theme distribution. FK validates: video topics are actionable and on-brand. | Article files (Sprint 0.3). LLM Gateway. |
| **Plugin enhancement spec** | Detailed technical specification for Chrome plugin enhancements: career start date capture, tenure rating algorithm display. Spec delivered to plugin developer. | Spec document complete with: data flow, UI wireframes, Airtable field mappings, tenure algorithm pseudocode. FK approves spec. | Tenure rating algorithm (Sprint 0.2). Plugin developer identified. |

#### Sprint 3.7 (Week 25)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Tax day tracking** | Implement Block 3, Section 6.6. Calendar-based NYC/NYS day counting. Alert thresholds (150, 170, 180 days). Projection based on current rate. | Tax tracker shows correct day count based on Calendar location data. Alert fires when test data crosses 150-day threshold. Projection is reasonable. | Calendar sync. Personal lane operational. |
| **Brdg/intro platform integration** | If approved in Sprint 0.3: implement double opt-in introduction workflow via Brdg API. If deferred: document integration spec for future build. | If implemented: 2 test introductions sent via Brdg. Status tracking operational (pending/accepted/declined). If deferred: spec document delivered. | Brdg evaluation (Sprint 0.3). |

#### Sprint 3.8 (Week 26)

| Deliverable | Description | Acceptance Criteria | Dependencies |
|-------------|-------------|---------------------|--------------|
| **Phase 3 integration test** | End-to-end across all modes: FK requests a DIN introduction (Mode 5). Agent scores with Irish affinity. FK requests career advisory for a candidate (Mode 2). Agent generates target list and positioning narrative. FK shares an ecosystem map. Agent extracts companies and suggests tags. | All workflows complete without errors. FK rates overall system utility >= 4/5. | All Phase 3 components operational. |
| **Full system regression test** | Re-run all acceptance criteria from Phases 1-3. Verify no regressions. Performance benchmarks: briefing generation < 30 seconds, voice loop < 3 seconds, match scoring < 5 seconds per candidate. | Zero critical regressions. Performance within targets. | All components operational. |
| **Production readiness review** | Security checklist: all credentials encrypted, audit logging operational, GDPR data flows documented, DPA status confirmed for all sub-processors. Operational runbook (Section 3 of this document) reviewed and approved. | Security checklist 100% passed. Runbook reviewed by FK and Builder. No blockers to production use. | All components. |

**Sign-off gate (Phase 3 Complete / System Launch):** FK confirms all 6 matching modes operational. Content pipeline active. Summit tracker live. Tag suggestions useful. DIN matching functional. System approved for full daily production use.

---

## 2. Acceptance Criteria & Test Scenarios

### 2.1 Morning Briefing

**AC-BR-01: Briefing generates on schedule**
- **Given** the system is running and Airtable is accessible
- **When** the 06:00 ET cron trigger fires
- **Then** a complete 6-lane briefing is generated within 60 seconds, stored as draft, and marked READY

**AC-BR-02: Briefing handles data unavailability**
- **Given** the Airtable API is unreachable
- **When** briefing generation fires
- **Then** each lane displays cached data with a warning: "Using cached data from {timestamp}" and no lane crashes or produces empty output without explanation

**AC-BR-03: Finance lane accuracy**
- **Given** 5 active positions exist with varying forecast, probability, and status values
- **When** the Finance lane generates
- **Then** the top 3 by net forecast are correctly identified, stalled positions (14+ days) are flagged, and the week-over-week delta is computed accurately against the prior snapshot

**AC-BR-04: Search Strategy lane -- pending reviews**
- **Given** 3 Waves have Review status = 'Owner TO Start'
- **When** the Search Strategy lane generates
- **Then** all 3 appear ranked by linked Position net forecast descending, each with 2-3 sourcing ideas

**AC-BR-05: BD lane -- follow-ups due**
- **Given** 4 clients have Next FU date <= today
- **When** the BD/Client lane generates
- **Then** all 4 appear ranked by most overdue first, then by PriorityBD descending

**AC-BR-06: Connections lane -- threshold enforcement**
- **Given** the matching engine runs nightly
- **When** no match scores above 40
- **Then** the Connections lane displays: "No high-confidence connections today" with the nearest-miss candidate and score

**AC-BR-07: DIN/DI/DIVF lane -- omission when empty**
- **Given** no DIN milestones are due, no DI events within 14 days, and no DIVF emails requiring action
- **When** the DIN/DI/DIVF lane generates
- **Then** the lane is omitted from the briefing entirely (not shown as empty)

**AC-BR-08: Briefing regeneration**
- **Given** a briefing was generated at 06:00 and FK has not opened a session
- **When** 08:00 ET arrives
- **Then** the briefing regenerates with fresh data and replaces the stale version

### 2.2 Matching Modes 1-6

**AC-MA-01: Mode 1 hard gate -- function**
- **Given** a candidate with Function_Tags = 'Engineering' and a position requiring Sales
- **When** Mode 1 matching runs
- **Then** the candidate is disqualified regardless of other variable scores, with explanation: "Function mismatch: Engineering vs required Sales"

**AC-MA-02: Mode 1 hard gate -- seniority**
- **Given** a candidate with Level_Tags = 'IC' and a position requiring VP
- **When** Mode 1 matching runs
- **Then** the candidate is disqualified with explanation: "Seniority gap: IC vs required VP (3+ levels apart)"

**AC-MA-03: Mode 1 comp flag**
- **Given** a candidate with OTE $350k and a position with Base High $280k
- **When** Mode 1 matching runs
- **Then** the candidate is NOT disqualified but V5 scores < 4, and a flag appears: "Comp gap: candidate $350k OTE vs position range ceiling $280k (25% above). Discuss with Feargall."

**AC-MA-04: Mode 1 industry + vertical floor**
- **Given** a candidate with zero overlapping industry tags AND zero overlapping vertical tags with the target position
- **When** Mode 1 matching runs
- **Then** the candidate is flagged as "weak industry fit" (V3 + V4 combined weighted score < floor) but not disqualified

**AC-MA-05: Mode 2 positioning output**
- **Given** a candidate with Function=Sales, Level=Director, Industry=salestech, Vertical=finserv
- **When** Mode 2 career advisory runs
- **Then** output includes: target company list filtered by matching tags, positioning narrative leading with Sales + Director + salestech, LinkedIn optimisation recommendations referencing specific keywords

**AC-MA-06: Mode 3 trigger signal bonus**
- **Given** a target company with recent $45M Series B funding (PeerSignal data < 7 days old)
- **When** Mode 3 BD scoring runs
- **Then** the trigger signal bonus is applied, and the drafted outreach email references the specific funding round

**AC-MA-07: Mode 5 Irish affinity scoring**
- **Given** Candidate A is an Irish expat (born Dublin, living NYC) and Candidate B is 3rd generation Irish with no active involvement
- **When** Mode 5 matching runs for a DIN introduction
- **Then** Candidate A scores V12 = 10 and Candidate B scores V12 = 3, and the rationale string explains the scoring difference

**AC-MA-08: Mode 6 personal signals**
- **Given** two contacts who share: sports (golf), kids' school (same school), and country (both Irish expats)
- **When** Mode 6 matching runs
- **Then** V13 scores >= 7 (3 for country + 2 for sports + 2 for school) and the rationale includes all three signals

**AC-MA-09: Feedback loop -- accept signal**
- **Given** FK approves a match suggestion
- **When** the approval is captured
- **Then** the match profile and score are stored as a positive calibration signal, and the feedback count for the relevant mode increments by 1

**AC-MA-10: Tie-breaking**
- **Given** two candidates with identical overall scores (within 2 points) for the same position
- **When** results are ranked
- **Then** the candidate with the more recent Airtable update date ranks higher, and if equal, the candidate with open_to_opps = true ranks higher

### 2.3 Communication Drafting

**AC-CD-01: Client email personalisation**
- **Given** a client follow-up where FU notes contain "Discussed CRO search. Waiting on board approval"
- **When** a follow-up email is drafted
- **Then** the email references the specific topic ("Following up on our conversation about the CRO search -- has the board reached a decision?")

**AC-CD-02: WhatsApp to Joel -- format**
- **Given** a multi-step task instruction for Joel
- **When** a WhatsApp message is drafted
- **Then** the output is: numbered steps, under 80 words, no pleasantries, plain text with *bold* for emphasis only

**AC-CD-03: JD anonymisation**
- **Given** a JD containing client name "Keychain", CEO name "John Smith", and office address "123 Broadway, NYC"
- **When** auto-anonymisation runs
- **Then** all three identifiers are removed and replaced with generic framing: "Our client, a [stage] [industry] company based in NYC..."

**AC-CD-04: Introduction email specificity**
- **Given** a Connections lane introduction suggestion with rationale
- **When** an introduction email is drafted
- **Then** the email includes a specific reason these two people should meet (not generic "you two should connect") drawn from the matching rationale

**AC-CD-05: Anti-pattern enforcement**
- **Given** a request to draft a LinkedIn post
- **When** the post is generated
- **Then** the output contains zero instances of: "I'm excited to share", "Great article by", more than 3 hashtags, or summary-style hooks

### 2.4 Workflow Automation

**AC-WF-01: Airtable view filter generation**
- **Given** FK requests a view for "Keychain VP Sales NYC"
- **When** the agent generates the filter
- **Then** the formula includes: Function_Tags contains 'Sales', Level_Tags contains 'VP' or 'Director', industry tags from client record, City = 'New York' or Remote tolerance >= 7

**AC-WF-02: Post-cycle cleanup queue**
- **Given** a cycler sweep has run on a candidate view
- **When** post-cycle analysis runs
- **Then** the cleanup queue correctly categorises changes into: missing company (unlinked firms), title changes (potential function/level updates), city changes, and newly open-to-opps

**AC-WF-03: Missing-company fuzzy match**
- **Given** a candidate with Current_firm = "DataGuard Inc" and a company record named "DataGuard" exists
- **When** fuzzy matching runs
- **Then** the match is suggested with confidence > 0.85 and the company record ID is provided for Joel's confirmation

**AC-WF-04: Tag suggestion -- new company**
- **Given** a newly added company with Description = "AI-powered data governance platform for enterprise compliance"
- **When** tag suggestion runs
- **Then** suggestions include: core tag in {datagov, compliance, data privacy}, parent tag = 'data', vertical suggestions include 'finserv', persona suggestions include 'Operations' or 'Finance'

**AC-WF-05: WordPress JD lifecycle**
- **Given** a Position with Status changed to 'Active'
- **When** the auto-anonymise workflow triggers
- **Then** an anonymised JD draft is presented, and on approval, a WordPress post is created with correct tags (function, seniority, location, industry)

### 2.5 Information Ingestion

**AC-IN-01: Gmail entity classification**
- **Given** 50 test emails from known senders across all 5 entities
- **When** entity classification runs
- **Then** accuracy >= 85% (43/50 correct). Misclassifications are logged for review.

**AC-IN-02: DIVF email triage**
- **Given** a DIVF email containing "please review the bridge round proposal and approve"
- **When** keyword triage runs
- **Then** the email is classified as action-required and surfaces in the briefing with P2 urgency

**AC-IN-03: Content ingestion deduplication**
- **Given** FK shares a URL that was already ingested 3 days ago
- **When** ingestion processes the URL
- **Then** the agent responds: "You saved this on {date}" and does not re-process or create a duplicate entry

**AC-IN-04: Ecosystem map company extraction**
- **Given** FK uploads a MAD AI landscape image with 50 company logos/names
- **When** OCR and extraction runs
- **Then** >= 40 company names are extracted (80%+ recall). Each is cross-referenced against All Companies. New companies flagged for creation with suggested tags.

**AC-IN-05: Meeting capture post-call summary**
- **Given** a 30-minute meeting capture with 2 speakers
- **When** capture ends and post-call processing runs
- **Then** summary includes: key discussion points, action items with owners, entities mentioned with Airtable matches, and push-to-action payloads for creating records

### 2.6 Edge Cases

**EC-01: Empty Airtable tables**
- **Given** the Positions table has zero active records
- **When** the Finance lane generates
- **Then** the lane displays: "No active positions. Review BD lane for pipeline rebuild." The briefing does not crash.

**EC-02: Candidate with no employment history**
- **Given** a candidate record with no linked companies and no raw company data
- **When** matching runs
- **Then** V3 (Industry) and V4 (Vertical) score 0. Tenure rating returns "Insufficient data." Match proceeds with available variables only.

**EC-03: Position with no salary range**
- **Given** a position where BaseLow and Base High are both null
- **When** matching runs
- **Then** V5 (Comp) is scored N/A (excluded from weighted calculation, denominator adjusted). Rationale notes: "No comp range specified for this position."

**EC-04: Concurrent Airtable modifications**
- **Given** Joel updates a Wave record while the agent is mid-sync
- **When** incremental sync runs
- **Then** the update is captured on the next sync cycle (within 2 hours or via webhook). No data corruption in the local cache.

**EC-05: Gmail OAuth token expiry**
- **Given** the Gmail OAuth refresh token expires or is revoked
- **When** the next Gmail poll fires
- **Then** the agent surfaces a P1 alert: "Gmail access lost. Re-authenticate to restore email monitoring." Briefing generates without Gmail data, noting: "Email data unavailable."

**EC-06: LLM rate limit hit**
- **Given** the Claude API returns 429 (rate limited) during briefing generation
- **When** the retry logic fires
- **Then** exponential backoff with max 3 retries. If all retries fail, briefing generates without LLM-dependent items (sourcing ideas, connection suggestions) and notes: "AI-generated suggestions temporarily unavailable."

**EC-07: Cross-entity data leak prevention**
- **Given** FK is in DIN context and asks "What's the fee percentage for the Keychain search?"
- **When** the agent processes the request
- **Then** the agent responds: "Fee information is Glenborn commercial data and not available in DIN context. Switch to Glenborn to access pipeline details."

---

## 3. Operational Runbook

### 3.1 Daily Operations

| Task | Owner | Procedure | Verification |
|------|-------|-----------|-------------|
| **Briefing generation check** | Automated (cron) + Builder on-call | 06:00 ET cron fires. Verify briefing status = READY by 06:05. If FAILED, check: Airtable API health, Gmail API health, Claude API health. Restart briefing generation. | Dashboard: briefing_status widget shows READY with timestamp. Alert if status != READY by 06:10. |
| **Airtable sync health** | Automated | Incremental sync runs on schedule (2h/4h per table). Monitor sync lag: if any table's last_sync exceeds 2x its scheduled interval, alert. | Dashboard: per-table last_sync_timestamp and record_count. Alert if sync_lag > 2x interval. |
| **Gmail poll health** | Automated | 15-minute poll cycle. Monitor for OAuth token expiry, API errors, classification accuracy drift. | Dashboard: last_poll_timestamp, emails_classified_today, classification_confidence_avg. Alert if poll gap > 30 min. |
| **LLM Gateway health** | Automated | Monitor: API response times, error rates, cache hit rates, token usage. | Dashboard: avg_latency, error_rate (target < 1%), cache_hit_rate (target > 60%), daily_token_usage. Alert if error_rate > 5% or latency > 10s avg. |
| **Audit log review** | Builder on-call | Spot-check 5 random autonomous actions (if any categories at Phase 2+). Verify correctness. | Manual check. Log any anomalies. |

### 3.2 Weekly Operations

| Task | Owner | Procedure | Verification |
|------|-------|-----------|-------------|
| **Pipeline snapshot** | Automated (Sunday midnight) | Working memory stores weekly snapshot: total net forecast, position status distribution, wave counts, deal stage distribution. Verify snapshot stored. | Query working memory for latest snapshot. Compare record count against Airtable. |
| **Missing-company queue review** | Joel (via agent) | Agent surfaces queue size in weekly digest. Joel works top-priority items. Builder monitors queue trend. | Queue size trending downward week-over-week, or stable if new cycler data is adding to it proportionally. |
| **Tag suggestion review** | FK + Joel | Agent surfaces weekly tag suggestion batch. FK/Joel reviews and approves/rejects. Builder monitors acceptance rate for Phase 2 promotion metrics. | Tag suggestion acceptance rate tracked. Target: > 80% accepted. |
| **Content pipeline review** | FK | Review flagged content items in Personal lane. Approve/dismiss/save. Builder monitors content ingestion volume and relevance scoring accuracy. | Content items reviewed. Relevance scores calibrated against FK's judgment. |
| **Feedback signal report** | Automated | Agent generates: match accept/reject counts by mode, draft revision rates by template type, notification snooze patterns. | Report delivered in weekly digest or on-demand. |

### 3.3 Monthly Operations

| Task | Owner | Procedure | Verification |
|------|-------|-----------|-------------|
| **Matching weight calibration** | Automated + FK review | Monthly calibration run: aggregate all feedback signals (min 20 per mode). Compute suggested weight adjustments (max +/- 1 per variable). Present to FK for approval. | Calibration report delivered. FK reviews and approves/rejects adjustments. Weight changes logged with before/after values. |
| **Trust model phase review** | Builder + FK | Review all action categories against Phase 2/3 promotion criteria. Present eligible categories. Review any auto-demotions. | Phase status report for all categories. Promotions/demotions documented. |
| **API credential rotation** | Builder | Rotate: Claude API key (quarterly), Airtable PAT (if not auto-rotating), SendGrid API key. Refresh OAuth tokens. Verify all connections post-rotation. | All integrations functional after rotation. No service interruption. |
| **Data quality audit** | Builder | Run: orphan record check (candidates linked to deleted companies), tag consistency check (companies with zero tags), stale record check (records not updated in 180+ days). | Audit report with action items. Queue critical fixes. |
| **Security review** | Builder | Review: audit log for unusual access patterns, credential usage patterns, failed auth attempts, data export volumes. Update DPA status for all sub-processors. | Security report. No unresolved anomalies. |
| **Performance benchmarking** | Builder | Measure and record: briefing generation time, voice loop latency, match scoring throughput, Airtable sync duration. Compare against targets. | Performance report. Regressions flagged and investigated. |

### 3.4 Model Fine-Tuning & Prompt Management

| Activity | Frequency | Procedure |
|----------|-----------|-----------|
| **System prompt updates** | As needed (triggered by FK feedback or workflow changes) | All system prompts version-controlled. Changes go through: draft -> FK review -> A/B test (run 10 outputs with old vs new prompt) -> promote. Rollback available to any prior version. |
| **Matching algorithm tuning** | Monthly (calibration cycle) | Weight adjustments from feedback signals. Threshold adjustments from FK overrides. New variable addition requires: FK approval, 30-day test period, minimum 50 scored pairs before production. |
| **Tone calibration** | Quarterly | Sample 20 recent drafts across all template types. FK rates each 1-5 on tone accuracy. If average < 3.5, update tone profile in system prompt. Re-test with 10 new drafts. |
| **Claude model version upgrades** | As new models release | Test new model against 50 standardised prompts (briefing, matching, drafting, advisory). Compare output quality, latency, token usage. Promote only if: quality >= current model, latency <= 120% of current. FK reviews 10 sample outputs before promotion. |
| **Prompt caching optimisation** | Monthly | Review cache hit rates per prompt category. If cache hit rate < 50% for a category, investigate: prompt structure changes, system prompt drift, conversation length issues. Target: > 60% cache hit rate overall. |

### 3.5 Airtable Schema Changes

| Change Type | Procedure | Impact Assessment |
|-------------|-----------|-------------------|
| **New field added to existing table** | Detect via schema audit (weekly). If field is relevant to agent workflows: update field mappings in connector, update cache schema, test sync. If irrelevant: no action. | Low impact if additive. Agent ignores unknown fields by default. |
| **Field renamed** | Detect via schema audit. Update ALL references: connector field mappings, prompt templates, filter formulas, matching variables. Test end-to-end. | Medium impact. Requires code changes. Rollback: revert field name in Airtable. |
| **Field deleted** | Detect via schema audit. Remove references. Handle gracefully: if a referenced field returns null/missing, log warning and exclude from calculations (do not crash). | Medium-high impact. Requires code changes + null handling. |
| **New table added** | Evaluate relevance. If part of agent workflows: build connector, add to sync schedule, update schema docs. If not: ignore. | Low impact (additive). |
| **Table deleted** | Emergency: all queries to that table will fail. Circuit breaker in connector catches API errors. Agent degrades gracefully for workflows dependent on that table. Alert Builder immediately. | Critical impact. Requires immediate response. |
| **Dropdown/multi-select options changed** | Detect via schema audit. Update: filter formulas, matching variable scoring (if options map to scores), prompt templates that reference specific values. | Low-medium impact. Mostly in filter formulas and matching logic. |

### 3.6 API Deprecation Handling

| API | Deprecation Risk | Mitigation |
|-----|------------------|------------|
| **Airtable REST API** | Low (stable, well-maintained). Airtable has not deprecated v0 despite age. | Monitor Airtable changelog. If v1 announced: allocate 2 sprints for migration. |
| **Gmail / Calendar / Drive APIs** | Low (Google Workspace APIs are long-lived). Scope changes possible. | Monitor Google API deprecation notices. OAuth scope changes may require re-consent from FK. |
| **Claude API (Anthropic)** | Medium (model versions evolve). API structure stable but model naming changes. | Pin to specific model version in config. Test new versions before promoting. API wrapper absorbs version changes. |
| **Deepgram / ElevenLabs** | Medium (startup APIs may change more frequently). | Abstract behind STT/TTS interfaces. Fallback to alternatives (Whisper, Play.ht) tested quarterly. |
| **WordPress REST API** | Low. | Standard WordPress. Monitor plugin compatibility if custom plugins used. |
| **SendGrid** | Low (Twilio-backed, stable). | Monitor for deprecation notices. YAMM is the fallback for mass email. |
| **PeerSignal / Crunchbase** | Medium (pricing changes, API access tier changes). | Cache aggressively (7-day TTL). Manual research as fallback. |

### 3.7 Incident Response

| Severity | Definition | Response Time | Procedure |
|----------|-----------|---------------|-----------|
| **SEV-1: System Down** | Morning briefing cannot generate. Voice interface non-functional. All integrations failing. | 15 minutes to acknowledge. 1 hour to restore. | Page Builder on-call. Check: infrastructure (server/process running), API keys (expiry/revocation), network (DNS, TLS). Restore from last known good state. Notify FK: "System temporarily unavailable. Using last cached briefing." |
| **SEV-2: Major Feature Degraded** | One or more briefing lanes failing. Matching engine returning errors. Communication drafting unavailable. Voice working but high latency (> 5s). | 30 minutes to acknowledge. 4 hours to restore. | Alert Builder on-call. Isolate failing component. Enable circuit breaker for affected integration. Briefing generates with degraded lanes (show cached data + warning). |
| **SEV-3: Minor Issue** | Single integration intermittent. Cache sync delayed. One notification not firing. Cosmetic UI issue. | 4 hours to acknowledge. Next business day to resolve. | Log issue. Monitor for recurrence. Fix in next sprint if not self-resolving. |
| **SEV-4: Enhancement Request** | FK requests a change or improvement that is not a bug. | Acknowledge same day. Prioritise in next sprint planning. | Add to backlog. Evaluate against current sprint capacity. |

**Post-incident process:**
1. Incident report within 24 hours (SEV-1/2): timeline, root cause, impact, resolution, prevention measures.
2. If data integrity was affected: full audit of affected records. Restore from backup if needed.
3. If PII was exposed: trigger breach response protocol (Block 3, Section 4.9).
4. Update runbook with new failure mode and resolution steps.

---

## 4. Success Metrics & KPIs

### 4.1 Metric Definitions

| # | Metric | Definition | Measurement Method | Target (Month 1) | Target (Month 3) | Target (Month 6) |
|---|--------|------------|-------------------|-------------------|-------------------|-------------------|
| K1 | **Time saved -- daily** | Hours FK saves per day on tasks the agent now handles (briefing review, email drafting, matching, data lookup). Measured by FK self-report (weekly survey, 1 question: "How many hours did the agent save you this week?") averaged to daily. | FK weekly self-report | 1 hour/day | 2 hours/day | 3+ hours/day |
| K2 | **Briefing acceptance rate** | Percentage of morning briefing items that FK acts on (approve, draft, follow up) vs dismisses without action. Higher = more relevant briefing. | Agent tracks: items_acted_on / items_generated per briefing. Dismiss = not acted on. | >= 50% | >= 65% | >= 75% |
| K3 | **Match hit rate (Mode 1)** | Percentage of Mode 1 match suggestions (score >= 60) that FK approves for presentation to client. | Agent tracks: matches_approved / matches_surfaced per mode. | >= 40% | >= 55% | >= 70% |
| K4 | **Match hit rate (Mode 3 BD)** | Percentage of Mode 3 BD suggestions that FK acts on (drafts outreach, schedules follow-up). | Same method as K3. | >= 30% | >= 45% | >= 55% |
| K5 | **Forecast accuracy** | Correlation between agent's pipeline summary (Net forecast, Close Probability) and actual placement outcomes over 90-day rolling window. Measured as: actual placements / predicted placements within +/- 20%. | Compare 90-day forecast snapshot against actual outcomes. | Baseline (measuring only) | Within 30% | Within 20% |
| K6 | **BD compliance -- follow-up adherence** | Percentage of scheduled client follow-ups (Next FU date) completed within 48 hours of due date. "Completed" = email sent or call logged. | Agent tracks: follow-ups completed on time / follow-ups due. | >= 60% | >= 80% | >= 90% |
| K7 | **Cycle time -- search to first candidate presented** | Days from Position creation to first candidate presented to client (first Deal created). | Airtable: Position creation date vs first Deal creation date for that position. | Baseline (measuring) | 10% reduction from baseline | 20% reduction from baseline |
| K8 | **Content cadence** | Number of LinkedIn posts published per month. Baseline: FK's current rate. Target: increase via content engine. | Count published LinkedIn posts per month (FK self-report or LinkedIn API if accessible). | Baseline + 2/month | Baseline + 4/month | Baseline + 6/month |
| K9 | **Draft revision rate** | Percentage of agent-drafted communications that FK edits before sending (vs sending as-is or with minor tweaks). Lower = better draft quality. | Agent tracks: drafts_edited / drafts_generated. "Edited" = FK changes > 10% of text. | <= 50% | <= 35% | <= 25% |
| K10 | **Missing-company queue trend** | Week-over-week change in missing-company queue size. Target: stable or declining despite new cycler data. | Agent tracks queue size weekly. | Baseline (measuring) | Queue stable or declining | Queue < 30 records sustained |
| K11 | **Voice loop latency** | P95 latency from end-of-speech to first TTS audio. | Instrumented in voice stack. | < 3.0s (cache hit), < 5.0s (LLM) | < 2.5s, < 4.0s | < 2.0s, < 3.5s |
| K12 | **System uptime** | Percentage of time the agent is available and generating correct outputs. Excludes scheduled maintenance windows. | Uptime monitoring (health check endpoint). | >= 95% | >= 98% | >= 99.5% |

### 4.2 Dashboard Specification

**Dashboard location:** Web UI -- dedicated "Metrics" tab accessible to FK.

**Layout:** Two-column grid. Top row: headline metrics (K1, K2, K3). Body: full metric cards. Time range selector: 7 days / 30 days / 90 days.

| Widget | Type | Data Source | Refresh |
|--------|------|-------------|---------|
| **Time saved (K1)** | Single-value card with trend arrow | FK weekly self-report (manual entry in UI) | Weekly |
| **Briefing acceptance rate (K2)** | Gauge (0-100%) with 30-day trend line | Agent action tracking | Daily |
| **Match hit rate by mode (K3, K4)** | Bar chart (Mode 1, Mode 2, Mode 3, Mode 5, Mode 6) | Agent feedback tracking | Daily |
| **Forecast accuracy (K5)** | Line chart (predicted vs actual, 90-day rolling) | Airtable outcomes vs snapshots | Monthly |
| **BD follow-up adherence (K6)** | Gauge with weekly trend | Agent action tracking vs Clients table | Weekly |
| **Cycle time (K7)** | Box plot (distribution of days, by month) | Airtable Positions + Deals dates | Monthly |
| **Content cadence (K8)** | Bar chart (posts/month) | FK manual entry or LinkedIn tracking | Monthly |
| **Draft revision rate (K9)** | Line chart (30-day rolling) by template type | Agent draft tracking | Daily |
| **Missing-company queue (K10)** | Line chart (weekly queue size) | Airtable query | Weekly |
| **Voice latency (K11)** | Percentile chart (P50, P90, P95) | Instrumented voice stack | Real-time (5-min aggregation) |
| **System uptime (K12)** | Uptime bar (green/red) with monthly percentage | Health check monitoring | Real-time |
| **Trust phase status** | Table: action category x current phase | Phase configuration | Real-time |
| **Notification summary** | Table: alerts fired / snoozed / dismissed / escalated (7-day) | Notification engine | Daily |
| **Token usage** | Stacked bar: tokens per day by prompt category | LLM Gateway logs | Daily |

---

## 5. Risks, Assumptions & Dependencies

### 5.1 Risk Register

| ID | Risk | Likelihood | Impact | Mitigation | Owner | Status |
|----|------|-----------|--------|------------|-------|--------|
| R01 | **Airtable API rate limits block full sync** -- 25,000+ company records at 5 req/sec with 100 records/page = ~250 pages = ~50 seconds for Companies alone. Full initial sync may take 5-10 minutes. Incremental syncs should be lightweight but spikes possible. | Medium | Medium | Token-bucket rate limiter. Incremental sync (only modified records). Background sync -- never blocks user interaction. Degrade to cached data if sync is slow. | Builder | Open |
| R02 | **Airtable schema changes without notice** -- FK or Joel modifies table structure (adds/renames/deletes fields) without informing Builder. Agent queries fail or return incorrect data. | High | High | Weekly schema audit (automated). Circuit breaker on field access -- missing fields return null, not crash. Schema change detection alerts Builder immediately. FK/Joel briefed on change notification process during Phase 0. | FK + Builder | Open |
| R03 | **LLM output quality inconsistency** -- Claude produces varying quality outputs for matching rationale, email drafts, and advisory memos. Some outputs may be off-tone, hallucinate candidate details, or produce incorrect match scores. | Medium | High | Structured output parsing (JSON schema validation). Factual grounding: all candidate data referenced from Airtable, never generated. Tone calibration quarterly. FK reviews all outputs (Phase 1 Draft mode). Feedback loop adjusts over time. | Builder | Open |
| R04 | **Gmail OAuth token revocation** -- Google revokes OAuth tokens due to inactivity (6 months), security policy change, or FK account password change. Email monitoring goes dark. | Medium | Medium | Automated token refresh. Alert on refresh failure (P1). Manual re-auth procedure documented in runbook. Briefing generates without email data as fallback. | Builder | Open |
| R05 | **Irish affinity data sparseness** -- The `irish affinity`, `Irish?`, and `Expat Tags` fields are not systematically populated. Mode 5 matching will be weak until backfill is complete. | High | Medium | Backfill plan in Phase 0 (Sprint 0.2). Prioritise backfill of known DI members and event attendees. Mode 5 launched in Phase 3 to allow backfill time. Agent surfaces "low-confidence affinity" warnings when data is thin. | Joel + FK | Open |
| R06 | **Chrome plugin not extensible** -- Tenure rating algorithm and career start date capture require Chrome plugin modifications. If the plugin codebase is not accessible or the original developer is unavailable, enhancements are blocked. | Medium | Medium | Phase 0: confirm plugin source code access and developer availability. If blocked: deliver plugin enhancement spec only (Phase 3, Sprint 3.6). Tenure rating computed server-side from Airtable data as fallback. | FK + Builder | Open |
| R07 | **Feargall adoption friction** -- FK may find the agent's output quality insufficient in early weeks, leading to abandonment before the system calibrates. First impressions are critical. | Medium | Critical | Phase 0 format validation ensures briefing layout meets expectations. Phase 1 launches with high-confidence features (Finance lane, BD follow-ups -- concrete data, low LLM risk). Matching and drafting (higher LLM risk) come in Phase 2 after FK is accustomed to the system. Weekly FK feedback check-ins during Phase 1. | Builder + FK | Open |
| R08 | **Data volume exceeds LLM context window** -- 25,000+ companies with 242 fields each. Full candidate records with 317 fields. Matching a single candidate against all active positions may require large context. | Medium | Medium | Never send full table to LLM. Pre-filter in code: narrow candidate pool by hard gates (function, seniority) before LLM scoring. Send only relevant fields per prompt. Prompt caching for system-level context. Use embeddings for semantic search, not brute-force context stuffing. | Builder | Open |
| R09 | **Cross-entity data leakage** -- A bug in entity context resolution or data scoping could expose Glenborn commercial data in DIN/DI outputs, or vice versa. | Low | Critical | Entity scoping enforced at orchestration layer AND integration bus (defence in depth). Automated test suite: 20 cross-entity test cases verifying correct data boundaries. Audit log tracks all cross-entity data access. Quarterly security review includes cross-entity leak testing. | Builder | Open |
| R10 | **Third-party API cost escalation** -- Claude API (token usage), Deepgram (audio minutes), ElevenLabs (characters), SendGrid (emails), PeerSignal/Crunchbase (lookups) all have usage-based pricing. Daily briefing + matching + drafting could drive significant token usage. | Medium | Medium | Token budget per day (configurable). Model selection: Sonnet for routine tasks (cheaper), Opus for complex matching only. Prompt caching reduces redundant token usage (target 60%+ cache hit rate). Monthly cost review against budget. Fallback to cheaper alternatives if costs exceed 2x budget. | Builder | Open |
| R11 | **GDPR data subject request during active deal** -- An EU-resident candidate exercises right to erasure while actively in a Deal process. Deleting their data disrupts the active deal and FK's workflow. | Low | High | Process: acknowledge request within 72 hours. FK notified immediately. Data deletion executed within 30 days (GDPR maximum). If candidate is in active Deal: complete the active process within 30 days or delete and inform client. Agent purges all cached and long-term memory data for the subject. Airtable deletion is manual (FK/Joel). | FK + Builder | Open |
| R12 | **Voice interface unusable in noisy environments** -- FK may be in a noisy office, event, or travel setting where voice input is unreliable and TTS output is inaudible. | Medium | Low | Text fallback always available (Web UI chat input). Push-to-talk (not always-listening) reduces noise sensitivity. Deepgram noise cancellation enabled. FK briefed: voice is primary for quiet settings; text for noisy. | Builder | Open |
| R13 | **Single point of failure -- single-server deployment** | Medium | High | V1: single-instance deploy (acceptable for single-user system). Automated daily backups of all agent state (working memory, long-term memory, audit logs). Recovery procedure documented: restore from backup within 1 hour. V2: consider redundant deployment if uptime requirements increase. | Builder | Open |
| R14 | **Matching engine produces biased results** -- Systematic bias in match scoring (e.g. penalising candidates from certain industries, locations, or backgrounds) due to training data patterns or weight miscalibration. | Low | High | DEI variables are additive-only (never penalise). Quarterly bias audit: compare match score distributions across gender, ethnicity, and location groups. FK reviews and corrects any systematic patterns. Calibration feedback loop corrects drift over time. | Builder + FK | Open |

### 5.2 Assumptions

| ID | Assumption | Impact if Wrong | Validation Method |
|----|-----------|-----------------|-------------------|
| A01 | Airtable base `app0P2B4Nmqp1QMQN` is the single source of truth for all entity, candidate, company, client, position, wave, and deal data. No other database holds master records. | Architecture requires redesign. Shadow DB or sync layer needed. | Confirm with FK in Phase 0. |
| A02 | FK has a Google Workspace account with Gmail, Calendar, and Drive. OAuth consent can be granted for the agent to access these services. | Gmail/Calendar/Drive integrations blocked. Alternative communication monitoring needed. | Confirm in Sprint 0.1. |
| A03 | The existing Chrome plugin / cycler writes to Airtable and does not require agent integration for data ingestion. The agent detects plugin writes via Airtable sync/webhooks. | If plugin requires direct integration, additional connector development needed. | Confirm in Phase 0. |
| A04 | FK is the sole user in V1. Joe, Marisa, Joel, and David Beatty do not need direct agent access until V2. | Multi-user auth infrastructure must be built in Phase 1 instead of deferred. | Confirmed via TBC resolution (Sprint 0.2). |
| A05 | Claude API is available with commercial terms (no training on prompt data) and sufficient rate limits for daily operations (estimated: 500-1000 API calls/day). | Alternative LLM provider needed, or hybrid approach. | Confirm Anthropic commercial terms and rate limits in Sprint 0.1. |
| A06 | LinkedIn Recruiter does not provide API access. All LinkedIn data enters the system via the Chrome plugin or manual entry into Airtable. | If LinkedIn API access becomes available, direct integration would accelerate data ingestion significantly. | Known limitation. Monitor LinkedIn API program. |
| A07 | FK will provide timely feedback during Phases 1-3 (weekly demo attendance, draft reviews, match validation). Agent calibration depends on feedback signals. | Calibration slows. Match quality and draft quality improve more slowly. Adoption risk (R07) increases. | FK commits to feedback cadence in Phase 0 kickoff. |
| A08 | Airtable record counts are within API-manageable ranges: ~25,000 companies, ~50,000 candidates (estimated), ~351 clients, ~100 positions, ~500 waves, ~2000 deals. | If record counts are significantly higher (e.g. 200k candidates), sync strategy needs optimisation (partial sync, view-based queries). | Validate in Sprint 0.1 schema audit. |
| A09 | WordPress hosting supports REST API access (not blocked by hosting provider security rules or missing plugins). | Auto-JD workflow blocked. Manual posting fallback. | Validate in Sprint 0.3. |
| A10 | All team members (Joel, Joe, Marisa, David Beatty, DI team, DIVF team) are informed about the agent and understand their indirect interaction model in V1. | Confusion, resistance, or duplicate workflows. | FK handles team communication. Builder provides briefing materials. |

### 5.3 Dependencies

| ID | Dependency | Required By | Owner | Status | Fallback |
|----|-----------|-------------|-------|--------|----------|
| D01 | Airtable PAT with scopes: `data.records:read`, `data.records:write`, `schema.bases:read`, `webhook:manage` | Sprint 0.1 | FK | Pending | Cannot proceed without this. Blocker. |
| D02 | Google OAuth consent for Gmail, Calendar, Drive (FK's Google Workspace account) | Sprint 0.1 | FK | Pending | Gmail/Calendar/Drive features blocked. Agent operates on Airtable only. |
| D03 | Claude API key with commercial terms | Sprint 0.1 | Builder | Pending | Alternative LLM (OpenAI GPT-4o) as temporary fallback. |
| D04 | Deepgram API key | Sprint 1.8 | Builder | Pending | Whisper (batch, higher latency) as fallback. |
| D05 | ElevenLabs API key | Sprint 1.8 | Builder | Pending | Browser-native Web Speech API as fallback (lower quality). |
| D06 | WordPress admin credentials and REST API access confirmation | Sprint 0.3 | FK | Pending | JD posting remains manual. |
| D07 | SendGrid API key and account confirmation | Sprint 0.3 | FK | Pending | YAMM-only workflow for mass email. |
| D08 | FK's 30+ LinkedIn articles for content library | Sprint 0.3 | FK | Pending | Content engine launches without article library. Curation-only mode. |
| D09 | Joel's cycler URL watchlist export | Sprint 0.3 | Joel | Pending | Watchlist management feature deferred. |
| D10 | Joel's InMail template library | Sprint 0.3 | Joel | Pending | Template management feature deferred. |
| D11 | FK's CFO/COO Summit lists (sponsors, save-the-date, speakers) | Sprint 0.3 | FK | Pending | Summit tracker launches with empty pipeline. |
| D12 | Chrome plugin source code access (for enhancement spec) | Sprint 3.6 | FK | Pending | Plugin enhancements delivered as spec-only, not built. |
| D13 | FK weekly feedback during Phases 1-3 (30 min/week minimum) | All sprints | FK | Pending | Without feedback, calibration slows. Builder escalates if feedback gap exceeds 2 weeks. |
| D14 | Hosting infrastructure (cloud VM or equivalent for agent deployment) | Sprint 1.1 | Builder | Pending | Local dev machine for Phase 1 demos. Production hosting required by Phase 1 sign-off. |
| D15 | PeerSignal and/or Crunchbase API access | Sprint 2.2 | Builder | Pending | BD trigger signals unavailable. Manual research fallback. |

---

## 6. Open Items Resolution

All items from BRD Section 18 are addressed below. Each is marked **PROPOSED** with a recommended resolution.

### OI-01: Tenure Rating Algorithm Spec

**BRD reference:** "Prior Claude chat on this topic to be located and referenced. Algorithm needs to be defined before plugin enhancement can be built."

**Resolution: PROPOSED**

The algorithm is fully specified in Block 2, Section 3.5 of this expanded BRD. It covers: base score from average tenure (1-10), adjustments for current role tenure, long stint bonus, short stint penalties, recent trajectory analysis, early career forgiveness, and sales-candidate adjustment (+0.5). The algorithm is designed for both server-side computation (from Airtable data) and Chrome plugin display.

**Action:** FK to review Block 2, Section 3.5 and confirm or revise. If prior Claude chat is located and conflicts with this spec, reconcile before Sprint 0.2 sign-off. Algorithm is authoritative once FK signs off.

**Sprint:** 0.2

---

### OI-02: DIVF Portfolio Firm List

**BRD reference:** "No structured DB. Start with email threads and weekly call notes. Decide: own Airtable view or separate base."

**Resolution: PROPOSED**

Recommended approach: **lightweight Airtable view within the existing base**, not a separate base. Rationale: DIVF involvement is reducing. A separate base adds maintenance overhead for diminishing value.

Implementation:
- New Airtable view in All Companies table: filter by `entity_flag` includes 'DIVF'.
- Manually flag the ~10-20 known portfolio companies with `entity_flag` = DIVF during Phase 0.
- Fields displayed: Company_name, Description, Stage, last contact date (from Gmail metadata), status note.
- Agent monitors DIVF-flagged company records + DIVF Gmail threads for briefing items.
- If FK decides DIVF warrants deeper tracking later, migrate to a dedicated Airtable table (additive change).

**Action:** FK to provide portfolio firm names. Builder flags records in Phase 0. FK confirms view-based approach or requests separate base.

**Sprint:** 0.2

---

### OI-03: DIN Entity Flag in Airtable

**BRD reference:** "Flag field needed to distinguish Glenborn vs DIN records in shared DB. DIN-specific fields to be identified as DIN activates."

**Resolution: PROPOSED**

Implementation:
- Multi-select field `entity_flag` added to All Companies, Candidates, and Clients tables (Sprint 0.1).
- Values: Glenborn, DIN, DI, DIVF.
- Default for existing records: Glenborn (backfill script in Sprint 0.1).
- Records can carry multiple flags (e.g. a company that is both a Glenborn client and a DIN connection).
- DIN-specific fields (beyond existing `irish connection`, `irish affinity`, `Irish?`, `Expat Tags`): deferred until DIN activates. When DIN launches commercially, add DIN-specific fields (DIN project link, DIN commercial status, DIN monetisation tier) as needed.
- Agent uses `entity_flag` for all entity-scoped queries and data access control.

**Action:** Builder creates field in Sprint 0.1. FK approves field placement. Joel assists with backfill of known DIN/DI contacts.

**Sprint:** 0.1 (field creation), ongoing (backfill)

---

### OI-04: Irish Affinity Field Backfill

**BRD reference:** "'irish affinity' and 'Irish?' fields exist but not systematically populated. Backfill strategy needed."

**Resolution: PROPOSED**

Backfill strategy (three tiers):

1. **Tier 1 -- Known lists (Week 1-2):** DI membership list, DI event attendee lists, DIVF team contacts. Bulk-update `Irish?` = true and `irish affinity` = 'expat' or '1st gen' as appropriate. Estimated: 200-500 records. Owner: Joel + FK.

2. **Tier 2 -- Heuristic scan (Week 3-4):** Agent scans Candidates table for Irish signal heuristics: `Country affinity` contains 'Ireland', `Expat Tags` populated, `Colleges` contains Irish universities (Trinity, UCD, UCC, DCU, NUIG, Maynooth), `Personal Details` contains Irish keywords. Surface candidates for FK/Joel review. Estimated: 100-300 additional records.

3. **Tier 3 -- Ongoing enrichment:** As the agent encounters Irish signals in email (Gmail entity classification), meeting capture, or content ingestion, it flags candidates for Irish affinity update. These surface as advisory suggestions (not auto-written).

**Target:** 80%+ of known Irish/expat contacts populated within 4 weeks of Phase 0 start.

**Action:** FK provides DI membership list and event lists. Joel executes Tier 1 bulk update. Builder implements Tier 2 heuristic scan. Tier 3 runs automatically post-Phase 1.

**Sprint:** 0.2 (plan), 0.3-1.3 (execution)

---

### OI-05: LinkedIn Article Library

**BRD reference:** "30+ articles. Share for content pipeline. Location TBC (Google Drive or direct share)."

**Resolution: PROPOSED**

Recommended approach: **Google Drive shared folder**.
- FK creates a Google Drive folder named "Feargall Articles" and uploads all article files (PDF, DOCX, or links).
- Agent indexes the folder via Drive API (metadata: file name, type, date).
- Full-text extraction runs in Sprint 0.3 for 3 sample articles (proof of pipeline).
- Full library ingestion in Sprint 3.6 (Phase 3).
- If articles are LinkedIn URLs rather than files: agent scrapes full text via web fetch (with fallback to manual paste if LinkedIn blocks scraping).

**Action:** FK uploads articles to Google Drive and shares folder with agent service account.

**Sprint:** 0.3 (initial access), 3.6 (full ingestion)

---

### OI-06: CFO/COO Summit Lists

**BRD reference:** "Sponsor re-engagement list, CFO save-the-date list, speaker shortlist."

**Resolution: PROPOSED**

FK provides three lists in any format (spreadsheet, email, document). Builder ingests into the CFO Summit tracker data model (Block 3, Section 1.4).

- Sponsor list: company name, contact name, contact email, tier, last contact date, renewal status.
- Save-the-date list: attendee name, email, company, role, RSVP status.
- Speaker shortlist: speaker name, topic area, status, contact info.

If lists are incomplete, the tracker launches with available data. Missing entries are flagged as action items in the DIN/DI/DIVF briefing lane.

**Action:** FK provides lists in any format.

**Sprint:** 0.3

---

### OI-07: Cycler URL Watchlist

**BRD reference:** "Current candidate URL list. Needed to understand monitoring scope."

**Resolution: PROPOSED**

Joel exports the current watchlist from the Chrome plugin/cycler. Builder documents: total URL count, overlap with candidates linked to active Waves, last refresh date per URL (if available).

This data is used to build the cycler watchlist management feature (Block 2, Section 5.8) in Sprint 2.7. Until then, the agent detects cycler activity indirectly via Airtable record modification dates.

**Action:** Joel exports watchlist.

**Sprint:** 0.3 (data collection), 2.7 (feature)

---

### OI-08: InMail Template Library

**BRD reference:** "Current templates. Twin needs these to advise on template selection per wave."

**Resolution: PROPOSED**

Joel provides all current InMail templates (from Waves `inmail template` field or separate document). Builder indexes by: role type (function/seniority), tone (standard/passive/re-engagement), and any tracked response data.

Templates are used in Sprint 2.7 for the InMail template management feature. Until then, the agent references the `inmail template` field in Waves records for context when generating outreach suggestions.

**Action:** Joel provides templates.

**Sprint:** 0.3 (data collection), 2.7 (feature)

---

### OI-09: Morning Briefing Format Validation

**BRD reference:** "Confirm lane structure and item format before Phase 1 build."

**Resolution: PROPOSED**

Three mock briefing layouts presented to FK in Sprint 0.1:

1. **Card layout:** Six horizontal lanes, each a vertical stack of cards. Collapsed by default (lane title + item count). Expand on click. Items show: type badge, primary text, metric, recommended action, expandable rationale.

2. **List layout:** Single-column prioritised list across all lanes. Lane label as section header. Items are inline text with action buttons.

3. **Hybrid:** Left panel shows lane navigation (6 lanes with counts). Right panel shows selected lane's items as cards.

FK selects one. Item format confirmed per Block 2, Section 1.2 specifications. Voice delivery order: Finance, Search Strategy, BD/Client, Connections, DIN/DI/DIVF, Personal (configurable by FK).

**Action:** Builder prepares 3 mock layouts. FK selects in Sprint 0.1 demo.

**Sprint:** 0.1

---

### OI-10: Joe / Marisa Access Model

**BRD reference:** "Clarify whether Joe and Marisa interact with the twin directly or only through Feargall."

**Resolution: PROPOSED**

Recommended V1 decision: **indirect only**. Joe and Marisa interact with FK, who uses the agent to draft communications and manage workflows. Rationale: reduces V1 scope, avoids multi-user auth complexity, and matches current workflow patterns.

V2 upgrade path is fully specified (Block 3, Section 5). When FK decides Joe/Marisa should have direct access, the Senior Recruiter role is ready to implement with scoped permissions.

**Action:** FK confirms indirect-only for V1.

**Sprint:** 0.2

---

### OI-11: Tax Residency Tracking

**BRD reference:** "NYC/NYS 184-day threshold. Confirm whether this sits in Personal lane of morning briefing or as a separate output."

**Resolution: PROPOSED**

Recommended: **Personal lane of morning briefing**. Rationale: tax tracking is a personal concern, not a separate workflow. Adding it as a Personal lane item keeps the briefing as the single source of daily information.

Implementation:
- Calendar-based day counting (location field on events: NYC, East Hampton, Ireland, Other).
- Alert thresholds: 150 days (P3 briefing item), 170 days (P2 + push), 180 days (P1 voice interrupt).
- Projection line: "At current rate, you will hit 184 days by {date}."
- Travel impact: when upcoming travel is detected (Calendar events with non-NYC location), agent shows days saved.

**Action:** FK confirms Personal lane placement.

**Sprint:** 0.2 (decision), 3.7 (implementation)

---

### OI-12: Brdg / Intro Platform Integration

**BRD reference:** "Evaluate Brdg or equivalent for double opt-in introduction workflow. Assess Airtable integration feasibility."

**Resolution: PROPOSED**

Evaluation to be completed in Sprint 0.3. Criteria:
- API availability and documentation quality.
- Airtable or webhook integration for status tracking.
- Cost per introduction.
- Privacy model (how contact details are handled before opt-in).

If Brdg API is available and cost-effective: integrate in Sprint 3.7.
If Brdg API is unavailable or cost-prohibitive: implement a lightweight double opt-in workflow using the agent's email drafting engine (separate emails to each party, track responses in agent memory, connect only on dual approval). This is lower-friction than a full platform integration.

**Action:** Builder evaluates Brdg in Sprint 0.3 and presents recommendation.

**Sprint:** 0.3 (evaluation), 3.7 (implementation or alternative)

---

### OI-13: WordPress API Access

**BRD reference:** "Required for auto-post/remove JD workflow. Confirm WordPress setup and API credentials."

**Resolution: PROPOSED**

Builder tests WordPress REST API in Sprint 0.3: create draft post, update, delete. Documents: base URL, auth method (application password preferred for simplicity; JWT as alternative), post taxonomy (categories for function, seniority, industry; tags for location).

If WordPress hosting blocks REST API (some managed hosting providers disable it): investigate alternatives (WP-CLI via SSH, or manual posting with agent-generated content).

**Action:** FK provides WordPress admin access. Builder tests and documents.

**Sprint:** 0.3

---

### OI-14: SendGrid Integration

**BRD reference:** "Confirm Sendgrid account setup and Airtable filter to Sendgrid segment workflow design."

**Resolution: PROPOSED**

Builder confirms SendGrid account in Sprint 0.3. Tests: create contact list via API, add contacts, create campaign draft, send test email, read campaign analytics.

Workflow design:
1. FK describes segment in natural language -> agent generates Airtable filter formula.
2. Agent queries Airtable, extracts matching candidates with email addresses.
3. Agent creates SendGrid contact list from results.
4. Agent drafts email copy (Communication Drafting Engine).
5. Agent creates SendGrid campaign with copy and contact list.
6. FK reviews and approves send.
7. Agent reads campaign analytics (opens, clicks, bounces) and surfaces in next briefing.

If SendGrid account is not available: YAMM remains the sole mass email tool. SendGrid integration is deferred.

**Action:** FK provides SendGrid account access or confirms deferral.

**Sprint:** 0.3

---

## End of Block 4 -- Build, Test, Operate
