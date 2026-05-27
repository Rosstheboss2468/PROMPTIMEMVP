# Block 5 -- Final Pass

Personal Agent / Digital Twin for Feargall Kenny
Builder-Ready Technical Specification
Version 1.0 | May 2026 | CONFIDENTIAL

---

## 1. Glossary & Reference

Every term, acronym, entity, field name, and concept used across the BRD and Blocks 1-4. Alphabetical. Builder-facing -- no ambiguity, no assumed knowledge.

### 1.1 Entities, Organisations & People

| Term | Definition |
|------|-----------|
| **Ava** | Feargall's family member. Not a system user. Calendar/logistics context only. |
| **Cliona** | Feargall's family member. Not a system user. Calendar/logistics context only. |
| **Colin** | Feargall's family member. Not a system user. Calendar/logistics context only. |
| **Darragh** | DIVF team member. Agent monitors his emails for DIVF-related items requiring Feargall's input. No direct agent access in V1. |
| **Dave** | DI team member. V1: indirect interaction only. V2: read-only viewer of DI briefing lane. |
| **David Beatty** | DIN Lead. Primary DIN operational contact. Agent drafts communications for Feargall to send to David. V2: direct DIN-scoped access as Entity Admin. |
| **Deirdre** | Feargall's family member (spouse). Not a system user. Calendar/logistics context. |
| **DI (Digital Irish)** | Live not-for-profit diaspora organisation. Feargall is founder. Owns the master database and grants DIN its commercial licence. Events, community, network building. Parent entity to DIN. |
| **DIN (Digital Irish Network)** | Future commercial entity. Not yet live. Built on a monetisation licence from DI. Planned activities: events, database concierge, foreign incubator. Uses same Airtable base as Glenborn with an entity flag. |
| **DIVF** | Early-stage Irish startup fund. Feargall is backing out over time. Currently unstructured -- email + weekly call only. No dedicated Airtable tables. Light-touch monitoring by the agent. |
| **Feargall Kenny (FK)** | System owner. Product owner. Sole user in V1. Operates across all five entity contexts. Acceptance authority for all build phases. |
| **Gavin** | DI team member. V1: indirect. V2: read-only viewer. |
| **Gene** | DI team member. V1: indirect. V2: read-only viewer. |
| **Glenborn Corp** | Live commercial entity. Boutique executive search firm. SaaS GTM and asset management roles. ICs to CROs. VC/PE-backed clients. 20% foreign-HQ'd. NYC-based. Primary revenue entity. Default entity context when no flag is specified. |
| **Jack** | DI team member. V1: indirect. V2: read-only viewer. |
| **Joe Recchia** | Glenborn Sr. VP Recruiter. Shares mandates with Feargall. Owns certain client relationships. V1: indirect only. V2: Senior Recruiter role with scoped permissions. |
| **Joel** | Glenborn Sourcing Associate. Primary daily interface for Feargall. Runs LinkedIn boolean searches, cycler management, InMail outreach, candidate data entry, post-cycler cleanup. V1: receives drafted instructions from agent via Feargall. V2: Sourcer role with scoped permissions. |
| **Marisa Allan** | Glenborn Sr. VP Recruiter. Same role pattern as Joe Recchia. Owns specific client relationships and candidate pipelines. V1: indirect only. V2: Senior Recruiter role. |
| **Marius** | DIVF team member. Same interaction model as Darragh. |
| **Marty** | DIVF team member. Same interaction model as Darragh. |
| **Sarah** | DI team member. V1: indirect. V2: read-only viewer. |

### 1.2 System & Architecture Terms

| Term | Definition |
|------|-----------|
| **Agent** | The personal agent / digital twin system being built. The complete software system encompassing orchestration, LLM gateway, integrations, memory, voice, and UI. |
| **Approval gate** | Architectural enforcement point in the integration bus. All write operations to external systems must pass through this gate. The agent prepares a write payload, presents it to Feargall for review, and executes only on explicit approval. Hard-coded -- no code path bypasses it. |
| **Autonomy phase** | One of four trust levels (Phase 0-3) governing what the agent can do without human approval. Each action category has its own independently tracked phase. See Block 3, Section 3. |
| **Chief of Staff layer** | One of the twin's two integrated functions. Runs Feargall's world: pipeline, finance, team coordination, personal logistics, content, communications, reading/curation. Surfaces what needs attention today. Feeds the Connection Intelligence layer. |
| **Circuit breaker** | A fault-tolerance pattern in the integration bus. When an external API returns repeated errors, the circuit breaker "opens" and stops making calls to that API for a cooldown period, preventing cascading failures. The agent degrades gracefully (serves cached data, notes "data unavailable"). |
| **Connection Intelligence layer** | The twin's primary purpose. Operationalises Feargall's IP: who should meet whom, why, when, and how. Powered by the matching engine across six modes. The Chief of Staff layer exists to feed it. |
| **Entity context** | One of five operating contexts: Glenborn, DIN, DI, DIVF, Personal. Resolved at the start of each interaction or when context switches mid-conversation. Determines which matching logic, team members, data scope, and communication tone apply. |
| **Integration bus** | Normalised interface layer for all external system reads and writes. Each integration is a typed connector with auth, rate-limit handling, retry, circuit-breaker, and audit logging. All writes pass through the approval gate. |
| **LLM Gateway** | Single abstraction over the Claude API. Handles prompt construction, system prompt injection (entity context, schema definitions, matching rules), token management, prompt caching, retry/fallback, and structured output parsing. All LLM calls route through this gateway. |
| **MDM (Master Data Management)** | Airtable serves as the MDM system -- the single source of truth for all entity, candidate, company, client, position, wave, and deal data. No shadow database duplicates Airtable master records. |
| **Orchestration layer** | Central agent loop. Receives user intent (voice or text), resolves entity context, plans tool calls, executes multi-step workflows, enforces trust/autonomy policy. Maintains conversation state and workflow state across turns. |
| **Prompt caching** | Anthropic feature that caches the system prompt portion of Claude API calls. Reduces latency and token cost on repeated calls with the same system context. Target: 60%+ cache hit rate. |
| **Push-to-action** | Structured action payloads generated from post-call summaries or briefing items. Feargall can approve with a single voice command or tap (e.g. "Create that position" pre-fills an Airtable record for approval). |
| **Read cache** | Local SQLite (or Redis) store holding snapshots of all Airtable tables. Refreshed on a schedule (2-4 hours depending on table). Disposable -- rebuilt from Airtable on restart. Used to reduce API calls and provide data when Airtable is temporarily unreachable. |
| **Session** | An authenticated interaction period between Feargall and the agent. Bound to a session ID. Persists across interface switches (voice to web UI and back). TTL: 12 hours. Serialised on disconnect, restored on reconnect. |
| **Twin** | Shorthand for the personal agent / digital twin. Used interchangeably with "agent" throughout the BRD. |
| **Working memory** | Intermediate-term storage (Redis or SQLite). Holds today's briefing state, pipeline snapshots, action item queues, email classification cache, calendar forward window. Per-entity TTL. Not the source of truth -- Airtable is. |
| **Long-term memory** | Persistent storage in a vector store (Pinecone or Qdrant). Holds Feargall's preference embeddings, matching calibration history, relationship context notes, entity-specific decision patterns. Indefinite retention. Versioned. |

