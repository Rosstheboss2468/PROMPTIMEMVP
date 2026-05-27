# Block 1 -- Technical Foundation

Personal Agent / Digital Twin for Feargall Kenny
Builder-Ready Technical Specification
Version 1.0 | May 2026 | CONFIDENTIAL

---

## 1. System Architecture Overview

### 1.1 Component Map

The system is composed of seven layers. Each is described below with buy/build designation and primary responsibility.

| # | Component | Description | Buy vs Build | Primary Technology |
|---|-----------|-------------|--------------|-------------------|
| 1 | Orchestration Layer | Central agent loop. Receives user intent (voice or text), resolves entity context (Glenborn / DIN / DI / DIVF / Personal), plans tool calls, executes multi-step workflows, enforces trust/autonomy policy. Maintains conversation state and workflow state across turns. | **Build** | Python agent framework (LangGraph or custom state machine). Runs as a long-lived process with persistent session. |
| 2 | LLM Gateway | Single abstraction over Claude API. Handles prompt construction, system prompt injection (entity context, schema definitions, matching rules), token management, prompt caching, retry/fallback, structured output parsing. All LLM calls route through this gateway -- no direct API calls from other components. | **Build** (thin wrapper) | Anthropic Python SDK with prompt caching enabled. Claude Sonnet for daily operations; Claude Opus for complex matching and advisory drafts. |
| 3 | Memory & Context Store | Three tiers: (a) **Session memory** -- current conversation turns, held in-process. (b) **Working memory** -- active briefing state, current pipeline snapshot, today's action items, stored in Redis or SQLite. (c) **Long-term memory** -- Feargall's preferences, relationship notes, matching calibration feedback, stored in a vector store with semantic retrieval. | **Build** (session + working), **Buy** (vector store) | Redis or SQLite for working memory. Pinecone or Qdrant for long-term vector memory. Embeddings via Anthropic or OpenAI ada-002. |
| 4 | Integration Bus | Normalised interface for all external system reads and writes. Each integration is a typed connector with auth, rate-limit handling, retry, circuit-breaker, and audit logging. All Airtable writes pass through an approval gate (draft -> Feargall approves -> write executes). | **Build** | Python async connectors behind a common `IntegrationClient` interface. Each connector is independently deployable and testable. |
| 5 | Airtable MDM Layer | Airtable base `app0P2B4Nmqp1QMQN` is the **Master Data Management (MDM) system** -- the single source of truth for all entity, candidate, company, client, position, wave, and deal data. The agent reads freely. Writes are gated by the trust model (Section 4 of this document). No shadow database duplicates Airtable master records. | **Buy** (Airtable) + **Build** (sync layer) | Airtable REST API + Airtable Automations (existing bio generation). Local read cache refreshed on a schedule (see Section 3). |
| 6 | Voice Interface Stack | Voice input for Feargall's primary interaction mode. Captures spoken instructions, transcribes, passes to orchestration layer. Speaks back briefing summaries and confirmations. | **Buy** | Deepgram or Whisper for STT. ElevenLabs or Play.ht for TTS. WebSocket-based streaming for low-latency voice loop. |
| 7 | Web UI Layer | Dashboard for morning briefing display, approval workflows (draft emails, Airtable writes, introduction suggestions), conversation history, and settings. Not the primary interaction surface -- voice is primary -- but required for visual review of structured data (pipeline tables, match lists, briefing lanes). | **Build** (lightweight) | Next.js or SvelteKit SPA. Tailwind CSS. Hosted on Vercel or equivalent. WebSocket connection to orchestration layer for real-time updates. |
| 8 | External Service Connectors | Individual typed connectors for each of the 16 integrated systems (see Section 3). Each connector encapsulates authentication, pagination, rate limiting, error handling, and data mapping. | **Build** | Python modules, one per integration. Shared base class for common patterns. |

### 1.2 Component Interaction Model