### 1.3 Airtable Tables & Key Fields

| Term | Definition |
|------|-----------|
| **All Companies** | Airtable table. 242 fields. 25,000+ records. The wide pool of every firm tracked. Contains identity, location, taxonomy tags, company data, asset management metrics, key contacts, BD/CRM fields, ecosystem data, Irish/diaspora fields, recruiting links, admin fields. |
| **Activelinkcurrentfirm** | Candidates table field (linked record). Links a candidate to their current employer's record in All Companies. When populated, tag inheritance triggers. When null but Current_firm has a value, the candidate is in the missing-company cleanup queue. |
| **AUM in BILLIONS** | All Companies field. Assets Under Management for asset management firms. Used in Mode 1 matching for finance-sector roles. |
| **BD priority (PriorityBD)** | Clients table field. Numeric score indicating how actively Glenborn pursues this client/prospect. Higher = more important. Used in BD lane ranking and Mode 3 scoring. |
| **Bio Ready?** | Candidates table toggle field. When true, indicates the candidate's bio input data is sufficient for the Claude API bio automation to generate a structured bio. |
| **Candidates** | Airtable table. 317 fields. Central node in the data model. Contains core identity, contact/location, plugin/cycler raw fields, taxonomy tags, affinity/personal data, comp/career data, Glenborn assessment, bio pipeline, events, and pipeline links. |
| **CFO event** | Candidates table field. Links a candidate to the CFO/COO Summit. Used for event attendee tracking and session matching. |
| **Chat GPT bio** | Candidates table field. Output of the existing Claude API bio automation. Promoted to Final Bio to Customer after Feargall's review. |
| **Check firm flag** | Candidates table field. Boolean. When true, indicates the candidate's current employer is unlinked (raw text only, no linked company record). Joel's primary cleanup queue signal. |
| **Client_ID** | Clients table primary key. Composite key constructed from client attributes. |
| **Clients / BD Tickler** | Airtable table. 31 fields. 351 records. Subset of All Companies -- current clients, past clients, very active prospects. Contains BD/CRM layer: named contacts, follow-up dates, priority, contract details, client blurb. |
| **Close Probability** | Positions table field. Percentage (0-100). Probability of filling this position. Multiplied by fee to compute Net forecast. |
| **Current_firm** | Candidates table field. Raw text. The candidate's current employer name as captured by the cycler. NOT a linked record -- does not trigger tag inheritance. Compare with Activelinkcurrentfirm (the linked version). |
| **Deals** | Airtable table. 19 fields. Junction table: one candidate being evaluated for one specific position. Contains stage, FK comments, candidate/client owner, deal-level comp. A candidate can have multiple simultaneous deals. |
| **entity_flag** | Proposed new field (multi-select) to be added to All Companies, Candidates, and Clients tables. Values: Glenborn, DIN, DI, DIVF. Records can carry multiple flags. Used for entity-scoped queries. Created in Sprint 0.1. |
| **FK comments** | Deals table field. Feargall's role-specific notes on a candidate for a specific deal. Separate from general Glenborn Comments in the Candidates table. Scoped to the deal's candidate owner. |
| **Function_Tags** | Candidates table field. The candidate's functional classification (e.g. Sales, Marketing, Finance, Operations). Core matching variable (V1) -- hard match, non-negotiable in Modes 1 and 2. |
| **Glenborn Rating** | Candidates table field. Feargall's overall assessment of a candidate. Referenced in tie-breaking (existing relationship signal). |
| **Industry Tags** | Airtable table. 816 unique tags. Primary classification of what a company does (e.g. 'payroll', 'salestech', 'assetmgt'). Core taxonomy driving all matching modes. Contains parent tags (143), vertical tags (50), persona/functional tags (30), Glenborn priority, and co-count. |
| **Invite** | Candidates table field. Links a candidate to event invitation lists. Used in event matching and the Personal lane. |
| **irish affinity** | Candidates table field. Indicates the nature of a candidate's Irish connection (expat, 1st gen, 2nd gen, etc.). Core field for Mode 5 matching. Currently not systematically populated -- backfill planned in Phase 0. |
| **Joel Search. Comments** | Waves table field. Timestamped boolean string notes and keyword iterations. Version history of Joel's sourcing approach per wave. The agent reads and learns from this for boolean drift prevention and sourcing idea generation. |
| **Last #jobs check** | Clients table field. Date of last careers-page review. When older than 14 days, triggers BD lane alert. |
| **Level_Tags** | Candidates table field. Seniority classification (e.g. IC, Senior IC, Director, VP, SVP, CRO). Core matching variable (V2) -- hard match in Modes 1 and 2. |
| **Net forecast** | Positions table field. Primary Finance lane KPI. Computed as fee amount * Close Probability. Used for pipeline ranking and weekly delta tracking. |
| **Next FU date** | Clients table field. Date of next scheduled follow-up. When <= today, triggers BD lane follow-up alert. |
| **notes for dinner** | Candidates table field. Free text. Personal notes about a candidate for social/dinner context. Used in Mode 6 personal matching (energy/personality signal). |
| **open_to_opps** | Candidates table field. Boolean. Whether the candidate is currently open to new opportunities. High-value recency signal for outreach timing. Refreshed by the cycler. |
| **Positions** | Airtable table. 17 fields. Active and past roles Glenborn is engaged to fill. Contains position name (composite: Client + Role + Location), status, comp range (BaseLow/Base High), retainer, forecast, and net forecast. |
| **Position Name** | Positions table composite key. Format: Client | Role | Location. Example: "Keychain | VP Sales | NYC". |
| **Review status** | Waves table toggle field (Toggle 2). Feargall's review queue. Values: 'Owner TO Start', 'In progress', 'Complete'. Primary trigger for Search Strategy morning briefing lane. |
| **Search / proj status** | Waves table toggle field (Toggle 1). Joel's status indicator. Values: 'JOEL In progress', 'JOEL Complete', 'On hold'. |
| **Tenure Rating** | Candidates table field. Numeric score (1-10) representing the quality and consistency of a candidate's employment tenure. Algorithm specified in Block 2, Section 3.5. Currently not populated -- wanted enhancement for Chrome plugin to compute and write. |
| **Waves / Searches** | Airtable table. 19 fields. The operational engine of Joel's daily sourcing and Feargall's review process. Each wave = one discrete sourcing effort, typically a LinkedIn Recruiter project folder with saved boolean searches. Three toggle fields drive the Feargall/Joel workflow loop. |