```
Voice/Text Input
       |
       v
+------------------+
| Voice Interface  |  (STT -> text; TTS <- text)
+------------------+
       |
       v
+------------------+       +------------------+
| Orchestration    |<----->| Memory & Context |
| Layer            |       | Store            |
+------------------+       +------------------+
       |
       v
+------------------+       +------------------+
| LLM Gateway      |<----->| Prompt Cache     |
| (Claude API)     |       | (Anthropic)      |
+------------------+       +------------------+
       |
       v
+------------------+
| Integration Bus  |
+------------------+
       |
       +---> Airtable MDM (read/write-gated)
       +---> Gmail (read/draft)
       +---> Google Drive (read)
       +---> Google Calendar (read/write-gated)
       +---> WordPress (write-gated)
       +---> SendGrid (write-gated)
       +---> YAMM (read)
       +---> LinkedIn Recruiter (read-only, indirect)
       +---> Chrome Plugin (webhook listener)
       +---> PeerSignal / Crunchbase (read)
       +---> ZoomInfo (read)
       +---> Repvue (read)
       +---> WhatsApp (draft only)
       +---> Brdg (future)
       +---> Web UI (WebSocket)
```

### 1.3 Key Architecture Decisions

| Decision | Rationale |
|----------|-----------|
| Airtable as MDM, not a shadow Postgres | Feargall and team already operate in Airtable. Duplicating to a relational DB creates sync drift and doubles data entry burden. Agent reads Airtable directly. Local cache is read-only and disposable. |
| Single LLM gateway, not per-feature LLM calls | Centralises token accounting, prompt caching, model selection, and fallback logic. Prevents prompt sprawl. |
| Voice-first, UI-second | Feargall's primary mode is spoken instruction. The UI is for visual review of structured outputs (briefings, tables, match lists), not for driving workflows. |
| Approval gate on all writes | Trust model (BRD Section 16) requires Feargall to approve all outbound communications and database writes. The integration bus enforces this -- no connector can execute a write without an approval token. |
| Entity context as a first-class concept | Every agent turn resolves which entity context applies (Glenborn / DIN / DI / DIVF / Personal). This determines which matching logic, which team members, and which data scope are active. |

---

## 2. Data Model & Storage

### 2.1 Entity Inventory

Every entity the system touches, with source system, ownership, sync direction, write permissions, and retention policy.

| Entity | Source System (Master) | Owner | Sync Direction | Agent Write Permission | Retention |
|--------|----------------------|-------|----------------|----------------------|-----------|
| **All Companies** | Airtable `All Companies` table | Feargall / Joel | Airtable -> Agent (read cache) | On explicit instruction only. Tag suggestions are advisory-only until approved. | Indefinite in Airtable. Cache refreshed every 4 hours, discarded on restart. |
| **Candidates** | Airtable `Candidates` table | Feargall / Joel | Airtable -> Agent (read cache) | On explicit instruction only. Bio field written by existing Claude automation (separate from agent). | Indefinite in Airtable. Cache refreshed every 4 hours. |
| **Clients / BD Tickler** | Airtable `Clients` table | Feargall / Joe / Marisa | Airtable -> Agent (read cache) | On explicit instruction only. Follow-up date updates on approval. | Indefinite in Airtable. Cache refreshed every 4 hours. |
| **Positions** | Airtable `Positions` table | Feargall | Airtable -> Agent (read cache) | On explicit instruction only. | Indefinite. Cache refreshed every 4 hours. |
| **Waves / Searches** | Airtable `Waves` table | Joel (operational), Feargall (review) | Airtable -> Agent (read cache) | Toggle updates on explicit instruction only. | Indefinite. Cache refreshed every 2 hours (high-change table). |
| **Deals** | Airtable `Deals` table | Feargall / Joe / Marisa | Airtable -> Agent (read cache) | Stage updates on explicit instruction only. | Indefinite. Cache refreshed every 2 hours. |
| **Industry Tags** | Airtable `Industry Tags` table | Feargall | Airtable -> Agent (read cache) | New tag creation on explicit instruction only. | Indefinite. Cache refreshed daily. |
| **Emails (Gmail)** | Gmail API | Feargall | Gmail -> Agent (read) | Draft creation only. Never sends. | Gmail retention policy (user-controlled). Agent stores metadata only (subject, sender, date, thread ID, entity classification). 90-day rolling window in working memory. |
| **Calendar Events** | Google Calendar API | Feargall | GCal -> Agent (read); Agent -> GCal (write on approval) | Create/update events on explicit instruction only. | GCal retention policy. Agent caches 30-day forward window. |
| **Documents** | Google Drive | Feargall / team | Drive -> Agent (read only) | No write permission. | Drive retention policy. Agent indexes metadata only. |
| **Job Postings** | WordPress (Glenborn site) | Feargall | Agent -> WordPress (write on approval) | Create/update/delete posts on explicit instruction. Phase 3 auto-lifecycle on Position status change. | Removed when position closes. |
| **Mass Email Campaigns** | SendGrid / YAMM | Feargall / Joel | Agent -> SendGrid (write on approval) | Segment creation and send on explicit instruction only. | SendGrid retention policy. Agent stores campaign metadata. |
| **Company Intelligence** | PeerSignal, Crunchbase | External | External -> Agent (read only) | No write permission. Read-only enrichment. | Cached 7 days. |
| **Contact Enrichment** | ZoomInfo | External | External -> Agent (read only) | No write permission. | Cached 7 days. |
| **Comp Intelligence** | Repvue | External | External -> Agent (read only) | No write permission. | Cached 14 days. |
| **Introductions** | Brdg (future) | Feargall | Bidirectional on approval | Create introduction on explicit instruction only. | Brdg retention policy. Agent stores intro metadata. |
| **Conversation History** | Agent memory store | Agent | Agent-internal | Agent writes. | 90 days full history. Summary embeddings retained indefinitely. |
| **Feargall Preferences** | Agent long-term memory | Feargall (via feedback) | Agent-internal | Agent writes from Feargall's feedback and calibration. | Indefinite. Versioned. |
| **Matching Calibration** | Agent long-term memory | Feargall (via feedback) | Agent-internal | Agent writes from Feargall's accept/reject signals on match suggestions. | Indefinite. Versioned. |