### 1.4 Matching & Scoring Terms

| Term | Definition |
|------|-----------|
| **Boolean sourcing rules** | Feargall's methodology for constructing LinkedIn boolean search strings. Key rules: single title anchor, keywords for discriminating terms, drift prevention for specialist roles, always produce broad catch-all alongside precise string. Documented in BRD Section 8.3. |
| **Drift prevention** | In boolean sourcing: anchoring on regulatory/framework terms for specialist roles to prevent surfacing adjacent but incorrect profiles. In matching: monitoring for systematic weight miscalibration or bias over time. |
| **Feedback loop** | The mechanism by which Feargall's accept/reject/override signals on match suggestions calibrate the matching engine over time. Minimum 20 signals per mode before weight adjustment. Maximum +/- 1 weight point per variable per month. Monthly calibration cycle. |
| **Hard gate** | A matching variable where a score below threshold (< 4) disqualifies the candidate regardless of total score. In Mode 1: Function (V1) and Seniority (V2) are hard-gated. |
| **Match score** | 0-100 numeric score representing the quality of a match. Computed as the weighted sum of variable scores (each 0-10), normalised to 100. Mode-specific weights and thresholds apply. |
| **Mode 1 -- Candidate to Position** | Recruiting match. Core Glenborn workflow. Matching a candidate to a specific open role using 11 variables. Hard gates on function and seniority. Threshold: >= 60 strong, 45-59 potential, < 45 weak. |
| **Mode 2 -- Candidate to Market** | Career advisory. Feargall advising a candidate on job search strategy and positioning. Output is a positioning narrative and target company list, not a numeric score. |
| **Mode 3 -- Glenborn BD** | Business development matching. Connecting target firms to Glenborn's services. Uses industry/vertical fit, BD priority, trigger signals (funding, headcount), relationship strength, and candidate depth. Threshold: >= 55 active outreach, 35-54 monitor, < 35 not priority. |
| **Mode 4 -- GTM Advisory** | Advising Irish/European firms on US market entry. Advisory output, not scoring. Structured memo covering US readiness, location, first hire, scaling, comp. Three entry points: paying Glenborn client, DI/DIN firm (monetisation flag), Enterprise Ireland referral. |
| **Mode 5 -- Irish/Expat Affinity** | DIN matching. Applies base mode (1, 2, or 3) logic plus V12 Irish Affinity activated with weight 8. Not a separate system -- same system with an additional filter. |
| **Mode 6 -- Personal & Event-Based** | Social and event matching. V13 Personal Signals is the primary dimension (sports, schools, country, religion, energy). Pre-event briefing and post-event follow-up workflows. Threshold: >= 40 suggest intro, 25-39 note for context, < 25 do not surface. |
| **Rationale string** | Human-readable explanation of why the agent scored a match as it did. Includes per-variable breakdown. Critical for Feargall's review -- he needs to understand WHY, not just the score. |
| **Tag inheritance** | The mechanism by which candidates inherit taxonomy tags from every company they have worked for. A candidate's total tag set = union of all employer tags + personal tags. ONLY triggers when the employer is a linked company record in All Companies -- not from raw cycler text. |
| **V1-V13** | The 13 matching variables: V1 Function, V2 Seniority, V3 Industry, V4 Vertical, V5 Comp, V6 Location, V7 Tenure, V8 DEI/Diversity, V9 Education, V10 Platform Exposure, V11 Visa, V12 Irish Affinity, V13 Personal Signals. Each scored 0-10. Mode-specific weights determine their contribution to the match score. |

### 1.5 Workflow & Process Terms

| Term | Definition |
|------|-----------|
| **Cycler** | A function of the Chrome plugin that runs automated sweeps of a saved URL watchlist in the background. Refreshes: open-to-work status, latest title, city, stage, company (raw text -- not linked). Does NOT trigger tag inheritance. Writes raw text only. |
| **Chrome plugin** | Browser extension used by Feargall and Joel to capture LinkedIn profile data into Airtable. Two modes: manual (full data capture with linked companies) and cycler (automated background sweep with raw text only). |
| **Missing-company cleanup queue** | Standing data quality priority. Candidates whose current employer exists as raw text (Current_firm) but not as a linked company record (Activelinkcurrentfirm is null). Blocks tag inheritance for those candidates. Surfaced daily in Search Strategy lane. Agent assists with fuzzy-match suggestions. |
| **Morning briefing** | The agent's primary daily output. Six lanes (Finance, Search Strategy, BD/Client, Connections, DIN/DI/DIVF, Personal). Exception-driven, action-oriented. Generated at 06:00 ET, held as draft, delivered when Feargall opens a session. Maximum 7 items per lane. Feargall reviews and approves before acting on any item. |
| **Post-cycle cleanup** | The manual process after a cycler sweep: company reconciliation (match raw text to linked records), function/seniority review (group by title change pattern), city/state update. Currently a major time sink. Agent surfaces cleanup queue as a structured task list for Joel. |
| **Pre-event briefing** | Generated 48 hours before events with known guest lists. Cross-references attendees against Candidates and All Companies tables. Identifies: who should meet whom and why, existing relationship context, open opportunities. Generates prioritised introduction suggestions. |
| **Three-toggle workflow** | The Feargall/Joel sourcing loop driven by three Waves table fields: Toggle 1 (Joel's search status), Toggle 2 (Feargall's review status), Toggle 3 (email/outreach status). The agent reads these toggles to determine workflow state and surface action items. |