### 2.2 Logical Entity-Relationship Diagram

```
                    +------------------+
                    |  Industry Tags   |
                    |  (816 tags)      |
                    +--------+---------+
                             |
                             | many-to-many
                             v
+------------------+    +------------------+    +------------------+
|  All Companies   |--->|   Candidates     |--->|     Deals        |
|  (25,000+)       |    |   (central node) |    |  (junction)      |
+--------+---------+    +--------+---------+    +--------+---------+
         |                       |                       |
         | 1:many               | many:many              | many:1
         v                       v                       v
+------------------+    +------------------+    +------------------+
|  Clients / BD    |    |  Waves/Searches  |    |   Positions      |
|  (351 records)   |    |  (per position)  |    |  (per client)    |
+--------+---------+    +------------------+    +------------------+
         |
         | 1:many
         v
+------------------+
|   Positions      |
|  (per client)    |
+------------------+

Cross-cutting entities (not in Airtable hierarchy):
- Gmail threads -> classified by entity (Glenborn/DIN/DI/DIVF/Personal)
- Calendar events -> linked to Clients, Candidates, or entity context
- Google Drive docs -> referenced by Candidates (resumes), Clients (backgrounders)
- WordPress posts -> linked 1:1 to Positions
- SendGrid campaigns -> linked to candidate segments (Airtable filter criteria)
- Introductions (Brdg) -> linked to 2x Candidates or Candidate+Client contact
```

### 2.3 Airtable Field Counts and Key Relationships

| Table | Field Count | Primary Key | Key Foreign Keys |
|-------|-------------|-------------|-----------------|
| All Companies | 242 | Company_name | -> Industry Tags (many-to-many via tag fields), -> Candidates (via employment links), -> Clients (linked) |
| Candidates | 317 | Candidate (name) | -> All Companies (via Activelinkcurrentfirm + employment history), -> Waves (Tied to what wave), -> Deals (linked), -> Positions (via Deals) |
| Clients / BD Tickler | 31 | Client_ID (composite) | -> All Companies (linked), -> Positions (Position Names linked) |
| Positions | 17 | Position Name (composite: Client + Role + Location) | -> Clients (parent), -> Deals (child), -> Waves (child) |
| Waves / Searches | 19 | Auto-ID | -> Positions (parent), -> Candidates (linked pool) |
| Deals | 19 | Auto-ID | -> Candidates (linked), -> Positions (linked) |
| Industry Tags | ~8 fields | Tag name | -> All Companies (many-to-many) |

### 2.4 Tag Inheritance Data Flow

This is critical to understand. Tag inheritance is the engine behind all matching logic.

```
Company record has:
  - core industry tag (1 of 816)
  - parent tag (1 of 143)
  - vertical tag (1 of 50)
  - persona/functional tag (1 of 30)

Candidate works at Company (linked record)
  -> Candidate inherits ALL tags from EVERY linked company in employment history
  -> Candidate total tag set = UNION(all employer tags) + personal tags

WARNING: Inheritance ONLY triggers on linked company records.
Raw text company names from cycler DO NOT trigger inheritance.
Missing-company cleanup queue is a standing data quality priority.
```