### 1.6 Trust & Security Terms

| Term | Definition |
|------|-----------|
| **Critical PII** | Data classification. Candidate comp, diversity attributes, visa status, health info. Encrypted at rest and in transit. Access logged. Never in log files unencrypted. 90-day retention in working memory. |
| **Commercial Confidential** | Data classification. Client contract terms, fee percentages, retainers, net forecast, BD priority scores, FK comments. Entity-scoped to Glenborn. Never exposed in DIN/DI/DIVF/Personal outputs. |
| **DPIA (Data Protection Impact Assessment)** | Required before launch under GDPR. Covers AI-assisted recruiting matching, profiling risks, bias risks, data breach risks, and mitigations. |
| **Phase 0 (Read-Only)** | Trust phase. Agent reads all data sources, generates no outputs. Used during initial setup only (hours, not days). Also triggered by emergency stop. |
| **Phase 1 (Draft)** | Trust phase. Default for all action categories on Day 1. Agent generates outputs but ALL require Feargall's explicit approval before any downstream action. |
| **Phase 2 (Selective Autonomy)** | Trust phase. Agent executes approved action categories without per-instance approval. Feargall pre-approves categories. Graduated per-category based on approval count, rejection rate, and elapsed time. |
| **Phase 3 (Full Delegation)** | Trust phase. Agent executes autonomously with post-hoc reporting. Not available at launch. Earned per-category over months. Never available for: tag writes, record creation, record deletion, mass email sends, introductions. |

### 1.7 Integration & Tool Terms

| Term | Definition |
|------|-----------|
| **Airtable base ID** | `app0P2B4Nmqp1QMQN`. The single Airtable base containing all operational data. |
| **Brdg** | A double opt-in email introduction platform. Wanted integration for managing warm introductions. Both parties must opt in before contact details are shared. Evaluation in Sprint 0.3; integration in Sprint 3.7 if feasible. |
| **Claude API** | Anthropic's Messages API. The AI backbone. Used for bio generation, boolean string refinement, email drafting, briefing generation, matching rationale, content ideas, advisory memos. Commercial terms: prompt data is not used for model training. |
| **Deepgram** | Primary Speech-to-Text provider. Nova-2 model with streaming via WebSocket. Also provides Voice Activity Detection (VAD) and diarisation for meeting capture. |
| **ElevenLabs** | Primary Text-to-Speech provider. Streaming mode for low-latency audio delivery. Voice cloning available. |
| **PAT (Personal Access Token)** | Airtable authentication method. Scopes required: data.records:read, data.records:write, schema.bases:read, webhook:manage. |
| **PeerSignal** | Company intelligence API. Provides funding and headcount signals for BD trigger identification. Read-only. Cached 7 days. |
| **Repvue** | Comp intelligence source. Candidate-reported compensation data. No public API -- web scraping or data export. Used to calibrate comp ranges. Cached 14 days. |
| **SendGrid** | Mass email platform (Twilio). Available but underused. Better deliverability and tracking than YAMM at scale. Agent creates segments and campaigns via API; sends only on Feargall's approval. |
| **YAMM (Yet Another Mail Merge)** | Google Sheets to Gmail merge tool. Current tool for targeted mass outreach to candidate segments. Agent prepares merge data in Sheets; Joel runs the merge. |
| **ZoomInfo** | Contact enrichment API. Supplementary contact data for sourcing. Read-only. |

### 1.8 Content & Advisory Terms

| Term | Definition |
|------|-----------|
| **CFO/COO Summit** | Annual Glenborn event for COOs, CFOs, and CTOs at private market firms. Agent tracks all workstreams: sponsors, speakers, attendees, event structure, session matching. Surfaces in DIN/DI/DIVF briefing lane. |
| **Enterprise Ireland** | Irish government agency supporting companies entering international markets. Feargall presents "Scaling US GTM Teams" to their cohorts. Agent generates customised pre-session advisory memos. 30-minute free consults post-training -- agent tracks and prompts conversion to paid engagement. |
| **Job Search Masterclass** | Feargall's IP framework for career advisory (Mode 2). Publicly taught methodology for job search strategy, positioning, LinkedIn/resume optimisation. Source framework for the matching engine's Mode 2 logic. |
| **Monetisation flag** | Agent-generated alert when advisory or introductions provided through DI/DIN context have commercial value that should be charged for. Surfaces in DIN/DI/DIVF briefing lane. Estimated value included. Recommendation to convert to paid engagement. |
| **Player-coach** | Feargall's recommended default first US hire for European firms. A seller who carries a quota (plays) while building and leading a small team (coaches). Comp benchmark (2026): $250-315k OTE. Distinguished from a VP hire who manages but doesn't sell directly. |
| **US GTM Hiring Guide** | Glenborn's proprietary framework for advising European firms on US market entry. Covers: funnel-first approach, location-to-vertical mapping, hiring level, comp/equity benchmarks, scaling timeline, cultural advice. Source IP for Mode 4 advisory. |

### 1.9 Abbreviations Quick Reference

| Abbreviation | Expansion |
|-------------|-----------|
| AE | Account Executive |
| ATS | Applicant Tracking System |
| AUM | Assets Under Management |
| BD | Business Development |
| CRO | Chief Revenue Officer |
| DEI | Diversity, Equity & Inclusion |
| DI | Digital Irish (not-for-profit) |
| DIN | Digital Irish Network (future commercial entity) |
| DIVF | Digital Irish Venture Fund |
| DPIA | Data Protection Impact Assessment |
| DPA | Data Processing Agreement |
| EEOC | Equal Employment Opportunity Commission |
| EIN | Employer Identification Number |
| EI | Enterprise Ireland |
| FCRA | Fair Credit Reporting Act |
| FK | Feargall Kenny |
| FU | Follow-up |
| GAA | Gaelic Athletic Association |
| GDPR | General Data Protection Regulation |
| GTM | Go-to-Market |
| IC | Individual Contributor |
| JD | Job Description |
| LLM | Large Language Model |
| MDM | Master Data Management |
| MBO | Management by Objectives (performance-based compensation) |
| NI | Northern Ireland |
| OCR | Optical Character Recognition |
| OTE | On-Target Earnings |
| PAT | Personal Access Token |
| PE | Private Equity |
| PEO | Professional Employer Organisation |
| PII | Personally Identifiable Information |
| PLG | Product-Led Growth |
| RBAC | Role-Based Access Control |
| SDR | Sales Development Representative |
| SSO | Single Sign-On |
| STT | Speech-to-Text |
| SVP | Senior Vice President |
| TAM | Total Addressable Market |
| TTS | Text-to-Speech |
| VAD | Voice Activity Detection |
| VC | Venture Capital |
| VP | Vice President |
| WP | WordPress |
| WSS | WebSocket Secure |

---

## 2. Executive Summary

### For the Builder. One Page.

**What this is:** A personal agent (digital twin) for Feargall Kenny -- founder of Glenborn Corp (executive search), Digital Irish (diaspora not-for-profit), Digital Irish Network (future commercial entity), and participant in DIVF (early-stage fund). The agent operates across all five contexts (Glenborn, DIN, DI, DIVF, Personal) from a single system.

**Why it exists:** Feargall's core IP is the logic of human connection -- who should meet whom, why, when, and how. Today that logic lives in his head, handwritten dashboards, and fragmented manual workflows. The agent operationalises it: making connections faster, more consistently, and across higher volume than one person can manage manually.

**Two-layer architecture:**

1. **Chief of Staff layer** -- runs Feargall's daily operations: pipeline tracking, BD follow-ups, team coordination, email triage, content curation, personal logistics. Produces a 6-lane morning briefing as primary output.
2. **Connection Intelligence layer** -- the primary purpose. Six matching modes scoring candidates, companies, and contacts across 13 variables. Surfaces 1-3 actionable connection suggestions per day with scored rationale.

The Chief of Staff layer feeds the Connection Intelligence layer. They are deeply integrated, not separable.

**Three-phase build (26 weeks):**

- **Phase 0 (Weeks 0-2):** Data preparation. Resolve all TBCs from BRD Section 18. Validate Airtable schema. Provision all API credentials. Confirm format preferences with FK. Unblock Phase 1.
- **Phase 1 (Weeks 3-10):** Core agent. Morning briefing (all 6 lanes from live Airtable data). Voice interface (push-to-talk). Communication drafting (client emails, candidate emails, WhatsApp to Joel). Airtable gated writes. Notification system. Trust model enforcement.
- **Phase 2 (Weeks 11-18):** Matching and automation. Full Mode 1 recruiting match. Mode 3 BD matching. Boolean string generation. Bio pipeline integration. Missing-company queue. View creation helper. YAMM/SendGrid support. Meeting capture.
- **Phase 3 (Weeks 19-26):** Advanced features. Modes 2, 4, 5, 6. Content curation pipeline. Tag suggestion workflow. JD auto-anonymisation. DIN matching. CFO/COO Summit tracker. Article library ingestion.

**Trust model:** Conservative, graduated, reversible.

- Day 1: all write actions require Feargall's explicit approval (Phase 1 -- Draft mode).
- Over time: individual action categories can be promoted to Phase 2 (Selective Autonomy) based on approval count, rejection rate, and elapsed time. Feargall controls every promotion.
- Some categories never reach autonomy: tag writes, record creation/deletion, mass email sends, introductions.
- Rollback is instant. Emergency stop exists.
- The agent never sends emails, never makes calls, never deletes records autonomously.

**Data foundation:** Single Airtable base (`app0P2B4Nmqp1QMQN`) is the MDM. Seven tables: All Companies (25,000+, 242 fields), Candidates (317 fields, central node), Clients (351, 31 fields), Positions (17 fields), Waves (19 fields), Deals (19 fields, junction table), Industry Tags (816 tags). Tag inheritance flows from companies to candidates via linked records only.

**Key dependencies (blockers):**

- Airtable PAT with full scope -- required Sprint 0.1, blocks everything.
- Google OAuth (Gmail, Calendar, Drive) -- required Sprint 0.1, blocks 4 of 6 briefing lanes.
- Claude API key with commercial terms -- required Sprint 0.1, blocks all LLM operations.
- FK weekly feedback (30 min/week) during all build phases -- without it, calibration stalls and adoption risk rises.

**V1 definition of done:** Feargall opens a voice session each morning. The agent delivers a 6-lane briefing from live data. Feargall can drill into any lane, request drafts (emails, WhatsApp, introductions), approve Airtable writes, and receive scored match suggestions with rationale. All actions are logged. System uptime >= 95%. FK rates utility >= 4/5. The agent saves FK >= 2 hours/day by Month 3.

---

## 3. Consistency Audit

Systematic review of the source BRD (v3.0) and expanded Blocks 1-4 for contradictions, undefined references, detail gaps, and builder blockers. Numbered for remediation tracking.

### 3.1 Contradictions