### 2.5 Agent-Internal Storage

| Store | Technology | Contents | TTL |
|-------|-----------|----------|-----|
| Session memory | In-process (Python dict / state object) | Current conversation turns, active workflow state, pending approvals | Lifetime of session. Serialised on disconnect, restored on reconnect. |
| Working memory | Redis (or SQLite for single-instance deploy) | Today's briefing state, pipeline snapshot, action item queue, email classification cache, calendar forward window | Per-entity TTL. Briefing: rebuilt daily. Pipeline: 2-hour refresh. Email: 90-day rolling. |
| Long-term memory | Vector store (Pinecone or Qdrant) | Feargall preference embeddings, matching calibration history, relationship context notes, entity-specific decision patterns | Indefinite. Versioned. Old versions retained for audit. |
| Read cache (Airtable) | SQLite or Redis | Full table snapshots for All Companies, Candidates, Clients, Positions, Waves, Deals, Industry Tags | 2-4 hour TTL depending on table change frequency. Invalidated on known write. |

---

## 3. Integration Specifications

### 3.1 Integration Summary Matrix

| # | System | API Type | Auth Method | Rate Limits | Sync Direction | MVP (Phase 1-2) | Later (Phase 3+) | Fallback on Failure |
|---|--------|----------|-------------|-------------|----------------|-----------------|-------------------|-------------------|
| 1 | **Airtable** | REST API v0 | Bearer token (PAT) | 5 req/sec per base | Read always; Write on approval | Full read all 7 tables. Write gated. | Webhook listeners for real-time updates. Automation triggers. | Retry with exponential backoff. Serve from read cache if API down. |
| 2 | **Gmail** | Gmail API v1 (Google) | OAuth 2.0 (Feargall's account) | 250 quota units/sec | Read + Draft creation | Read inbox, classify by entity, surface in briefing. Draft email on instruction. | Thread summarisation. Auto-classification rules. | Queue drafts locally. Surface read failures in briefing. |
| 3 | **Google Calendar** | Calendar API v3 | OAuth 2.0 (same Google account) | 500 req/100sec | Read + Write on approval | Read events, surface in briefing. | Create/update events on instruction. Travel logistics. Tax day-counting (NYC 184-day rule). | Serve from cached forward window. |
| 4 | **Google Drive** | Drive API v3 | OAuth 2.0 (same Google account) | 12,000 req/min | Read only | Read resumes (for bio pipeline context), backgrounders, engagement letters. | Full document indexing for content pipeline. | Non-blocking. Surface "doc unavailable" in output. |
| 5 | **WordPress** | WP REST API v2 | Application password or JWT | No hard limit (self-hosted) | Write on approval | None (Phase 1-2). | Auto-post anonymised JDs on Position activation. Remove on close. Refresh posting dates. | Queue posts locally. Alert Feargall if publish fails. |
| 6 | **SendGrid** | SendGrid Web API v3 | API key (Bearer) | 100 req/sec (free tier varies) | Write on approval | None (Phase 1-2). | Create segments, draft campaigns, send on instruction. | Fall back to YAMM workflow. Alert on send failure. |
| 7 | **YAMM** | Google Sheets (indirect) | Google OAuth (Sheets API) | Sheets API limits: 60 req/min | Read (campaign status) | Read campaign status from tracking sheets. | Draft merge data in Sheets for Joel to send. | Non-blocking. Manual fallback. |
| 8 | **LinkedIn Recruiter** | No direct API access | N/A | N/A | Indirect read only (via Waves table URLs, Joel's comments) | Read Wave URLs and Joel Search Comments from Airtable. Never access LinkedIn directly. | No change. LinkedIn API access is not available for this use case. | N/A -- all LI data comes through Airtable. |
| 9 | **Chrome Plugin / Cycler** | Webhook or Airtable trigger | Airtable webhook or polling | N/A (plugin writes to Airtable) | Airtable <- Plugin (indirect) | Detect new candidate records and updates via Airtable polling or webhook. | Real-time webhook from plugin to agent for immediate processing. | Polling fallback (check Airtable modified dates). |
| 10 | **Claude API** | Anthropic Messages API | API key (x-api-key header) | Tier-dependent (typically 4,000 req/min at scale) | Agent -> Claude (prompt/response) | All LLM operations: briefing generation, matching, drafting, research. Prompt caching enabled. | Extended thinking for complex matching. Batch API for bulk operations (tag suggestions, bio generation). | Retry with backoff. Degrade to cached briefing if API unreachable. |
| 11 | **PeerSignal** | REST API or scraping | API key | Varies by plan | Read only | Company funding and headcount signals for BD trigger identification. | Automated signal monitoring on watchlist companies. | Cache last-known data. Surface "stale data" warning. |
| 12 | **Crunchbase** | Crunchbase Basic API | API key | 200 req/min (Basic) | Read only | Company funding, investor, and acquisition data. | Automated funding event alerts for BD triggers. | Same as PeerSignal. |
| 13 | **ZoomInfo** | ZoomInfo API | OAuth 2.0 or API key | Plan-dependent | Read only | Contact enrichment for candidate and client contact lookup. | Bulk enrichment runs for candidate segments. | Non-blocking. Surface "contact data unavailable." |
| 14 | **Repvue** | Web scraping or data export (no public API) | N/A | N/A | Read only (manual or scheduled scrape) | Comp benchmark data for candidate comp calibration. | Automated comp range updates per function/seniority. | Use last-known data. Flag staleness. |
| 15 | **WhatsApp** | No API integration (draft only) | N/A | N/A | Agent -> clipboard/UI (text output) | Draft WhatsApp messages for Feargall to copy-paste to Joel. | WhatsApp Business API integration if volume justifies. | Always available (text output only). |
| 16 | **Brdg** (future) | TBD (REST API expected) | TBD | TBD | Bidirectional on approval | None (Phase 1-2). | Create double opt-in introductions. Track status. Feed outcomes back to Airtable. | Manual email introduction fallback. |

### 3.2 Airtable Integration Detail (Primary System)

Airtable is the most critical integration. Detailed specification:

**Base ID:** `app0P2B4Nmqp1QMQN`

**Authentication:** Personal Access Token (PAT) with scopes: `data.records:read`, `data.records:write`, `schema.bases:read`, `webhook:manage`.

**Tables and field counts:**
- All Companies: 242 fields
- Candidates: 317 fields
- Clients / BD Tickler: 31 fields
- Positions: 17 fields
- Waves / Searches: 19 fields
- Deals: 19 fields
- Industry Tags: ~8 fields

**Read strategy:**
- Full table sync on agent start-up for all tables. Paginated (100 records per page, Airtable default).
- Incremental sync every 2 hours for high-change tables (Waves, Deals, Candidates) and every 4 hours for stable tables (Companies, Clients, Positions, Tags).
- Use `filterByFormula` to pull only modified records since last sync: `LAST_MODIFIED_TIME() > '{last_sync_timestamp}'`.
- Cache locally in SQLite with full field data. Index on primary key + key foreign keys.

**Write strategy:**
- All writes go through approval gate.
- Agent prepares a write payload (table, record ID, field updates) and presents to Feargall for approval.
- On approval, execute PATCH (update) or POST (create) via API.
- Log every write with timestamp, user who approved, fields changed, old values, new values.
- Existing bio automation (Claude API -> Chat GPT bio field) remains separate from agent writes.

**Rate limit handling:**
- 5 requests/second per base.
- Implement token bucket rate limiter in the Airtable connector.
- Batch reads where possible (up to 100 records per GET).
- For bulk operations (e.g., tag suggestion backfill), use queued writes with 200ms spacing.

**Webhook strategy (Phase 2+):**
- Register webhooks for Candidates, Waves, Deals tables to detect changes in near-real-time.
- Webhook payload triggers cache invalidation for affected records.
- Fallback to polling if webhook delivery fails.

### 3.3 Gmail Integration Detail

**Authentication:** OAuth 2.0 with scopes: `gmail.readonly`, `gmail.compose`, `gmail.modify` (for draft management).

**Read operations:**
- Poll inbox every 15 minutes (or use Gmail push notifications via Google Cloud Pub/Sub for near-real-time).
- For each new message, classify by entity context: Glenborn / DIN / DI / DIVF / Personal. Classification uses sender domain, subject line keywords, thread history, and known contact mapping.
- Extract: sender, recipients, subject, date, thread ID, body text (first 2000 chars), attachments (metadata only).
- Store classification + metadata in working memory. Full body text is not persisted -- re-fetched on demand.

**Write operations:**
- Draft creation only. Agent composes a Gmail draft (to, subject, body, reply-to-thread-ID).
- Feargall reviews in Gmail UI and sends manually.
- Agent never calls `messages.send`.

**DIVF email monitoring:**
- Specific filter: threads containing DIVF-related senders (Marty, Marius, Darragh) or subject keywords.
- Surface in morning briefing DIN/DI/DIVF lane only when action is required.

### 3.4 Google Calendar Integration Detail

**Authentication:** OAuth 2.0 with scope: `calendar.events` (read/write).

**Read operations:**
- Sync 30-day forward window on startup and refresh every hour.
- Extract: event title, start/end, location, attendees, description.
- Surface in morning briefing Personal lane: today's schedule, upcoming events requiring prep (e.g., pre-event briefing 48h before events with guest lists).

**Write operations (Phase 2+):**
- Create events on instruction (e.g., "schedule a call with David Beatty Thursday 3pm").
- Update events on instruction.
- All writes require Feargall approval.

**Tax day tracking (Phase 3):**
- Count days physically present in NYC/NYS based on calendar location data.
- Alert when approaching 184-day threshold.
- Surface in Personal lane of morning briefing.

---

## 4. Authentication, Authorisation & Session Management

### 4.1 V1 Authentication Model (MVP -- Phases 1-2)

**Objective:** Single-user system. Feargall is the only user who interacts with the agent. Authentication exists to secure the system, not to differentiate users.

**Agent access authentication:**
- Feargall authenticates via a pre-shared secret or passphrase on session initiation (voice or web UI).
- Web UI: email + password login with session cookie. No SSO in V1.
- Voice interface: voice recognition is NOT used for auth in V1. Feargall authenticates via web UI or passphrase, then voice session is bound to that authenticated session.
- Session token issued on successful auth. Token TTL: 12 hours (covers a full working day). Renewable without re-auth if activity detected within window.

**Service account credentials (agent -> external systems):**
- All API keys, OAuth tokens, and PATs are stored in environment variables or a secrets manager (e.g., AWS Secrets Manager, Doppler, or .env file for local dev).
- OAuth tokens (Google suite): stored encrypted. Refresh tokens used to maintain access without re-auth. Agent handles token refresh automatically.
- Airtable PAT: single token with full base access. Stored encrypted.
- Claude API key: stored encrypted. Rotated quarterly.
- All other API keys (SendGrid, PeerSignal, Crunchbase, ZoomInfo): stored encrypted.

**No inter-service auth in V1.** The agent is a monolithic process. Internal component calls (orchestration -> integration bus -> connector) do not require authentication. This changes in V2 if components are split into microservices.

### 4.2 Session Continuity

**Problem:** Feargall may start a conversation on voice, switch to web UI to review a table, then return to voice. Sessions must persist across interface switches.

**Solution:**
- Single session ID issued on authentication.
- Both voice interface and web UI connect to the same orchestration layer session via the session ID.
- Conversation history, pending approvals, and workflow state are bound to the session, not the interface.
- If Feargall disconnects (phone dies, browser closes), the session remains active for the TTL window. On reconnect, the agent resumes from last state with a brief summary of pending items.
- Morning briefing is pre-generated. If Feargall opens a session and the briefing is ready, it is delivered immediately without regeneration.

### 4.3 Multi-User Considerations (V1 Scope)

V1 is single-user (Feargall only). However, the BRD identifies potential future users:

| Person | Entity | V1 Interaction | V2+ Potential |
|--------|--------|---------------|---------------|
| Feargall | All | Direct agent interaction (voice + web UI) | Same |
| Joel | Glenborn | Indirect only. Feargall drafts instructions for Joel via the agent. Joel does not access the agent. | Direct access with scoped permissions (Waves, Candidates -- sourcing fields only). |
| Joe Recchia | Glenborn | Indirect only. | Direct access with scoped permissions (Deals, Clients he owns). |
| Marisa Allan | Glenborn | Indirect only. | Direct access with scoped permissions (Deals, Clients she owns). |
| David Beatty | DIN | Indirect only. | Direct access with DIN-scoped permissions. |
| DI team (Gavin, Sarah, Gene, Dave, Jack) | DI | Indirect only. | Read-only briefing access for DI lane. |

**V1 decision:** No multi-user auth infrastructure is built. The system is designed so that adding users later does not require re-architecture -- entity context and write permissions are already modelled per-entity, so adding RBAC is additive.

### 4.4 Domain Access Control (Data Scoping)

Even in V1 (single user), the agent enforces logical data access boundaries per entity context. This matters because Feargall operates across five entities with different confidentiality requirements.

| Entity Context | Data Accessible | Data NOT Accessible Cross-Entity |
|---------------|-----------------|----------------------------------|
| Glenborn | All Companies, Candidates, Clients, Positions, Waves, Deals, Industry Tags. Gmail (Glenborn threads). Calendar. | DI/DIN member personal data not relevant to recruiting. DIVF portfolio details not relevant to recruiting. |
| DIN | All Companies (with Irish affinity filter), Candidates (with Irish affinity fields), DIN project data. | Glenborn client commercial terms (contract, retainer, fee %). Glenborn deal-level candidate comp. |
| DI | DI contact database, event data, Irish affinity fields. | Glenborn pipeline data. DIN commercial project data. |
| DIVF | DIVF email threads, portfolio company names, call notes. | Glenborn pipeline. Candidate comp data. Client terms. |
| Personal | Calendar, personal contacts, content feeds, social matching signals. | Glenborn commercial data in personal-mode outputs. |

**Implementation:** The orchestration layer resolves entity context at the start of each interaction (or when context switches mid-conversation). The LLM system prompt is scoped to the active entity's data boundaries. Integration bus queries are filtered accordingly.

**Cross-entity exception:** Connection matching (Mode 3-6) inherently crosses entity boundaries. When the agent is performing matching, it accesses the full database but outputs are framed in the appropriate entity context. For example, a DIN introduction suggestion references Irish affinity data and functional match data, but does not expose Glenborn fee percentages or deal-stage information.

### 4.5 Trust & Autonomy Enforcement

The BRD (Section 16) defines a trust model. This is enforced architecturally, not just by prompt instruction.

| Action Category | Enforcement Mechanism |
|----------------|----------------------|
| **Autonomous read** (Airtable, Gmail, Calendar, Drive, enrichment APIs) | No gate. Agent reads freely within entity scope. |
| **Autonomous generation** (morning briefing, match suggestions, tag suggestions) | Generated and stored as draft. Presented to Feargall. No downstream action until approved. |
| **Draft creation** (emails, WhatsApp messages, Joel instructions) | Written to draft state. Presented in UI or read via voice. Feargall reviews. Agent does not send. |
| **Gated write** (Airtable field updates, Calendar event creation, WordPress post) | Agent prepares write payload. Presents diff to Feargall ("I want to update [field] on [record] from [old] to [new]"). Feargall approves. Agent executes write and logs. |
| **Blocked** (sending emails, making phone calls, deleting records, bulk writes without per-record approval) | Hard-blocked in integration bus. No code path exists to execute these actions. |

### 4.6 V2 Authentication Upgrade Path

When the system moves to multi-user (BRD open item: Joe/Marisa access model), the following changes apply:

| Component | V1 | V2 |
|-----------|----|----|
| Identity provider | Local auth (email + password or passphrase) | SSO via Google Workspace (all users have Google accounts) or Auth0/Clerk for external IdP. |
| User roles | Single role: `owner` (Feargall). | Roles: `owner` (Feargall), `recruiter` (Joe, Marisa), `sourcer` (Joel), `entity-admin` (David Beatty for DIN), `viewer` (DI team). |
| Data scoping | Entity context resolved by conversation. | Entity context + role-based field-level access. Recruiters see only their owned Deals/Clients. Sourcers see Waves + Candidates (sourcing fields). |
| Write permissions | All writes require Feargall approval. | Owner approves structural writes (new positions, client terms). Recruiters can update their own Deal stages without owner approval. Sourcers can update Wave toggles. |
| Audit log | Write log only. | Full read + write audit log per user. |
| Session management | Single session. 12-hour TTL. | Per-user sessions. Role-appropriate TTL (owner: 12h, others: 8h). Concurrent sessions supported. |

**Migration path:** V2 auth is additive. The `owner` role maps directly to V1 behaviour. New roles are added as configurations, not code rewrites. The entity context and integration bus approval gate are already designed to support per-role policies.

---

## End of Block 1 -- Technical Foundation