| # | Location | Issue | Severity | Remediation |
|---|----------|-------|----------|-------------|
| CA-01 | BRD S9.1 vs Block 2 S3.3 | BRD Section 9.1 lists 11 matching variables (Function through Visa). Block 2, Section 3.3 adds V12 (Irish Affinity) and V13 (Personal Signals), bringing the total to 13. The BRD never explicitly defines V12 and V13 as matching variables -- they are described narratively in Sections 9.5 and 9.6 but not integrated into the ranked variable table in Section 9.1. Builder must use the Block 2 table (13 variables) as authoritative; BRD Section 9.1 table is incomplete. | Medium | Treat Block 2 Section 3.3 (13 variables) as canonical. |
| CA-02 | BRD S10 vs Block 2 S1.2 | BRD Section 10 describes the morning briefing as having 6 lanes. Block 2 Section 1.2 implements 6 lanes but names Lane 5 "DIN / DI / DIVF" while the BRD names the column header differently (showing separate DIN/DI/DIVF and Personal columns in the table). The implementation in Block 2 consolidates DIN, DI, and DIVF into one lane with sub-entity labels. Confirm this consolidation is correct with FK. | Low | Confirm with FK that DIN/DI/DIVF as a single lane with sub-labels is acceptable. If FK wants separate lanes, Block 2 must be revised. |
| CA-03 | BRD S16 vs Block 3 S3 | BRD Section 16 lists 9 action types with binary autonomy levels (Autonomous, Draft only, On instruction, Advisory only, Flags + drafts). Block 3 Section 3 expands this into a 4-phase graduated model (Phase 0-3) with 20+ action categories and promotion/demotion mechanics. The BRD's binary model is a simplification; Block 3 is the detailed implementation. They are compatible but not identical -- the BRD does not mention the concept of earned autonomy or phase progression. Builder should use Block 3 as authoritative. | Low | Block 3 Section 3 supersedes BRD Section 16 for implementation purposes. BRD Section 16 is the intent; Block 3 is the spec. |
| CA-04 | BRD S17 vs Block 4 S1 | BRD Section 17 defines a 3-phase build plan (Months 1-2, 3-4, 5-6). Block 4 Section 1 expands this to Phase 0 (Weeks 0-2) plus Phases 1-3 (Weeks 3-26), effectively adding a preparatory phase. The timeline compression from "months" to "weeks" is a different unit of measurement. BRD Phase 1 "Months 1-2" maps to Block 4 Phase 1 "Weeks 3-10" (8 weeks = 2 months). Consistent in scope; Block 4 adds Phase 0 and weekly granularity. | Low | No contradiction. Block 4 adds Phase 0 (data prep). Total build time is consistent: 6 months. |
| CA-05 | BRD S6.1 field count vs Airtable reality | BRD states All Companies has 242 fields and Candidates has 317 fields. These counts were current at BRD authoring time. If FK or Joel has added/removed fields since, the schema audit in Sprint 0.1 will reveal discrepancies. The expanded BRD references these counts as canonical. | Medium | Sprint 0.1 schema audit is mandatory. If counts differ, update all references and re-validate connector field mappings. |
| CA-06 | BRD S7.1 vs Block 2 S5.2 | BRD Section 7.1 says the Chrome plugin auto-populates "3 most recent companies (linked if in DB)." Block 2 Section 5.2 describes post-cycle cleanup as detecting changes including title, city, and company. Neither source confirms whether the plugin ALWAYS creates linked records for known companies or only sometimes. If the plugin's company-linking is inconsistent, the missing-company queue will be larger than expected. | Medium | Sprint 0.1: test the Chrome plugin with 5 known companies and 5 unknown companies. Document linking behaviour. Adjust missing-company queue expectations. |
| CA-07 | BRD S11.1 vs Block 2 S5 | BRD Section 11.1 states bio generation uses "template placeholders" and "Bio Template record." Block 2 Section 5 does not specify how the existing bio automation triggers or what the "Bio Template record" is. The agent integrates with this automation (Sprint 2.3) but the trigger mechanism is undefined. Does the automation fire on Bio Ready? toggle change? On manual Airtable button? On API call? | High | Sprint 0.2: document the existing bio automation trigger mechanism. Identify: what Airtable event fires it, what fields it reads, what field it writes to, and whether the agent can trigger it programmatically or only by setting the Bio Ready? toggle. |

### 3.2 Undefined References

| # | Location | Issue | Severity | Remediation |
|---|----------|-------|----------|-------------|
| UR-01 | BRD S6.3 "Finance Level" | Referenced in Candidates table schema and Mode 1 matching (V2 Seniority) for asset management roles. No definition of what values this field contains, how it differs from Level_Tags, or when to use one vs the other. | High | FK must define: what are the valid values for Finance Level? How does it map to Level_Tags for matching purposes? Does Finance Level override Level_Tags for AM roles, or supplement it? Add to Sprint 0.1 schema audit. |
| UR-02 | BRD S6.3 "Diversity_Tags" | Referenced in matching (V8 DEI/Diversity) and data classification (Critical PII). No definition of what values this field contains. Is it gender, ethnicity, veteran status, disability status, or something else? The matching engine needs to know what diversity signals to score. | High | FK must define valid values. Builder needs this to implement V8 scoring and to ensure correct EEOC compliance handling. Add to Sprint 0.1 schema audit. |
| UR-03 | BRD S6.3 "Glenborn_Affinity" | Listed in Candidates table taxonomy tags. Never referenced anywhere else in the BRD or expanded blocks. What is this field? How does it relate to Glenborn Rating or Glenborn Comments? | Low | Sprint 0.1: examine field values in Airtable. If it is a legacy/unused field, document and ignore. If actively used, define its role in matching. |
| UR-04 | BRD S6.3 "Platform_exposure" | Referenced in Mode 1 matching (V10). Described as "specific system/platform experience." No definition of valid values, how they are entered, or what platforms are tracked. Is this free text or a structured field? | Medium | Sprint 0.1: examine field type and sample values. If free text, agent must parse for known platform names. If multi-select, document options. |
| UR-05 | BRD S6.3 "tech scale (1-10)" | Listed in Candidates comp/career fields. Never referenced in matching or any workflow. What does it measure? Is it relevant to any matching mode? | Low | Sprint 0.1: examine field. Document or mark as not-agent-relevant. |
| UR-06 | BRD S6.3 "Farmer" | Listed in Candidates comp/career fields. Presumably a sales-methodology classification (Farmer vs Hunter). Not referenced in matching. Should it be a V1 (Function) sub-signal? | Low | FK to clarify. If relevant to matching, add as a function sub-signal. If informational only, no action. |
| UR-07 | BRD S6.3 "Growth Stage" | Listed in Candidates comp/career fields. Is this the candidate's preferred company growth stage (startup/growth/enterprise) or their current employer's stage? Not referenced in matching. | Low | Sprint 0.1: clarify field semantics. If it represents candidate preference, it could supplement V6 (Location) or be a new matching signal for company-stage fit. |
| UR-08 | BRD S6.1 "Martec Category, Martec Subcategory" | All Companies ecosystem fields. Not referenced in matching or any workflow. Are these used for tag suggestion or content curation? | Low | Sprint 0.1: examine fields. If used for ecosystem mapping, integrate into tag suggestion workflow. If unused, ignore. |
| UR-09 | BRD S6.1 "Project Europe Peeps" | All Companies Irish/diaspora field. Not referenced elsewhere. Is this a linked-record field? What "Project Europe" is this? DIN-related? | Low | FK to clarify. If DIN-related, integrate into Mode 5 matching. |
| UR-10 | BRD S15 "Repvue" | Listed as comp intelligence tool. Block 2 S3.4 references Repvue data for Mode 2 comp benchmarking. No API access documented. Block 4 integration matrix does not include Repvue as a testable API. How does data get from Repvue into the system? | Medium | Sprint 0.3: determine Repvue data access method. If manual export only, define import workflow. If scrapeable, build scraper with appropriate caching. If neither, use as a manual reference (FK looks up Repvue during calibration). |
| UR-11 | Block 2 S3.3 "V9 Education: Target school/credential match" | What constitutes a "target school"? Is there a list of schools weighted higher for specific role types? Is this a configurable list or FK's judgment? | Medium | FK to provide guidance. If there is an implicit list (Ivy League, top MBA programmes, specific finance credentials like CFA/CPA), document it for the matching engine. If purely judgment-based, V9 defaults to a generic scoring rubric. |
| UR-12 | BRD S9.4 "Enterprise Ireland deck" | Referenced as source IP for Mode 4 advisory. Not provided. Builder needs this to ground Mode 4 prompts. | Medium | FK to provide Enterprise Ireland presentation deck and US GTM Hiring Guide document. Required by Sprint 3.1. |

### 3.3 Detail Gaps

| # | Location | Issue | Severity | Remediation |
|---|----------|-------|----------|-------------|
| DG-01 | BRD S4.2 "Candidate -> Events" | States "Invite and CFO event fields link candidates to specific events." But there is no Events table defined in the schema (Section 6). How are events represented in Airtable? Is "Invite" a text field, linked record, or multi-select? Is "CFO event" a specific event reference or a boolean? | High | Sprint 0.1: examine the Invite and CFO event fields in Airtable. Document field types and current values. If events are not a separate table, define how event matching accesses attendee data. The pre-event briefing workflow (Block 3 S6.4) depends on this. |
| DG-02 | Block 1 S1.1 "Voice Interface Stack" | Specifies Deepgram and ElevenLabs as primary providers. Does not specify: (a) deployment model (cloud API vs self-hosted), (b) audio storage policy (is raw audio retained?), (c) privacy model for meeting capture (does Deepgram process audio under their DPA?), (d) browser vs native app for voice capture. | Medium | Sprint 1.8 pre-work: decide deployment model. Confirm Deepgram DPA covers meeting audio. Decide: browser-based WebRTC capture (simplest) vs native app (better audio quality). Document audio retention policy (recommend: no raw audio storage; transcript only). |
| DG-03 | Block 3 S6.3 "DIN project tracker" | Data model defined as a JSON structure but no specification of where this data lives. Is it a new Airtable table? A separate JSON store in agent working memory? An Airtable view? If Airtable: what fields, what base? If agent-internal: how does David Beatty access it in V2? | Medium | Recommend: new Airtable table "DIN Projects" in the same base (app0P2B4Nmqp1QMQN). Fields: project_name, status, lead, milestones (long text or linked milestone records), monetisation_model, estimated_revenue, notes. This keeps all data in Airtable (MDM principle) and enables V2 access for David Beatty. |
| DG-04 | All blocks -- error recovery for multi-step workflows | Individual component error handling is specified (circuit breaker, retry, cache fallback). But multi-step workflows (e.g. "generate briefing -> draft email -> create Gmail draft -> update Airtable") have no specification for partial failure. If step 3 fails (Gmail draft creation), what happens to steps 1-2 outputs and step 4? | Medium | Implement saga pattern for multi-step workflows. Each step is independently reversible. On partial failure: completed steps remain valid, failed step is retried or reported to FK, subsequent steps are paused. FK sees: "Email drafted but Gmail draft creation failed. Copy is saved in agent -- retry or copy manually." |
| DG-05 | Block 1 S3.2 "Airtable read strategy -- filterByFormula" | Specifies using `LAST_MODIFIED_TIME()` for incremental sync. Airtable's `LAST_MODIFIED_TIME()` formula has limitations: it does not track linked-record changes (if a linked Company record is updated, the Candidate record's modified time does not change). Tag inheritance changes could be invisible to incremental sync. | Medium | Mitigation: run a full sync daily (overnight) in addition to incremental syncs. For tag inheritance scenarios: when a Company record is updated, trigger a secondary sync for all Candidates linked to that company. This requires maintaining a company-to-candidates index in the read cache. |
| DG-06 | Block 2 S3.2 "match_score formula" | The formula normalises to 0-100 by dividing by sum of weights and multiplying by 10. This assumes all variables are scored. If some variables are N/A (e.g. V5 Comp when position has no salary range), is the denominator adjusted? Block 2 acceptance criteria EC-03 says "denominator adjusted" but the formula itself does not show the adjustment. | Low | Clarify formula: `match_score = SUM(scored_variable_i * weight_i) / SUM(weight_i for scored variables only) * 10`. Variables scored N/A are excluded from both numerator and denominator. Document this explicitly in the matching engine code. |
| DG-07 | Block 3 S4.6 "GDPR Right of Access -- target 72 hours" | 72 hours is a target response time for data subject access requests, but GDPR Article 15 requires response within one month (extendable to three months for complex requests). The 72-hour target is aspirational but the system design should support one-month compliance as the legal requirement. | Low | Clarify in documentation: 72 hours is the system capability target. Legal compliance requirement is one month per GDPR Art. 15. The system is designed to exceed the legal requirement. |
| DG-08 | All blocks -- no mobile specification | FK is voice-first and moves between NYC, East Hampton, and Ireland. Mobile access is not specified anywhere. Is the Web UI responsive? Is there a mobile app? Does push-to-talk work on mobile? The voice interface assumes a browser-based WebSocket connection -- does this work reliably on mobile browsers? | Medium | Sprint 1.8: confirm mobile strategy. Minimum: responsive Web UI that works on mobile Safari/Chrome. Push-to-talk via mobile browser microphone API. Push notifications via Web Push API or native wrapper (PWA). If mobile browser limitations block voice reliability, consider a thin native wrapper (React Native or Capacitor). |
| DG-09 | Block 4 S1.2 Sprint 0.1 "Morning briefing format validation" | Three mock layouts are presented to FK but no wireframes or visual references are provided in the spec. The builder must design these from the text description. | Low | Builder creates wireframes during Sprint 0.1 prep. Use the Block 2 Section 1.5 "Review UI Spec" table as the design brief. Present interactive prototypes if possible (Figma or HTML mockups). |
| DG-10 | BRD S15 -- no hosting/infrastructure specification | The tool stack lists application-layer tools but no infrastructure specification: cloud provider, VM sizing, container orchestration, CI/CD pipeline, monitoring stack, backup strategy. Block 4 dependency D14 notes "hosting infrastructure" as pending but provides no guidance. | High | Builder must propose infrastructure in Sprint 0.1 and get FK approval. Recommendation for V1: single cloud VM (AWS EC2 or DigitalOcean Droplet), 4 vCPU, 16GB RAM, 100GB SSD. Docker Compose for service orchestration. GitHub Actions for CI/CD. Automated daily backups to S3. Monitoring: Datadog or self-hosted Prometheus + Grafana. |

### 3.4 Builder Blockers

Items that will halt development if not resolved before the sprint that requires them.

| # | Blocker | Blocks | Required By | Owner | Resolution Path |
|---|---------|--------|-------------|-------|----------------|
| BB-01 | Airtable PAT not provisioned | All development | Sprint 0.1 (Day 1) | FK | FK creates PAT in Airtable admin with scopes: data.records:read, data.records:write, schema.bases:read, webhook:manage. Share securely with Builder. |
| BB-02 | Google OAuth consent not granted | Gmail, Calendar, Drive integrations; 4 of 6 briefing lanes | Sprint 0.1 | FK | FK authorises OAuth consent screen for the agent's Google Cloud project. Builder provides consent URL. FK clicks through. |
| BB-03 | Claude API key not provisioned | All LLM operations (matching, drafting, briefing generation, advisory) | Sprint 0.1 | Builder | Builder creates Anthropic API account. Verify commercial terms (no training on prompt data). Set up billing. |
| BB-04 | FK not available for Sprint 0.1 demo (briefing format selection) | Briefing UI development | Sprint 0.1 | FK | FK must commit 30 minutes in Week 0 for format review. If unavailable, builder selects default (card layout) and FK can revise in Sprint 1.4. |
| BB-05 | Bio automation trigger mechanism unknown | Bio pipeline integration (Sprint 2.3) | Sprint 0.2 (documentation), Sprint 2.3 (implementation) | Builder + FK | Sprint 0.2: Builder inspects the existing Airtable automation. Documents trigger, input fields, output field, and programmability. If the automation is not API-triggerable, alternative approaches: (a) agent sets Bio Ready? toggle and automation fires, (b) agent calls Claude API directly using the same template. |
| BB-06 | Finance Level field undefined | Mode 1 matching for asset management roles (Sprint 2.1) | Sprint 0.1 | FK | FK provides: valid values for Finance Level, mapping to Level_Tags, rules for when to use Finance Level vs Level_Tags. |
| BB-07 | Diversity_Tags field undefined | V8 scoring, EEOC compliance implementation | Sprint 0.1 | FK | FK provides: valid values, data entry guidance, sensitivity classification. Builder implements appropriate handling. |
| BB-08 | Enterprise Ireland deck and US GTM Hiring Guide not provided | Mode 4 advisory (Sprint 3.1) | Sprint 3.1 (but earlier is better for prompt development) | FK | FK shares documents. Builder ingests into LLM system prompt for Mode 4. |
| BB-09 | Chrome plugin source code access unknown | Plugin enhancement spec (Sprint 3.6) | Sprint 3.6 | FK | FK confirms: (a) plugin source code is accessible, (b) original developer is available or source is modifiable. If neither: plugin enhancements are spec-only deliverables -- no code changes to the plugin. Tenure rating computed server-side as fallback. |
| BB-10 | Hosting infrastructure not provisioned | Production deployment | Sprint 1.1 (can use local dev for demos, but production hosting needed by Phase 1 sign-off at Sprint 1.8) | Builder | Builder proposes infrastructure plan in Sprint 0.1. FK approves budget. Builder provisions in Sprint 0.3-1.1 timeframe. |

### 3.5 Specification Gaps (Items the BRD Mentions But Blocks 1-4 Do Not Fully Specify)

| # | Topic | What Is Missing | Where It Should Live | Priority |
|---|-------|----------------|---------------------|----------|
| SG-01 | Candidate record count | BRD does not state total candidate count. Assumption A08 estimates ~50,000. If actual count is significantly different (10k or 200k), sync strategy, matching throughput, and LLM context management are affected. | Sprint 0.1 schema audit output. | High -- affects architecture decisions. |
| SG-02 | Airtable formula field behaviour | Many Airtable fields are likely formula/rollup/lookup fields (e.g. ALL_INDUSTRY_TAGS, ALL_VERTICAL_TAGS, ALL_PERSONA_TAGS are listed separately from base tags). API behaviour for formula fields differs from regular fields (read-only, computed on access). Builder needs to know which fields are formulas. | Sprint 0.1 schema audit. Document field types (text, number, single-select, multi-select, linked-record, formula, rollup, lookup) for every field the agent reads or writes. | High. |
| SG-03 | Airtable view permissions | Some Airtable views may have filters that restrict visible records. If the agent queries by view name, it sees filtered data. If it queries by table, it sees all records. The agent should always query by table (full data access) and apply filters in code. | Block 1 Section 3.2 should explicitly state: agent queries tables, never views. All filtering done in agent code or filterByFormula. | Medium. |
| SG-04 | Timezone handling | FK operates across NYC (ET), East Hampton (ET), and Ireland (IST/GMT). The briefing generates at 06:00 ET. When FK is in Ireland, 06:00 ET is 11:00 IST -- is this acceptable? Should the briefing time adjust based on FK's location? Calendar events in multiple timezones -- how are they normalised? | Block 2 Section 1.1 should address timezone-aware briefing scheduling. Recommend: FK configures preferred briefing time in settings. Agent detects timezone from Calendar location data and adjusts. | Medium. |
| SG-05 | Concurrent session handling | Block 1 Section 4.2 specifies session continuity across interface switches. But what if FK opens a session on his phone and his laptop simultaneously? Is the same session shared, or are they separate? Can two voice streams be active? | Block 1 Section 4.2. Recommend: single active session. Second connection joins the existing session (shared state). No concurrent voice streams. | Low. |
| SG-06 | Data backup and disaster recovery | Block 3 Section 4.4 mentions backups. Block 4 Section 3.1 mentions daily operations. But no specific backup schedule, backup target, restore procedure, or RTO/RPO targets are defined. | Block 4 Section 3 should include: daily automated backup of all agent state (working memory, long-term memory, audit logs, configuration). Backup to encrypted cloud storage. RTO target: 4 hours. RPO target: 24 hours. Restore procedure documented and tested quarterly. | High. |
| SG-07 | Cost estimation | No cost model for the system. Builder needs to estimate: Claude API token costs (daily briefing + matching + drafting), Deepgram costs (voice minutes), ElevenLabs costs (TTS characters), hosting costs, Airtable plan costs (API access may require pro/enterprise plan). | Separate cost estimate document. Builder produces during Sprint 0.1 based on estimated daily usage patterns. | Medium. |

---

## End of Block 5 -- Final Pass
