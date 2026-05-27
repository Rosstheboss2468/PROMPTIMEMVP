# Block 2 -- Core Functional Specs

Personal Agent / Digital Twin for Feargall Kenny
Builder-Ready Technical Specification
Version 1.0 | May 2026 | CONFIDENTIAL

---

## 1. Morning Briefing Full Spec

### 1.1 Overview

The morning briefing is the agent's primary daily output. It is generated autonomously from live data, held as a draft, and delivered when Feargall opens a session. Feargall reviews and approves before any downstream action fires. The briefing is exception-driven and action-oriented -- it is not a status report; it is a daily prompt for connection.

**Generation trigger:** Daily at 06:00 ET (configurable). Rebuilt if Feargall has not opened a session by 08:00 ET (to capture overnight data changes). On-demand regeneration via voice or UI command: "Refresh briefing."

**Delivery:** Voice-first (TTS reads lane summaries in priority order). Full structured view available in Web UI simultaneously. Feargall can interrupt voice delivery to drill into a lane.

### 1.2 Lane Specifications

Each lane is independently sourced, ranked, and rendered. Maximum 7 items per lane. Each item carries a recommended action and a rationale string.

#### Lane 1: Finance

| Attribute | Specification |
|-----------|---------------|
| **Purpose** | Pipeline health, revenue visibility, stalled positions. |
| **Upstream Airtable query** | `Positions` table: all records where `Status` is active. Fields: `Position Name`, `Forecast`, `Net forecast`, `Close Probability`, `Retainer paid`, `$$ on table`, `Status`, `# roles`. Joined to `Clients` via parent link for client name. |
| **Ranking logic** | Primary sort: `Net forecast` descending. Secondary: `Close Probability` descending. Exception items (stalled, retainer overdue) float to top regardless of forecast value. |
| **Item triggers** | (a) Top 3 deals by net forecast -- always shown. (b) Stalled positions: `Status` unchanged for 14+ days (compare current `Status` against working memory snapshot from 14 days prior). (c) Fees outstanding: `Retainer paid` = false AND position is 30+ days old. (d) Net forecast delta vs. prior week: computed from working memory weekly snapshot. Show only if delta exceeds +/- 10%. |
| **Item format** | `{position_name} | {client_name} | Net: ${net_forecast} | Prob: {close_probability}% | Status: {status} | Days in status: {days} | Action: {recommended_action}` |
| **Post-approval actions** | Feargall taps/says "follow up" on a stalled position -> agent drafts a client check-in email (routed to Communication Drafting Engine, Section 4). Feargall says "update forecast" -> agent opens Airtable write request for the Positions record. |
| **Exception handling** | If Positions table returns zero active records, lane displays: "No active positions. Review BD lane for pipeline rebuild." If Airtable API is unreachable, lane displays: "Finance data unavailable -- using cached data from {cache_timestamp}." |

#### Lane 2: Search Strategy

| Attribute | Specification |
|-----------|---------------|
| **Purpose** | Searches ready for Feargall's review, sourcing health, boolean drift, cleanup queue. |
| **Upstream Airtable queries** | (a) `Waves` table: `Review status` = 'Owner TO Start'. Fields: `Search / proj status`, `Review status`, `Email status`, `#infolder`, `URL4 project/sheet`, `Joel Search. Comments`, linked `Position Name`. (b) `Deals` table: records where `Stage` has not changed in 10+ days, linked to active Positions. (c) `Candidates` table: count where `Check firm flag` = true (missing-company queue). |
| **Ranking logic** | Priority 1: Waves with `Review status` = 'Owner TO Start' (Feargall's action queue). Within this group, sort by linked Position `Net forecast` descending. Priority 2: High-pool/low-conversion waves (`#infolder` > 50 AND linked Deals count < 3). Priority 3: Stalled deals. Priority 4: Missing-company queue size (shown as a single summary item). |
| **Item triggers** | (a) Waves awaiting Feargall review. (b) Waves with pool > 50 and fewer than 3 active deals (boolean may be too broad or conversion is poor). (c) Deals stalled 10+ days in same stage. (d) Missing-company queue > 20 records. |
| **Sourcing ideas** | For each active search with a Wave in 'Owner TO Start', the agent generates 2-3 sourcing ideas by analysing `Joel Search. Comments` (boolean history), the linked Position's required function/industry/vertical, and the current candidate pool composition. Ideas are framed as: alternative boolean keyword combinations, adjacent industry tags to expand the search, or specific companies to target-source from (drawn from `All Companies` by matching tags). |
| **Item format** | `{wave_name} | Position: {position_name} | Pool: {infolder} | Deals: {deal_count} | Review: {review_status} | Idea: {sourcing_suggestion}` |
| **Post-approval actions** | Feargall says "reviewed" on a wave -> agent queues Airtable write: `Review status` = 'In progress' or 'Complete'. Feargall says "tell Joel" -> agent drafts a WhatsApp message to Joel with the sourcing feedback. |
| **Exception handling** | If no waves have `Review status` = 'Owner TO Start', lane displays: "No searches pending your review. {n} active waves in progress." |

#### Lane 3: BD / Client

| Attribute | Specification |
|-----------|---------------|
| **Purpose** | Client follow-ups due, prospect outreach, careers-page checks, cold outreach signals. |
| **Upstream Airtable queries** | `Clients` table: (a) `Next FU date` <= today. (b) `Last #jobs check` > 14 days ago. (c) `PriorityBD` >= 7 (top quartile) AND no interaction in 30+ days (compare `Last FU date`). Fields: `Client_ID`, `All Companies` (linked), `Client contacts`, `Owner`, `PriorityBD`, `Status`, `Next FU date`, `Last FU date`, `Last #jobs check`, `FU notes`, `Position Names`. |
| **Ranking logic** | Primary: `Next FU date` ascending (most overdue first). Secondary: `PriorityBD` descending. Cold outreach signals (funding, headcount) are ranked below scheduled follow-ups but above routine checks. |
| **Item triggers** | (a) Follow-ups due today or overdue. (b) Careers pages not checked in 14+ days. (c) High-priority prospects gone cold. (d) Cold outreach candidates: companies in `All Companies` with recent funding (PeerSignal/Crunchbase data updated in last 7 days) or headcount growth > 20% YoY, where `Glenborn fit` is positive and no `Client` record exists. |
| **Item format** | `{client_name} | Priority: {priorityBD} | FU Due: {next_fu_date} | Last Contact: {last_fu_date} | Contacts: {client_contacts} | Action: {recommended_action}` |
| **Post-approval actions** | Feargall taps "draft email" -> agent drafts follow-up or cold outreach email (Communication Drafting Engine). Feargall says "checked careers page" -> agent queues Airtable write: `Last #jobs check` = today. |
| **Exception handling** | If no follow-ups due and no signals detected, lane displays: "BD clear today. Next scheduled follow-up: {next_upcoming_date} with {client_name}." |

#### Lane 4: Connections

| Attribute | Specification |
|-----------|---------------|
| **Purpose** | Cross-entity connection suggestions. The core "connection intelligence" output. |
| **Upstream data** | All tables. Recent new candidates (added in last 7 days). Recent BD conversations (Clients with `Last FU date` in last 7 days). DIN/DI additions. Upcoming events (Google Calendar, next 14 days). Content recently flagged. Matching engine (Section 3 of this document) runs nightly to produce a ranked candidate list of potential connections. |
| **Ranking logic** | Connection suggestions scored by the matching algorithm (Section 3). Top 1-3 per day surfaced. Tie-breaker: time-sensitivity (upcoming event > new candidate > BD conversation > content trigger). |
| **Item triggers** | (a) New candidate added whose tag set overlaps with an active search or BD target. (b) BD conversation where the client mentioned a need the agent can match to a candidate or ecosystem contact. (c) DIN/DI addition with Irish affinity who maps to an active Glenborn search or BD target. (d) Upcoming event where an attendee maps to a connection opportunity. (e) Content read that is relevant to a specific relationship. |
| **Item format** | `CONNECT: {person_A} <-> {person_B} | Mode: {matching_mode} | Score: {match_score}/100 | Rationale: {rationale_string} | Suggested action: {action}` |
| **Post-approval actions** | Feargall says "draft intro" -> agent drafts a double opt-in introduction email or Brdg request (Communication Drafting Engine). Feargall says "note for later" -> agent stores the connection suggestion in long-term memory with a follow-up date. |
| **Exception handling** | If matching engine produces no suggestions above threshold (score < 40), lane displays: "No high-confidence connections today. Nearest candidate: {person_A} <-> {person_B} at score {score}. Lower threshold? Say 'show me anyway.'" |

#### Lane 5: DIN / DI / DIVF

| Attribute | Specification |
|-----------|---------------|
| **Purpose** | Entity-specific action items for non-Glenborn contexts. |
| **Upstream data** | (a) DIN: DIN project data, DIN-flagged records in Airtable (entity flag field), David Beatty task pipeline. (b) DI: Event calendar, DI contact database, Irish affinity matches. (c) DIVF: Gmail threads from Marty, Marius, Darragh; subject-line keyword filter for 'DIVF', 'fund', 'portfolio'. |
| **Ranking logic** | DIN commercial items first (monetisation flags). DI event follow-ups second (48-hour window). DIVF items third (light touch -- only items requiring Feargall's input). |
| **Item triggers** | (a) DIN: project milestone due, commercial opportunity flagged (e.g. DI member requesting advisory that should be paid). (b) DI: event within 14 days requiring prep, community introduction from Irish affinity match, follow-up overdue > 48 hours post-event. (c) DIVF: email requiring Feargall's response (investor call scheduling, portfolio company update needing input, funding request triage). |
| **Item format** | `[DIN/DI/DIVF] {description} | Source: {email_thread/airtable_record/calendar_event} | Due: {date_or_urgency} | Action: {recommended_action}` |
| **Monetisation flag format** | `FLAG: {person/firm} received free advisory via {DI/DIN context}. Estimated commercial value: {estimate}. Recommend converting to paid engagement. Action: draft proposal / flag to David Beatty.` |
| **Post-approval actions** | Entity-dependent. DIN: draft communication to David Beatty. DI: draft event invitation or follow-up. DIVF: draft email reply. |
| **Exception handling** | If no items across all three entities, lane is omitted from briefing (not shown as empty). |

#### Lane 6: Personal

| Attribute | Specification |
|-----------|---------------|
| **Purpose** | Social follow-ups, events, logistics, content curation, personal introductions. |
| **Upstream data** | Google Calendar (today + 7 days). Candidates table: `notes for dinner`, `Invite` fields updated in last 7 days. Content feeds (LinkedIn, newsletters -- ingested via Information Ingestion Pipeline, Section 6). Personal contact notes in long-term memory. |
| **Ranking logic** | Time-sensitive items first (today's events, overdue social follow-ups). Content items last. |
| **Item triggers** | (a) Social follow-ups within 48 hours of meeting someone (post-event capture). (b) Event RSVPs needed. (c) Personal introductions from recent meetings (Mode 6 matching). (d) Travel logistics: NYC/Ireland/East Hampton schedule conflicts, packing/booking reminders 72 hours before travel. (e) Content worth sharing or saving. (f) Sports/activity opportunities with key contacts (golf, tennis, cycling matches from contact notes). (g) Tax day count alert when approaching NYC 184-day threshold (Phase 3). |
| **Item format** | `{category}: {description} | Context: {relationship_context} | Action: {recommended_action}` |
| **Post-approval actions** | "Draft follow-up" -> Communication Drafting Engine. "Save article" -> store in long-term memory with tags. "Share on LinkedIn" -> draft LinkedIn post copy. |
| **Exception handling** | If calendar is empty and no social follow-ups pending, lane shows: "Clear day. {n} content items saved for review when you have time." |

### 1.3 Briefing Generation Sequence

```
06:00 ET  CRON trigger fires
          |
          v
  [1] Query Airtable (all 7 tables, incremental sync)
  [2] Query Gmail (new threads since last briefing)
  [3] Query Google Calendar (today + 14 days)
  [4] Query PeerSignal/Crunchbase (watchlist companies)
          |
          v (all queries execute in parallel, 30-second timeout each)
  [5] For each lane, apply ranking logic and item triggers
  [6] For Search Strategy lane, generate 2-3 sourcing ideas per active wave (LLM call)
  [7] Run connection matching algorithm (Section 3) for Connections lane
  [8] Assemble briefing payload
  [9] Store as draft in working memory
          |
          v
  [10] Mark briefing as READY
  [11] When Feargall opens session -> deliver via TTS (summary) + UI (full)
```

### 1.4 Sample Briefing JSON Payload

```json
{
  "briefing_id": "br_20260527_001",
  "generated_at": "2026-05-27T06:02:14-04:00",
  "status": "ready",
  "data_freshness": {
    "airtable_last_sync": "2026-05-27T05:58:30-04:00",
    "gmail_last_poll": "2026-05-27T06:01:05-04:00",
    "calendar_last_sync": "2026-05-27T06:00:12-04:00",
    "peersignal_last_fetch": "2026-05-26T22:00:00-04:00"
  },
  "lanes": {
    "finance": {
      "item_count": 4,
      "items": [
        {
          "id": "fin_001",
          "type": "top_deal",
          "position_name": "Keychain | VP Sales | NYC",
          "client_name": "Keychain",
          "net_forecast": 187500,
          "close_probability": 75,
          "status": "Client Interviews",
          "days_in_status": 8,
          "recommended_action": "Two finalist candidates in play. Push for decision meeting this week.",
          "rationale": "Highest net forecast in pipeline. Two deals at final stage."
        },
        {
          "id": "fin_002",
          "type": "stalled",
          "position_name": "Acme SaaS | CRO | SF",
          "client_name": "Acme SaaS",
          "net_forecast": 120000,
          "close_probability": 40,
          "status": "Sourcing",
          "days_in_status": 21,
          "recommended_action": "Position stalled 21 days in Sourcing. Review wave quality or escalate with client.",
          "rationale": "Status unchanged since 2026-05-06. Three waves active but pool-to-deal conversion is 0%."
        },
        {
          "id": "fin_003",
          "type": "retainer_overdue",
          "position_name": "FinCo | Director Sales | NYC",
          "client_name": "FinCo",
          "net_forecast": 95000,
          "close_probability": 60,
          "status": "Active",
          "days_in_status": 5,
          "retainer_paid": false,
          "position_age_days": 38,
          "recommended_action": "Retainer not received. Position is 38 days old. Follow up with client contact.",
          "rationale": "Retainer paid = false. Position created 2026-04-19."
        },
        {
          "id": "fin_004",
          "type": "forecast_delta",
          "metric": "total_net_forecast",
          "current_value": 845000,
          "prior_week_value": 780000,
          "delta_pct": 8.3,
          "recommended_action": "Pipeline up 8.3% WoW. Driven by new FinCo mandate.",
          "rationale": "Weekly snapshot comparison."
        }
      ]
    },
    "search_strategy": {
      "item_count": 3,
      "items": [
        {
          "id": "ss_001",
          "type": "review_pending",
          "wave_name": "Keychain VP Sales - Wave 3 (AI Governance adjacent)",
          "position_name": "Keychain | VP Sales | NYC",
          "pool_size": 87,
          "deal_count": 2,
          "review_status": "Owner TO Start",
          "sourcing_ideas": [
            "Expand boolean to include 'trust & safety' and 'responsible AI' titles -- adjacent function with transferable skills.",
            "Target-source from Ontera, Securiti, and BigID -- companies tagged 'datagov' with 50-200 employees.",
            "Check Wave 2 rejects for candidates who have since changed roles (cycler refresh recommended)."
          ],
          "recommended_action": "Review 87-candidate pool. Two sourcing expansion ideas generated."
        },
        {
          "id": "ss_002",
          "type": "high_pool_low_conversion",
          "wave_name": "Acme SaaS CRO - Wave 1",
          "position_name": "Acme SaaS | CRO | SF",
          "pool_size": 134,
          "deal_count": 0,
          "recommended_action": "134 candidates, zero deals. Boolean may be too broad. Review Joel's search comments for drift.",
          "rationale": "Pool/deal ratio indicates sourcing quality issue."
        },
        {
          "id": "ss_003",
          "type": "missing_company_queue",
          "queue_size": 34,
          "recommended_action": "34 candidates with unlinked companies. Assign Joel cleanup batch.",
          "rationale": "Missing company links block tag inheritance for these candidates."
        }
      ]
    },
    "bd_client": {
      "item_count": 3,
      "items": [
        {
          "id": "bd_001",
          "type": "followup_due",
          "client_name": "TechVenture Partners",
          "priority_bd": 9,
          "next_fu_date": "2026-05-27",
          "last_fu_date": "2026-05-13",
          "client_contacts": "Sarah Chen (VP Talent)",
          "fu_notes": "Discussed potential CRO search. Waiting on board approval.",
          "recommended_action": "Follow up today. Last contact 14 days ago. Check if board approved the CRO mandate."
        },
        {
          "id": "bd_002",
          "type": "careers_page_overdue",
          "client_name": "DataStream Inc",
          "last_jobs_check": "2026-05-10",
          "days_since_check": 17,
          "recommended_action": "Careers page not checked in 17 days. Assign Joel to review for new openings."
        },
        {
          "id": "bd_003",
          "type": "cold_outreach_signal",
          "company_name": "NovaPay (Series B)",
          "signal": "Raised $45M Series B (Crunchbase, 2026-05-24). 15 open sales roles on careers page.",
          "glenborn_fit": "Strong -- SaaS payments, finserv vertical, 150 employees.",
          "recommended_action": "Cold outreach to CEO or CRO. Reference funding and hiring velocity."
        }
      ]
    },
    "connections": {
      "item_count": 2,
      "items": [
        {
          "id": "conn_001",
          "mode": 1,
          "person_a": "Mike Torres (Candidate)",
          "person_b": "Keychain | VP Sales | NYC",
          "match_score": 82,
          "rationale": "Function: Sales (exact). Seniority: VP (exact). Industry: datagov, cybersecurity (2/3 client tags). Vertical: finserv (exact). Comp: $280k OTE stated vs. $250-315k range (within). Location: NYC (exact). Tenure: 4.2 years avg (solid). Added to DB 3 days ago via Wave 3.",
          "suggested_action": "Move to active Deal. Draft candidate outreach email."
        },
        {
          "id": "conn_002",
          "mode": 5,
          "person_a": "Ciara O'Sullivan (DIN contact, Dublin expat in NYC)",
          "person_b": "Sarah Chen (VP Talent, TechVenture Partners)",
          "match_score": 68,
          "rationale": "Irish affinity: expat (highest weight). Functional overlap: both in talent/HR leadership at growth-stage SaaS. TechVenture is an active Glenborn prospect. Introduction strengthens Glenborn BD relationship while serving DIN community mission.",
          "suggested_action": "Draft warm introduction. Frame as DIN networking with Glenborn BD value-add."
        }
      ]
    },
    "din_di_divf": {
      "item_count": 2,
      "items": [
        {
          "id": "ent_001",
          "entity": "DI",
          "type": "event_prep",
          "description": "DI Summer Mixer -- 12 days out. Guest list received from Gavin (47 names). Pre-event briefing not yet generated.",
          "recommended_action": "Generate pre-event briefing from guest list. Cross-reference attendees against Candidates and All Companies tables."
        },
        {
          "id": "ent_002",
          "entity": "DIVF",
          "type": "email_action_required",
          "description": "Email from Marius (2026-05-26): PortfolioCo Q1 update. Revenue miss. Requests Feargall's input on bridge round intro.",
          "recommended_action": "Review email. If intro warranted, run Mode 3 match for potential bridge investors in network."
        }
      ]
    },
    "personal": {
      "item_count": 2,
      "items": [
        {
          "id": "per_001",
          "type": "social_followup",
          "description": "Met James McCarthy at dinner Saturday. Irish expat, runs a PE-backed logistics SaaS. Noted in 'notes for dinner' field.",
          "context": "No existing record in Candidates or All Companies. Potential Glenborn prospect (PE-backed SaaS) and DIN contact (Irish expat).",
          "recommended_action": "Draft follow-up email within 48-hour window (due today). Create All Companies record for his firm. Flag for DIN."
        },
        {
          "id": "per_002",
          "type": "content",
          "description": "New MAD AI 2026 landscape published (LinkedIn feed). 14 companies not in Airtable database.",
          "recommended_action": "Review map. Batch-add new companies with suggested tags (tag suggestion workflow)."
        }
      ]
    }
  }
}
```

### 1.5 Review UI Spec

| Element | Specification |
|---------|---------------|
| **Layout** | Six-lane horizontal card layout. Each lane is a vertical stack of item cards. Collapsed by default to show lane title + item count. Expand on click/tap. |
| **Item card** | Shows: item type badge, primary text (position/client/person name), metric (forecast/score/date), recommended action as a call-to-action button, rationale as expandable detail. |
| **Action buttons per item** | Context-dependent. Common actions: "Draft email", "Draft WhatsApp", "Approve write", "Note for later", "Dismiss", "Tell me more" (voice: expands rationale). |
| **Bulk actions** | "Approve all writes in this lane", "Dismiss all in this lane", "Export lane as email to self". |
| **Voice interaction** | "Read me the finance lane." "What's the top connection today?" "Skip to BD." "Approve the Keychain follow-up." Agent reads items in priority order, pauses for instruction after each. |

---

## 2. Voice Interaction Spec

### 2.1 Interaction Model

Feargall's primary interface is voice. The agent must support natural conversational interaction with low latency, graceful handoff to visual UI, and ambient capture modes.

### 2.2 Wake / Invoke Modes

| Mode | Trigger | Behaviour |
|------|---------|-----------|
| **Push-to-talk** (Primary, V1) | Physical button press on phone/desktop app, or tap on Web UI microphone icon. | Audio capture begins on press, ends on release. Transcribed and sent to orchestration layer. Lowest latency, most reliable. |
| **Wake word** (V2) | "Hey Feargall" or configurable wake phrase. | Always-listening mode on designated device. Wake word detected locally (on-device model), then audio streams to STT. Privacy consideration: no audio leaves device until wake word confirmed. |
| **Text fallback** | Type in Web UI chat input. | For situations where voice is impractical (noisy room, public setting, quick edits to a draft). |
| **Scheduled delivery** | Morning briefing generation trigger (06:00 ET). | Agent initiates. On session open, agent speaks first: "Good morning. Your briefing is ready. Four items in Finance, two searches pending review..." |

### 2.3 STT / TTS Stack

| Component | Primary Choice | Fallback | Latency Target | Notes |
|-----------|---------------|----------|-----------------|-------|
| **Speech-to-Text** | Deepgram Nova-2 (streaming) | OpenAI Whisper (batch) | < 500ms first-token from end-of-speech to first transcript token | Deepgram streaming via WebSocket. Interim results displayed in UI for visual confirmation. Final transcript sent to orchestration layer. Whisper fallback is batch (higher latency, ~2-3s) -- used only if Deepgram is unreachable. |
| **Text-to-Speech** | ElevenLabs (streaming) | Play.ht or browser-native Web Speech API | < 800ms from text generation complete to first audio playback | ElevenLabs voice cloning available if Feargall wants the agent to sound like a specific voice. Default: professional male voice, neutral American accent. Streaming mode: audio chunks delivered as LLM generates text, enabling sub-second perceived latency. |
| **Voice Activity Detection** | Deepgram VAD (built-in) | WebRTC VAD (client-side) | N/A | Determines when Feargall has stopped speaking. Prevents premature transcription cutoff. Silence threshold: 1.2 seconds (configurable). |
| **Diarisation** | Deepgram diarisation (for multi-speaker) | AssemblyAI | N/A | Required for meeting capture mode (Section 2.6). Not needed for standard voice interaction (single speaker). |

### 2.4 End-to-End Voice Loop Latency Budget

```
Feargall speaks                    0ms
  |
VAD detects end-of-speech         ~200ms
  |
STT final transcript              ~500ms (streaming -- interim results arrive earlier)
  |
Orchestration processes            ~300ms (cache-hit queries)
  |                               ~1500ms (LLM call required)
  |
TTS first audio chunk             ~800ms from text ready
  |
  v
Total (cache hit, no LLM):       ~1.8s  [TARGET for routine queries]
Total (LLM required):            ~3.0s  [TARGET for generative responses]
Total (complex matching):        ~5.0s  [ACCEPTABLE with "thinking" indicator]
```

For responses exceeding 3 seconds, the agent plays a brief audio indicator ("Let me check that..." or a subtle chime) to signal processing.

### 2.5 Voice-to-Visual Handoff

When the agent's response is better viewed than heard (tables, match lists, long briefing items), it performs a voice-to-visual handoff.

| Trigger | Behaviour |
|---------|-----------|
| Response contains a table or list > 5 items | Agent says: "I've put the full list on your screen. The top three are..." then reads the top 3 via TTS. Web UI simultaneously displays the full table. |
| Response contains a draft email or document | Agent says: "I've drafted that email. It's on your screen for review." TTS reads the first sentence. Web UI shows the full draft with edit controls. |
| Response contains a match list with scores | Agent says: "Three matches for the Keychain VP role. Top candidate is Mike Torres at 82. Details are on screen." Web UI shows the ranked list with expandable rationale. |
| Feargall explicitly requests visual | "Show me that" / "Put it on screen" -> agent sends current response to Web UI. |
| Feargall explicitly requests voice | "Read it to me" / "Talk me through it" -> agent reads the current screen content via TTS. |

### 2.6 Meeting Capture Mode

For calls and meetings where Feargall wants the agent to capture content without active participation.

| Attribute | Specification |
|-----------|---------------|
| **Activation** | "Start meeting capture" or "Listen in on this call." Agent confirms: "Meeting capture active. I'll transcribe and summarise when you're done." |
| **Audio source** | System audio capture (for video calls on laptop) or phone call bridge (requires integration with phone system or meeting platform). V1: manual audio feed (Feargall shares system audio to agent via browser tab). V2: direct Zoom/Teams integration. |
| **Transcription** | Full transcript via Deepgram streaming. Stored in working memory. |
| **Diarisation** | Speaker identification. Deepgram diarisation labels speakers as Speaker 1, Speaker 2, etc. Feargall can label speakers post-call: "Speaker 2 was Sarah Chen." |
| **Deactivation** | "Stop meeting capture" or "End capture." Agent confirms and begins post-call processing. |

### 2.7 Post-Call Summary

Generated automatically when meeting capture ends.

```json
{
  "meeting_id": "mtg_20260527_001",
  "duration_minutes": 34,
  "speakers": [
    {"label": "Speaker 1", "name": "Feargall (auto-detected)", "speaking_pct": 45},
    {"label": "Speaker 2", "name": null, "speaking_pct": 55}
  ],
  "summary": "Client call with TechVenture Partners re: CRO search mandate. Board approved. Budget confirmed at $450k base + equity. Timeline: start sourcing next week. Key requirement: enterprise SaaS experience selling to CFOs in finserv vertical. Sarah mentioned competitor Acme just lost their CRO -- potential candidate source.",
  "action_items": [
    {"owner": "Feargall", "action": "Create Position record in Airtable: TechVenture Partners | CRO | NYC", "due": "today"},
    {"owner": "Feargall", "action": "Draft engagement letter and send to Sarah Chen", "due": "2026-05-28"},
    {"owner": "Joel", "action": "Begin sourcing: CRO, enterprise SaaS, finserv vertical, NYC", "due": "2026-05-29"},
    {"owner": "Feargall", "action": "Check Acme SaaS for departing CRO -- potential candidate", "due": "2026-05-28"}
  ],
  "entities_mentioned": [
    {"name": "TechVenture Partners", "type": "client", "airtable_match": "rec_abc123"},
    {"name": "Acme SaaS", "type": "company", "airtable_match": "rec_def456"}
  ],
  "transcript_url": "/transcripts/mtg_20260527_001.txt",
  "push_to_action": {
    "create_position": {"table": "Positions", "prefilled": {"Company": "TechVenture Partners", "Role name": "CRO", "City": "NYC", "BaseLow": 400000, "Base High": 450000}},
    "draft_engagement_letter": {"template": "glenborn_engagement_standard", "client": "TechVenture Partners"},
    "create_joel_task": {"message": "New search: TechVenture Partners CRO, enterprise SaaS, finserv, NYC. Start Wave 1 with broad boolean. Check Acme SaaS departures.", "channel": "whatsapp"}
  }
}
```

### 2.8 Push-to-Action

Post-call summaries and briefing items generate structured action payloads that Feargall can approve with a single voice command or tap.

| Action Type | Voice Command | What Happens |
|-------------|---------------|--------------|
| Create Airtable record | "Create that position" | Agent presents pre-filled record for approval. On approve, writes to Airtable. |
| Draft email | "Draft the engagement letter" | Agent generates draft from template + call context. Opens in review UI. |
| Task Joel | "Send that to Joel" | Agent drafts WhatsApp message from action items. Shows for review. |
| Schedule follow-up | "Remind me Friday" | Agent creates calendar event or internal reminder. |
| Dismiss | "Skip that" / "Not now" | Action item moves to deferred queue. Re-surfaces in next briefing if not completed. |

---

## 3. Matching & Connection Logic Full Algorithm

### 3.1 Overview

The matching engine is the agent's primary intellectual property layer. It operationalises Feargall's connection-making logic across six modes. All modes share the same base scoring framework; each mode applies mode-specific variable weights and thresholds.

### 3.2 Base Scoring Framework

Every match is scored on a 0-100 scale. The score is a weighted sum of variable scores, where each variable score is 0-10.

```
match_score = SUM(variable_score_i * weight_i) / SUM(weight_i) * 10

Where:
  variable_score_i = 0 to 10 for each matching variable
  weight_i = mode-specific weight for that variable
  Final score normalised to 0-100
```

### 3.3 Variable Scoring Definitions

| # | Variable | Score 10 (Perfect) | Score 7 (Strong) | Score 4 (Partial) | Score 0 (Fail) | Hard/Soft |
|---|----------|-------------------|-------------------|-------------------|----------------|-----------|
| V1 | **Function** | Exact function match (e.g. Sales to Sales) | Adjacent function with demonstrated crossover (e.g. Account Management to Sales with AM titles showing quota-carrying) | Related function (e.g. Customer Success to Account Management) | Unrelated function (e.g. Engineering to Sales) | **Hard** (Modes 1,2) / Soft (Modes 3-6) |
| V2 | **Seniority** | Exact level match (e.g. VP to VP role) | One level adjacent (e.g. Director to VP role with strong trajectory) | Two levels apart (e.g. Senior IC to VP) | Three+ levels apart | **Hard** (Modes 1,2) / Soft (Modes 3-6) |
| V3 | **Industry** | 3+ overlapping industry tags between candidate and target | 2 overlapping industry tags | 1 overlapping industry tag | Zero overlap AND zero parent-tag overlap | Soft |
| V4 | **Vertical** | Exact vertical match (e.g. finserv to finserv client) | Adjacent vertical (e.g. insurance to finserv) | Different vertical but shared parent tag | No vertical connection | Soft |
| V5 | **Comp** | Candidate stated comp within target range | Candidate comp within 10% of range boundary | Candidate comp 10-15% outside range | Candidate comp >15% outside range | Soft (flag) |
| V6 | **Location** | Exact city match | Same metro area or state | Same region, remote-tolerant role | Different region, non-remote role | Soft |
| V7 | **Tenure** | Average tenure >= 3 years, no stints < 18 months | Average tenure >= 2.5 years, max 1 stint < 18 months | Average tenure >= 2 years, max 2 short stints | Average tenure < 2 years or 3+ short stints | Soft (flag) |
| V8 | **DEI/Diversity** | Client-specified diversity requirement met | Diversity attribute present, not explicitly required | N/A (no diversity requirement) | N/A | Soft (additive only -- never penalises) |
| V9 | **Education** | Target school/credential match (when role requires) | Strong school, relevant credential | Adequate education | Education gap for role requiring specific credential | Soft |
| V10 | **Platform Exposure** | Exact platform match (e.g. Salesforce when required) | Adjacent platform experience | General category experience | No relevant platform experience | Soft (role-dependent) |
| V11 | **Visa** | US citizen or permanent resident | Valid work visa (H-1B, O-1) with employer willing to transfer | Visa requiring sponsorship | No work authorisation | Soft (flag) |
| V12 | **Irish Affinity** | Irish expat (born Ireland, living abroad) | 1st generation Irish, active in Irish organisations | 2nd/3rd generation, or broader expat affinity (UK/Aus/Can/SA/EU) | No affinity connection | Soft (Mode 5 only; zero-weight in other modes) |
| V13 | **Personal Signals** | Multiple personal overlaps (sports, school, neighbourhood) | 1-2 personal overlaps | Weak personal connection | No personal connection data | Soft (Mode 6 only) |

### 3.4 Mode-Specific Weight Tables

#### Mode 1 -- Candidate to Position (Recruiting Match)

| Variable | Weight | Hard Gate? | Notes |
|----------|--------|------------|-------|
| V1 Function | 10 | Yes -- score < 4 disqualifies | Non-negotiable. Inconsistent function history (multiple unrelated functions) penalised: max score 7. |
| V2 Seniority | 9 | Yes -- score < 4 disqualifies | Level_Tags must meet or exceed role requirement. Finance Level used for asset management roles. |
| V3 Industry | 7 | No | Either industry OR vertical required; both preferred. If V3 + V4 both < 4, flag as weak fit. |
| V4 Vertical | 6 | No | See V3 note. Combined industry+vertical floor: at least one must score >= 4. |
| V5 Comp | 5 | No (flag at score < 4) | Candidate-stated expectations only. Salary history questions illegal in many US jurisdictions. Flag >15% gaps to Feargall. |
| V6 Location | 4 | No | Remote tolerance applied when role permits. Location mismatch with remote role: score 7. |
| V7 Tenure | 4 | No (flag at score < 4) | Tenure Rating field preferred. If null, compute from career history. |
| V8 DEI/Diversity | 2 | No | Additive only. Applied when client specifies requirement. Glenborn also proactively surfaces diverse candidates (bonus point, never penalty). |
| V9 Education | 2 | No | Role-dependent weight. Asset management and specialist roles: weight increases to 4. |
| V10 Platform | 3 | No | Role-dependent. If Position specifies platform requirement, weight increases to 6. |
| V11 Visa | 1 | No (flag at score < 4) | Assumed eligible unless flagged. |
| V12 Irish Affinity | 0 | No | Not used in Mode 1. |
| V13 Personal | 0 | No | Not used in Mode 1. |

**Mode 1 disqualification rules:** If V1 < 4 OR V2 < 4, candidate is disqualified regardless of total score. If V3 + V4 combined weighted score < combined weight * 0.4, candidate is flagged as "weak industry fit" but not disqualified.

**Mode 1 threshold:** Score >= 60 = "Strong match, present to client." Score 45-59 = "Potential match, review with Feargall." Score < 45 = "Weak match, do not surface unless pool is thin."

#### Mode 2 -- Candidate to Market (Career Advisory)

| Variable | Weight | Notes |
|----------|--------|-------|
| V1 Function | 10 | Anchor for positioning advice. "Changing function is very hard." |
| V2 Seniority | 8 | Determines target role level. |
| V3 Industry | 8 | "Keeping industry AND vertical maximises earnings." |
| V4 Vertical | 7 | "OK to change one [industry or vertical] but not both." |
| V5 Comp | 6 | Market calibration. Repvue data used for comp benchmarking. |
| V6 Location | 5 | Location change advice: "If relocating, keep everything else constant." |
| V7 Tenure | 3 | Affects positioning narrative (explain gaps or short stints). |
| V8 DEI/Diversity | 0 | Not applicable in career advisory mode. |
| V9 Education | 3 | Credential positioning advice. |
| V10 Platform | 4 | Which platforms to emphasise on LinkedIn/resume. |
| V11 Visa | 2 | Constrains target company set. |
| V12 Irish Affinity | 0 | Not used in Mode 2 (unless DIN variant, then Mode 5 applies). |
| V13 Personal | 0 | Not used in Mode 2. |

**Mode 2 output:** Not a score but a positioning narrative. The scoring framework identifies the candidate's strongest dimensions, weakest dimensions, and generates:
1. Target company list (filtered from `All Companies` by matching tags + Glenborn priority).
2. Positioning advice: which function/seniority/industry combination to lead with.
3. LinkedIn/resume optimisation: title keywords, competitor association, achievement framing, management scope, industry name-dropping.
4. Key rules applied: function stability, industry/vertical change risk, location constants.

#### Mode 3 -- Glenborn BD (Firm to Ecosystem)

| Variable | Weight | Notes |
|----------|--------|-------|
| V1 Function | 3 | Less critical -- BD is about firm-level fit, not individual function match. |
| V2 Seniority | 2 | Contact seniority for outreach targeting only. |
| V3 Industry | 9 | Primary signal: does the target firm operate in a Glenborn-relevant industry? |
| V4 Vertical | 7 | Does the target firm sell to verticals Glenborn has candidate depth in? |
| V5 Comp | 0 | Not applicable to BD. |
| V6 Location | 3 | NYC-area firms preferred but not required. |
| V7 Tenure | 0 | Not applicable to BD. |
| V8 DEI/Diversity | 0 | Not applicable to BD. |
| V9 Education | 0 | Not applicable to BD. |
| V10 Platform | 0 | Not applicable to BD. |
| V11 Visa | 0 | Not applicable to BD. |
| V12 Irish Affinity | 0 | Not used in Mode 3 (Mode 5 variant adds this). |
| V13 Personal | 0 | Not used in Mode 3. |

**Mode 3 additional signals (not in base framework):**
- `BD priority` score from Clients table (normalised to 0-10).
- Trigger signals: recent funding (PeerSignal/Crunchbase), headcount growth > 20% YoY, open sales roles on careers page.
- Existing relationship: `client status?` field. Active clients weighted for upsell; lapsed clients weighted for re-engagement.
- Glenborn candidate depth: count of candidates in DB matching the target firm's industry/vertical tags. Higher depth = stronger positioning in outreach.

**Mode 3 scoring formula:**
```
bd_score = (industry_fit * 9 + vertical_fit * 7 + bd_priority * 8 + 
            trigger_signal_bonus * 6 + relationship_strength * 5 + 
            candidate_depth * 5 + location * 3) / 43 * 100
```

**Mode 3 threshold:** Score >= 55 = "Active outreach candidate." Score 35-54 = "Monitor for trigger." Score < 35 = "Not a current priority."

#### Mode 4 -- GTM Advice European Firm to US Market

| Variable | Weight | Notes |
|----------|--------|-------|
| V3 Industry | 8 | Determines US market positioning advice. |
| V4 Vertical | 7 | Vertical-to-city mapping for location advice. |
| V6 Location | 6 | PLG -> Tier 2 city. Enterprise -> major metro. |

**Mode 4 is advisory, not matching.** The scoring framework is not used to rank matches but to structure the advisory output. The agent applies Feargall's US GTM Hiring Guide framework:

Advisory output structure:
1. **US readiness assessment:** Localised materials, US references, competitive positioning, legal entity status.
2. **Funnel-first recommendation:** Pipeline-building approach (fractional sellers, SDR firms, trade shows).
3. **Location recommendation:** Based on vertical-to-city mapping and GTM model (PLG vs enterprise).
4. **First hire profile:** Player-coach default. Comp benchmarks (2026): IC 3-5 yrs $140-220k OTE; Senior IC $200-260k; Player Coach $250-315k; VP $400-450k; CRO $450-500k. Add 15% fully loaded.
5. **Scaling timeline:** AE 1 in months 1-6, 3 by month 12, 6 by month 18, 20 at 2 years+.
6. **Entry point classification:** Paying Glenborn client / DI-DIN firm (flag monetisation) / Enterprise Ireland referral (track conversion).

#### Mode 5 -- Irish / Expat Affinity Matching (DIN)

Mode 5 applies the SAME scoring framework as the base mode (1, 2, or 3) with V12 Irish Affinity activated and weighted.

| Variable | Weight Adjustment from Base Mode | Notes |
|----------|----------------------------------|-------|
| V12 Irish Affinity | Weight = 8 (activated) | Highest affinity: Irish expat (10). 1st generation (8). Active in Irish orgs (7). 2nd/3rd gen (5). Broader expat -- UK, Aus, Can, SA, EU (4). |
| All other variables | Same as base mode | DIN matching is the base mode PLUS the affinity layer. Not a separate system. |

**Irish Affinity Scoring Detail:**

| Signal | Score |
|--------|-------|
| Expat (born Ireland, living abroad) | 10 |
| 1st generation, active in Irish organisations or educated in Ireland | 8 |
| 1st generation, passive connection | 6 |
| 2nd/3rd generation with active involvement | 5 |
| 2nd/3rd generation, name/heritage only | 3 |
| English-speaking expat (UK, Aus, Can, SA) with expat community involvement | 4 |
| EU expat with expat community involvement | 3 |
| No Irish or expat affinity | 0 |

**Sub-signals (additive, +1 each, max +3):**
- Geographic origin overlap (same town/county/province as connection target)
- Shared Irish university (Trinity, UCD, UCC, DCU, NUIG, Maynooth)
- Shared Irish organisation (GAA club, Irish business network, rugby/soccer)
- Northern Ireland community alignment (relevant for NI-specific introductions)

**Mode 5 threshold:** Base mode threshold applies. Irish affinity acts as a booster -- a candidate who scores 50 in base Mode 1 with V12 = 8 could score 58+ after re-normalisation, lifting them above the "present to client" threshold.

#### Mode 6 -- Personal & Event-Based Matching

| Variable | Weight | Notes |
|----------|--------|-------|
| V1 Function | 3 | Professional relevance adds value but is not primary. |
| V3 Industry | 3 | Professional context for conversation starters. |
| V12 Irish Affinity | 6 | Strong personal connector. |
| V13 Personal Signals | 10 | Primary matching dimension. See breakdown below. |

**Personal Signal Scoring (V13):**

| Signal | Score (0-10) | Notes |
|--------|-------------|-------|
| Country / expat match | 3 | Expat-to-expat is standalone strong signal regardless of nationality. |
| Sports overlap (golf, tennis, cycling) | 2 | Relationship-deepening activities. Teams supported noted separately. |
| Kids' schools overlap | 2 | Strong NYC social connector. |
| College/university overlap | 1 | Social and professional. |
| Religion relevance | 1 | Applied with judgment. Jewish/Gentile relevant in NYC professional-social context. |
| Energy/personality fit | 1 | From 'notes for dinner', 'Invite' fields. Subjective -- cannot be fully systematised. Agent surfaces but Feargall decides. |
| Sum capped at 10 | | |

**LGBTQ+ and gender:** Given equal emphasis. Agent proactively surfaces affinity-based professional networking opportunities for women and LGBTQ+ professionals. These connections are surfaced without waiting for a client to specify a DEI requirement. Applied as a bonus signal (+1 to V13 when affinity group networking opportunity identified), never as a penalty.

**Mode 6 threshold:** Score >= 40 = "Suggest introduction." Score 25-39 = "Note for context if attending same event." Score < 25 = "Do not surface."

### 3.5 Tenure Rating Algorithm

The BRD identifies this as an open item. The following algorithm is proposed to close the gap. It is designed for the Chrome plugin to compute and display in real-time, and to write the result to the `Tenure Rating` field in Airtable.

**Input:** Candidate's employment history (list of roles with start/end dates).

**Algorithm:**

```python
def compute_tenure_rating(roles: list[dict]) -> dict:
    """
    roles: list of {"company": str, "title": str, "start": date, "end": date|None}
           ordered most recent first. end=None means current role.
    
    Returns: {"score": float (1-10), "label": str, "flags": list[str]}
    """
    if not roles:
        return {"score": 5.0, "label": "Insufficient data", "flags": ["no_history"]}
    
    tenures = []
    for role in roles:
        end = role["end"] or date.today()
        months = (end - role["start"]).days / 30.44
        tenures.append(months)
    
    # Core metrics
    avg_tenure_months = sum(tenures) / len(tenures)
    current_tenure_months = tenures[0]  # most recent role
    short_stints = sum(1 for t in tenures if t < 18)  # < 18 months
    very_short_stints = sum(1 for t in tenures if t < 12)  # < 12 months
    long_stints = sum(1 for t in tenures if t >= 36)  # >= 3 years
    total_roles = len(tenures)
    
    # Base score from average tenure
    if avg_tenure_months >= 48:
        base = 9.0
    elif avg_tenure_months >= 36:
        base = 8.0
    elif avg_tenure_months >= 30:
        base = 7.0
    elif avg_tenure_months >= 24:
        base = 6.0
    elif avg_tenure_months >= 18:
        base = 5.0
    elif avg_tenure_months >= 12:
        base = 3.5
    else:
        base = 2.0
    
    # Adjustments
    adjustments = 0.0
    flags = []
    
    # Current role tenure bonus (stability signal)
    if current_tenure_months >= 36:
        adjustments += 1.0
    elif current_tenure_months >= 24:
        adjustments += 0.5
    
    # Long stint bonus
    if long_stints >= 2:
        adjustments += 0.5
    
    # Short stint penalties
    if total_roles >= 3:
        short_ratio = short_stints / total_roles
        if short_ratio > 0.5:
            adjustments -= 1.5
            flags.append("majority_short_stints")
        elif short_ratio > 0.33:
            adjustments -= 0.75
            flags.append("frequent_short_stints")
    
    # Very short stint penalty (< 12 months)
    if very_short_stints >= 2:
        adjustments -= 1.0
        flags.append("multiple_sub_year_stints")
    
    # Recent trajectory: improving or worsening?
    if len(tenures) >= 3:
        recent_avg = sum(tenures[:2]) / 2
        older_avg = sum(tenures[2:]) / len(tenures[2:])
        if recent_avg > older_avg * 1.3:
            adjustments += 0.5  # tenure improving
            flags.append("improving_trajectory")
        elif recent_avg < older_avg * 0.6:
            adjustments -= 0.5  # tenure worsening
            flags.append("declining_trajectory")
    
    # Early career forgiveness (first 2 roles)
    # If candidate has 5+ roles, don't penalise first 2 for being short
    # (career exploration phase)
    if total_roles >= 5:
        early_roles = tenures[-2:]  # oldest 2
        if all(t < 18 for t in early_roles):
            adjustments += 0.5
            flags.append("early_career_exploration_discounted")
    
    # Sales-specific: sales candidates get slight forgiveness for
    # company-driven departures (ramp + 4 quarters is ~18 months)
    # This is applied externally via function tag check
    
    score = max(1.0, min(10.0, base + adjustments))
    
    # Label
    if score >= 8:
        label = "Excellent tenure"
    elif score >= 6:
        label = "Solid tenure"
    elif score >= 4.5:
        label = "Acceptable tenure"
    elif score >= 3:
        label = "Tenure concerns"
    else:
        label = "Significant tenure risk"
    
    return {"score": round(score, 1), "label": label, "flags": flags}
```

**Sales candidate adjustment:** If `Function_Tags` contains 'Sales', apply a +0.5 adjustment to the base score before penalties. Rationale: sales roles have higher involuntary turnover due to ramp failure, territory changes, and company-side pivots. A sales candidate with 2-year average tenure is relatively more stable than an operations candidate with the same average.

**Plugin display:** Score shown as `{score}/10 ({label})` with flag indicators. Example: `7.2/10 (Solid tenure)` or `3.8/10 (Tenure concerns) -- frequent short stints, declining trajectory`.

### 3.6 Tie-Breaking Rules

When two or more candidates/connections have the same overall score (within 2 points):

| Priority | Tie-Breaker | Rationale |
|----------|-------------|-----------|
| 1 | Recency of data | Candidate whose Airtable record was updated more recently is preferred (fresher data = higher confidence in match accuracy). |
| 2 | Open to opportunities | Candidate with `open_to_opps` = true, especially with recent `Date_open_to_opps`, is preferred (higher reachability). |
| 3 | Existing relationship | Candidate with `Glenborn Rating` or `fk comments` populated is preferred (Feargall has prior context). |
| 4 | Tag depth | Candidate with more overlapping tags (richer profile) is preferred. |
| 5 | Tenure rating | Higher tenure rating breaks final ties. |

### 3.7 Ranked Output with Rationale Strings

Every match output includes a human-readable rationale string. This is critical for Feargall's review -- he needs to understand WHY the agent ranked a match, not just the score.

**Rationale string template:**
```
"Function: {function_match_detail} ({v1_score}/10). 
 Seniority: {seniority_detail} ({v2_score}/10). 
 Industry: {industry_overlap_detail} ({v3_score}/10). 
 Vertical: {vertical_detail} ({v4_score}/10). 
 Comp: {comp_detail} ({v5_score}/10). 
 Location: {location_detail} ({v6_score}/10). 
 [Mode-specific variables as applicable]. 
 Overall: {total_score}/100. {threshold_label}."
```

**Example:**
```
"Function: Sales (exact match, consistent history). Seniority: VP (exact -- 
current VP title, 3 years in role). Industry: datagov, cybersecurity overlap 
(2 of 3 client tags). Vertical: finserv (exact match). Comp: $280k OTE stated 
vs. $250-315k range (within range). Location: NYC (exact). Tenure: 7.2/10 
(solid, 4.2yr avg). Overall: 82/100. Strong match -- present to client."
```

### 3.8 Feedback Loops

The matching engine improves over time through Feargall's accept/reject signals.

| Signal | Source | Effect |
|--------|--------|--------|
| Feargall approves a match suggestion | Briefing review / voice command | Positive signal. Agent stores the match profile and score as a "good match" example in long-term memory. Over time, weight calibration adjusts toward patterns Feargall consistently approves. |
| Feargall rejects a match suggestion | Briefing review / voice: "No, not a fit" | Negative signal. Agent asks: "What made this a poor fit?" (optional). Stores rejection with reason. Adjusts weight calibration away from the rejected pattern. |
| Feargall overrides a score | "This is stronger than you think" / "Too high" | Direct calibration signal. Agent stores the override and the delta. If overrides consistently push a variable's score in one direction, the weight for that variable adjusts. |
| Deal outcome | Deal reaches placement (positive) or falls through (negative) at a specific stage | Strongest signal. Agent correlates the original match score and variable breakdown with the outcome. Adjusts mode-specific thresholds over time. |
| Threshold adjustment | "Show me weaker matches for this role" / "Only show me strong matches" | Temporary per-search threshold override. Agent tracks whether Feargall consistently requests lower/higher thresholds for certain role types and adjusts defaults. |

**Calibration cadence:** Weight adjustments are computed monthly from accumulated signals. Minimum 20 signals per mode before any weight adjustment is applied. Maximum single-adjustment magnitude: +/- 1 weight point per variable per month.

---

## 4. Communication Drafting Engine

### 4.1 Overview

The agent drafts all outbound communications. It never sends. Feargall reviews every draft before it leaves the system. The engine supports multiple output formats, each with specific input context, tone, length, and delivery mechanisms.

### 4.2 Output Formats

#### 4.2.1 Client Email (Glenborn)

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Briefing BD lane action, voice command ("draft a follow-up to TechVenture"), post-call action item. |
| **Input context** | Client record from Airtable (`Client_ID`, `FU notes`, `Interactions copy`, `Client contacts`, `Position Names`, `Status`). Recent email thread (Gmail, last 3 messages in thread). Post-call summary if applicable. Active Deals and their stages. |
| **Template variants** | (a) Scheduled follow-up: warm check-in, reference last conversation topic. (b) Cold outreach: reference a specific signal (funding, headcount, open roles). (c) Candidate presentation: introduce 1-3 candidates with summary bios. (d) Engagement letter: formal terms letter from template. (e) Re-engagement: lapsed client, reference past placements or relationship. |
| **Tone** | Professional, direct, confident. No hedging. Short paragraphs. Feargall's voice: authoritative but warm, Irish-American directness, relationship-forward. |
| **Length** | Cold/follow-up: 80-150 words. Candidate presentation: 200-400 words (depends on candidate count). Engagement letter: template-driven (variable length). |
| **Personalisation** | Reference at least one specific detail from prior interactions (`FU notes`, `Interactions copy`). For cold outreach, reference the specific trigger signal. Never generic. |

#### 4.2.2 Candidate Email (Glenborn)

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Match approved in Connections lane, voice command, Wave email outreach. |
| **Input context** | Candidate record (`Candidate`, `Title`, `Function`, email, `Glenborn Comments`, `fk comments`). Position record (`Position Name`, `Role name`, `City`, `BaseLow`-`Base High`). Client blurb (anonymised unless candidate is at interview stage). |
| **Template variants** | (a) Initial outreach: introduce opportunity, gauge interest. (b) Role briefing: detailed role description for interested candidate. (c) Follow-up: nudge for response after initial outreach. (d) Rejection: respectful decline with future consideration note. (e) Offer-stage coordination: logistics and terms. |
| **Tone** | Approachable, professional, respectful of candidate's time. Not salesy. Specific about the opportunity. |
| **Length** | Initial outreach: 60-100 words. Role briefing: 150-250 words. Follow-up: 40-60 words. |

#### 4.2.3 LinkedIn InMail (Glenborn)

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Wave `Email status` action, Joel task instruction. |
| **Input context** | Candidate record (title, company, function). Wave record (`inmail template` field if populated). Position record (anonymised role description). |
| **Template variants** | (a) Standard sourcing InMail: short, specific, one question hook. (b) Passive candidate InMail: softer approach for non-job-seekers. (c) Re-engagement InMail: previously contacted candidate, new opportunity. |
| **Tone** | Brief. Specific. One clear ask. No buzzwords. Under 300 characters for the hook/first paragraph (InMail preview length). |
| **Length** | 100-200 words maximum. |

#### 4.2.4 WhatsApp to Joel (Glenborn)

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Post-briefing action, post-call action, voice command ("tell Joel to..."). |
| **Input context** | The specific instruction or task. Wave/Position context if search-related. |
| **Tone** | Direct, directive, short. Bullet points for multiple items. No pleasantries needed (Joel expects task messages). |
| **Length** | 20-80 words. Numbered if multi-step. |
| **Format** | Plain text (WhatsApp formatting: *bold* for emphasis, no markdown). |

#### 4.2.5 Introduction Email (Cross-Entity)

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Connections lane approved match, voice command, DIN/DI introduction request. |
| **Input context** | Both parties' records from Airtable. Matching rationale string. Entity context (Glenborn / DIN / DI). Relationship context from long-term memory. |
| **Template variants** | (a) Double opt-in (Phase 3, Brdg): separate emails to each party asking permission. (b) Direct introduction: single email to both parties with context on each. (c) DIN/DI community introduction: Irish affinity framing. |
| **Tone** | Warm, specific about why these two people should know each other. Never generic "you two should connect." Always includes a concrete reason. |
| **Length** | Opt-in ask: 60-100 words per party. Direct intro: 100-200 words. |

#### 4.2.6 DIN / DI Communication

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | DIN/DI lane action, event follow-up, community outreach. |
| **Input context** | DI/DIN contact record, event details, Irish affinity data. |
| **Template variants** | (a) Event invitation. (b) Post-event follow-up. (c) Community introduction (Mode 5). (d) DIN project update (to David Beatty). |
| **Tone** | Community-oriented, warm, Irish identity-forward where appropriate. Professional but less formal than Glenborn client correspondence. |
| **Length** | Event invitation: 80-150 words. Follow-up: 60-100 words. |

#### 4.2.7 Advisory Memo (Mode 4)

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Enterprise Ireland session prep, European firm advisory request. |
| **Input context** | Company profile (industry, vertical, stage, funding, team size). US GTM Hiring Guide framework. Feargall's Mode 4 IP. |
| **Template** | Structured memo: US readiness assessment, funnel-first recommendation, location advice, first hire profile, comp benchmarks, scaling timeline. |
| **Tone** | Advisory, authoritative. Framework-driven. |
| **Length** | 500-1000 words. |

#### 4.2.8 Content / LinkedIn Post

| Attribute | Specification |
|-----------|---------------|
| **Trigger** | Content curation in Personal lane, voice command ("draft a LinkedIn post about this"). |
| **Input context** | Source article or content. Feargall's existing article library for voice/angle consistency. |
| **Tone** | Feargall's LinkedIn voice: insightful, practical, experience-driven. Not thought-leader-generic. Specific anecdotes and data points. |
| **Length** | 100-250 words for standard post. 50-80 words for share with comment. |

### 4.3 Tone Matching System

The agent maintains a tone profile for Feargall, calibrated from his existing communications and article library.

| Dimension | Feargall's Profile | Anti-Pattern (avoid) |
|-----------|-------------------|---------------------|
| Directness | High. Leads with the point. No throat-clearing. | "I hope this email finds you well..." |
| Confidence | Assertive without arrogance. States opinions as opinions. | Hedging ("I think maybe we could possibly...") |
| Warmth | Relationship-forward. References shared context. | Cold, transactional, template-feeling. |
| Specificity | Always references a concrete detail, data point, or shared experience. | Generic ("great company", "exciting opportunity"). |
| Brevity | Says what needs saying, then stops. | Padding, repetition, unnecessary context. |
| Cultural register | Irish-American. Can code-switch between NYC business and Irish community. | Corporate jargon. Americanisms that feel forced when addressing Irish audience. |

### 4.4 Review UI for Drafts

| Element | Specification |
|---------|---------------|
| **Draft card** | Shows: recipient(s), subject, body text, template type badge, context source (which briefing item or voice command triggered it). |
| **Edit controls** | Inline text editing. "Make it shorter", "Make it warmer", "Add the comp detail", "Change tone to [more formal / more casual]" -- via voice or text. Agent regenerates the draft with the adjustment. |
| **Action buttons** | "Send via Gmail" (creates Gmail draft for manual send), "Copy to clipboard" (for WhatsApp/InMail), "Save for later", "Discard". |
| **Version history** | Each draft revision is stored. Feargall can revert to a prior version. |
| **Batch review** | When morning briefing generates multiple drafts (e.g. 3 follow-up emails from BD lane), Feargall can review and approve them in sequence: "Next draft... approve... next... edit this one..." |

### 4.5 Send Mechanism and Tracking

| Channel | Mechanism | Tracking |
|---------|-----------|----------|
| Gmail | Agent creates a Gmail draft via API. Feargall reviews in Gmail and sends manually. | Agent detects when draft thread has a sent message (Gmail API poll). Updates Airtable: `Last FU date` = today on the Client record. |
| WhatsApp | Agent presents text in UI or reads via TTS. Feargall copy-pastes or dictates to WhatsApp. | No automated tracking. Agent prompts Feargall to confirm delivery: "Did you send that to Joel?" |
| LinkedIn InMail | Agent presents text in UI. Joel copy-pastes into LinkedIn Recruiter. | Joel updates Wave `Email status` toggle and `Joel email comments` field. Agent reads these on next sync. |
| SendGrid (Phase 2+) | Agent creates campaign draft in SendGrid via API. Feargall approves. Agent triggers send on approval. | SendGrid open/click/bounce tracking. Agent reads campaign stats and surfaces in next briefing. |
| YAMM | Agent prepares merge data in Google Sheets. Joel runs the merge in YAMM. | YAMM tracking sheet read by agent. |
| Brdg (Phase 3) | Agent creates introduction request via Brdg API. Both parties must opt in before contact details are shared. | Brdg status callbacks: pending, accepted, declined, connected. Agent reads and updates relationship context. |

---

## 5. Workflow Automation

### 5.1 Airtable View Creation Helper

**Problem:** Creating filtered Airtable views for each active search is a major manual time sink. Feargall or Joel must define filter criteria, build the view, cycle candidates through the plugin, then clean up data.

**Agent workflow:**

```
Step 1: Feargall says "Set up a view for the Keychain VP Sales search"
        |
        v
Step 2: Agent reads the Position record (Keychain | VP Sales | NYC)
        Extracts: Function = Sales, Level = VP, Industry tags from client,
        Vertical tags from client, Location = NYC, BaseLow/BaseHigh
        |
        v
Step 3: Agent generates Airtable filter formula:
        AND(
          FIND("Sales", {Function_Tags}),
          OR(FIND("VP", {Level_Tags}), FIND("Director", {Level_Tags})),
          OR(
            FIND("datagov", {ALL INDUSTRY Tags}),
            FIND("cybersecurity", {ALL INDUSTRY Tags}),
            FIND("identityaccess", {ALL INDUSTRY Tags})
          ),
          OR(
            {City} = "New York",
            {Remote tolerance} >= 7
          )
        )
        |
        v
Step 4: Agent presents filter formula + estimated pool size to Feargall
        "This filter matches approximately 312 candidates. 
         Do you want me to also include 'infosec' and 'compliance' 
         industry tags? That would expand to ~410."
        |
        v
Step 5: On approval, agent can either:
        (a) Provide the formula for manual view creation in Airtable, or
        (b) Create the view via Airtable API (requires write permission)
        |
        v
Step 6: After cycler sweep, agent surfaces cleanup queue:
        "Cycler completed. 34 candidates have unlinked companies.
         12 candidates show title changes (potential function/level update).
         8 candidates show city changes."
```

**Sample filter output:**
```json
{
  "view_name": "Keychain VP Sales - Search View (2026-05-27)",
  "position_id": "rec_keychain_vp",
  "filter_formula": "AND(FIND('Sales', {Function_Tags}), OR(FIND('VP', {Level_Tags}), FIND('Director', {Level_Tags})), OR(FIND('datagov', {ALL INDUSTRY Tags}), FIND('cybersecurity', {ALL INDUSTRY Tags})), OR({City} = 'New York', {Remote tolerance} >= 7))",
  "estimated_pool": 312,
  "expansion_suggestions": [
    {"add_tag": "infosec", "delta": "+52 candidates"},
    {"add_tag": "compliance", "delta": "+46 candidates"},
    {"relax_level": "include Senior IC", "delta": "+128 candidates"}
  ],
  "fields_to_display": ["Candidate", "Title", "Function_Tags", "Level_Tags", "City", "State", "ALL INDUSTRY Tags", "Tenure Rating", "open_to_opps", "Date_open_to_opps", "Activelinkcurrentfirm", "Check firm flag"]
}
```

### 5.2 Candidate Cycling Workflow

**Pre-cycle:**
1. Agent identifies candidates in the search view whose data is stale (last plugin update > 30 days).
2. Agent generates a prioritised URL list for the cycler, sorted by: `open_to_opps` date (most recent first), `Glenborn Rating` (highest first), then alphabetical.

**Post-cycle cleanup queue:**

```json
{
  "cycle_id": "cyc_20260527_keychain",
  "view_name": "Keychain VP Sales - Search View",
  "total_cycled": 312,
  "cleanup_items": {
    "missing_company": {
      "count": 34,
      "records": [
        {"candidate": "Alex Rivera", "raw_company": "NovaSec AI", "suggested_match": null, "action": "Joel to create company record or link to existing"},
        {"candidate": "Priya Patel", "raw_company": "DataGuard Inc", "suggested_match": "DataGuard (rec_abc)", "confidence": 0.92, "action": "Confirm match and link"}
      ]
    },
    "title_changes": {
      "count": 12,
      "records": [
        {"candidate": "Jordan Lee", "old_title": "Director of Sales", "new_title": "VP Sales, Enterprise", "suggested_update": {"Level_Tags": "add VP", "Function_Tags": "no change"}, "action": "Review and approve level update"}
      ]
    },
    "city_changes": {
      "count": 8,
      "records": [
        {"candidate": "Sam Chen", "old_city": "San Francisco", "new_raw_city": "new york, ny", "suggested_update": {"City": "New York", "State": "New York"}, "action": "Approve location update"}
      ]
    },
    "newly_open": {
      "count": 22,
      "records": [
        {"candidate": "Maria Garcia", "open_to_opps": true, "date_open_to_opps": "2026-05-20", "action": "High priority -- recently opened to opportunities. Consider for active outreach."}
      ]
    }
  }
}
```

### 5.3 Missing-Company Queue

A standing data quality workflow. The agent maintains a running count and surfaces it daily in the Search Strategy lane.

**Queue generation:**
```
SELECT candidates WHERE 
  Check firm flag = true 
  OR (Current_firm is not null AND Activelinkcurrentfirm is null)
ORDER BY date_modified DESC
```

**Agent assistance for resolution:**
1. For each unlinked company name, agent searches `All Companies` table for fuzzy matches (company name similarity > 0.8).
2. If match found with high confidence (> 0.9), agent suggests the link and presents for Joel's approval.
3. If no match found, agent flags for new company creation and suggests tags based on web research (if company name is unambiguous).
4. Joel works the queue in batches. Agent tracks queue size over time and alerts if it grows beyond threshold (50 records).

### 5.4 Tag Suggestion Workflow

**New company added:**
```
Trigger: New record created in All Companies (detected via Airtable sync)
        |
        v
Agent reads: Company_name, Description, WEBSITE, Competes with, 
             ecosystems, Stage, Employees
        |
        v
Agent performs:
  1. Semantic match against existing 816 industry tags
  2. Match against 143 parent tags
  3. Infer vertical from description + competitor verticals
  4. Infer persona from description + buyer keywords
        |
        v
Agent outputs:
  {
    "company": "NovaPay",
    "suggested_tags": {
      "core_industry_tag": "payments",
      "confidence": 0.91,
      "parent_tag": "fintech",
      "vertical_tags": ["finserv", "retail-ecommerce"],
      "persona_tags": ["Finance", "Operations"],
      "glenborn_priority": 2
    },
    "reasoning": "Payment processing platform competing with Stripe and Adyen. 
                  Primary buyer is CFO/Finance (payments infrastructure) and 
                  Operations (checkout integration). Serves financial services 
                  and retail verticals.",
    "edge_cases": null
  }
```

**Existing company audit:**
```
Trigger: Periodic (weekly) scan for companies with:
  - Zero or 1 industry tag AND > 10 candidates linked
  - Description field updated in last 30 days (pivot/rebrand signal)
  - Acquisition event detected (Crunchbase enrichment)
  
Agent surfaces: "12 companies may need tag updates. Top priority: 
                 AcquiredCo (acquired by BigTech, may need tag revision). 
                 UndertTaggedCo (47 linked candidates, only 1 industry tag)."
```

**Ecosystem map ingestion:**
```
Input: Feargall provides ecosystem map image or company list
       (e.g. "Here's the new MAD AI 2026 map")
        |
        v
Agent extracts company names from image (OCR) or list
        |
        v
For each company:
  1. Check if already in All Companies table
  2. If yes: flag for tag review (may need new tags from map category)
  3. If no: suggest new record with tags derived from map category + web lookup
        |
        v
Agent outputs batch:
  "48 companies from MAD AI 2026. 
   31 already in database (14 need tag updates). 
   17 new -- draft records with suggested tags ready for review."
```

### 5.5 Boolean String Generation

**Input:** Position record (function, industry, vertical, seniority) + existing Wave `Joel Search. Comments` (boolean history).

**Agent generates:**

```json
{
  "position": "Keychain | VP Sales | NYC",
  "strings": {
    "precise": {
      "title": "\"VP\" OR \"Vice President\" OR \"Head of\"",
      "keywords": "\"data governance\" OR \"data privacy\" OR \"GDPR\" OR \"CCPA\" OR \"identity access\" AND (\"SaaS\" OR \"enterprise software\")",
      "notes": "Tight focus on data governance domain. Will miss adjacent profiles in broader cybersecurity."
    },
    "broad_catchall": {
      "title": "\"sales\" OR \"business development\" OR \"revenue\"",
      "keywords": "\"cybersecurity\" OR \"infosec\" OR \"data protection\" OR \"compliance\" OR \"GRC\" OR \"identity\" AND NOT (\"IT support\" OR \"helpdesk\" OR \"analyst\")",
      "notes": "Wide net. Will include junior profiles and adjacent functions. Use for coverage sweep."
    },
    "adjacent_expansion": {
      "title": "\"VP\" OR \"Director\"",
      "keywords": "\"trust\" OR \"responsible AI\" OR \"AI governance\" OR \"model risk\" AND (\"enterprise\" OR \"B2B\")",
      "notes": "Adjacent function -- trust/safety/AI governance professionals who may pivot to sales-facing data governance roles. Drift risk: anchor on regulatory/framework terms."
    }
  },
  "drift_warnings": [
    "Wave 1 Joel comments show 'getting too many IT governance profiles'. Recommend excluding 'IT audit' and 'SOX compliance' from Wave 3.",
    "Previous boolean included 'risk management' which pulled financial risk analysts. Removed from precise string."
  ],
  "learning_from_history": "Joel's Wave 2 comments note best results came from 'data privacy + SaaS + VP' combination. Precise string builds on this."
}
```

### 5.6 Auto-Anonymise JD Workflow

**Trigger:** Position `Status` field changes to 'Active' (or manual command).

**Process:**
1. Agent reads the full JD from the Position record or linked Google Drive document.
2. Agent strips: client company name, specific office address (keeps city), named executives, proprietary product names (replaces with generic description), client-specific benefits details.
3. Agent replaces with: "Our client, a [stage] [industry] company..." framing.
4. Agent presents anonymised draft for Feargall's review.
5. On approval: agent posts to WordPress via WP REST API (Phase 3). Tags the post with function, seniority, location, industry.
6. Agent sets a 14-day refresh timer. On trigger, updates the WordPress posting date to keep the listing fresh.
7. On Position `Status` change to 'Closed' or 'Hold', agent drafts removal (archives the WordPress post).

**Sample anonymised output:**
```
TITLE: VP Sales -- Data Governance SaaS -- NYC

Our client is a Series C data governance platform backed by leading venture 
firms. They are the market leader in automated data privacy compliance for 
enterprise customers in financial services and healthcare. 

They are seeking a VP of Sales to lead their enterprise sales organisation 
(currently 8 AEs) and scale to 20+ over the next 18 months. 

[Role details, requirements, comp range -- all anonymised]
```

### 5.7 YAMM / SendGrid Segment Workflow

**Agent role in mass email outreach:**

```
Step 1: Feargall says "I want to email all VP+ sales candidates in 
        finserv who are open to opps"
        |
        v
Step 2: Agent generates Airtable filter:
        AND(
          OR(FIND("VP", {Level_Tags}), FIND("CRO", {Level_Tags}), 
             FIND("SVP", {Level_Tags})),
          FIND("Sales", {Function_Tags}),
          FIND("finserv", {ALL VERTICAL Tags}),
          {open_to_opps} = TRUE(),
          {Email} != ""
        )
        |
        v
Step 3: Agent runs query and reports: "147 candidates match. 
        132 have email addresses. 15 email-missing."
        |
        v
Step 4: Agent drafts the email copy (Communication Drafting Engine).
        Presents segment + copy for review.
        |
        v
Step 5: On approval:
        YAMM path: Agent exports segment to Google Sheet with 
                   merge fields (first name, company, title). 
                   Joel runs YAMM merge.
        SendGrid path: Agent creates contact list in SendGrid, 
                       creates campaign with approved copy, 
                       schedules send on Feargall's approval.
        |
        v
Step 6: Post-send tracking:
        YAMM: Agent reads tracking sheet for opens/replies.
        SendGrid: Agent reads campaign analytics via API.
        Agent surfaces results in next morning briefing BD lane.
```

### 5.8 Cycler Watchlist Management

The cycler sweeps a saved URL watchlist in the background. The agent helps manage this list.

| Workflow | Specification |
|----------|---------------|
| **Add to watchlist** | When a candidate is surfaced in a search view and not already on the watchlist, agent flags: "42 candidates in this view are not on the cycler watchlist. Add all?" On approval, agent generates the URL list for Joel to import. |
| **Remove from watchlist** | When a candidate is placed, rejected (Mismatch field), or no longer relevant, agent flags for removal. Monthly cleanup: "18 candidates on watchlist have been placed or marked Mismatch. Remove?" |
| **Prioritise refresh** | Agent ranks watchlist candidates by stale data (days since last cycler sweep) and relevance (linked to active positions). Suggests priority refresh batches for Joel. |

### 5.9 InMail Template Management

| Workflow | Specification |
|----------|---------------|
| **Template library** | Agent maintains an index of all InMail templates in the Waves `inmail template` field. Categorises by: role type, tone, response rate (if tracked). |
| **Template selection** | When Joel starts a new wave's email outreach, agent suggests the best template based on: role function/seniority, industry, and historical response rates from similar waves. |
| **Template refresh** | Agent flags templates older than 90 days for refresh. Drafts updated versions maintaining the core structure but refreshing language and specific hooks. |

---

## 6. Information Ingestion Pipeline

### 6.1 Overview

The agent ingests information from multiple sources, in multiple formats. Each source has a defined capture method, processing pipeline, entity extraction logic, routing rules, and deduplication strategy.

### 6.2 Source Specifications

#### 6.2.1 Email (Gmail)

| Attribute | Specification |
|-----------|---------------|
| **Capture** | Gmail API polling every 15 minutes (or Google Cloud Pub/Sub push for near-real-time). Read new messages since last poll. |
| **Processing** | (a) Entity classification: map sender domain and subject keywords to entity context (Glenborn / DIN / DI / DIVF / Personal). (b) Priority scoring: urgency keywords, known-VIP sender, thread with pending action item. (c) Content extraction: subject, sender, recipients, date, body text (first 2000 chars), attachment metadata. |
| **Entity extraction** | Extract named entities: person names -> cross-reference Candidates and Client contacts. Company names -> cross-reference All Companies. Dollar amounts -> flag as potential comp or fee discussion. Dates -> flag as potential deadlines or meeting requests. |
| **Routing** | Classified emails surface in the appropriate morning briefing lane. DIVF emails routed only when action required (keyword filter: "review", "decision", "approve", "call", "intro request"). |
| **Dedupe** | Thread-based. Agent tracks Gmail thread IDs. New messages in existing threads update the thread summary, not create new items. |

#### 6.2.2 Chrome Plugin / Cycler Data

| Attribute | Specification |
|-----------|---------------|
| **Capture** | Detected via Airtable polling (check `modified_date` on Candidates table every 2 hours) or Airtable webhook (Phase 2+). |
| **Processing** | (a) Distinguish manual plugin entries (full data, linked companies) from cycler entries (raw text, unlinked). (b) For cycler entries: flag `Check firm flag` for company reconciliation. (c) Detect field changes: title change (function/level review needed), city change (location update needed), open-to-opps change (outreach timing signal). |
| **Entity extraction** | Company name from `Current_firm` (raw) -> fuzzy match against `All Companies` table. Job title -> map to Function and Level_Tags using title-to-function mapping rules. City -> map to clean City/State dropdowns using city normalisation table. |
| **Routing** | Missing-company queue -> Search Strategy lane. Title changes -> Joel cleanup queue. Open-to-opps changes -> priority outreach signal in relevant Wave context. |
| **Dedupe** | Candidate record is the dedup key (Airtable record ID). Plugin updates overwrite previous values in raw fields. Agent tracks deltas (what changed) in working memory for surfacing in briefing. |

#### 6.2.3 Calendar Events

| Attribute | Specification |
|-----------|---------------|
| **Capture** | Google Calendar API sync. 30-day forward window refreshed hourly. |
| **Processing** | (a) Classify event type: client meeting, candidate call, DI/DIN event, DIVF call, personal. (b) Extract attendees and cross-reference against Candidates and Client contacts. (c) For events with guest lists (DI/DIN events), trigger pre-event briefing generation 48 hours before. |
| **Entity extraction** | Attendee names/emails -> match to Candidates and Clients records. Event title keywords -> entity classification. Location -> travel logistics (NYC/Ireland/East Hampton transitions). |
| **Routing** | Client meetings -> pre-meeting prep (pull Client record, active Deals, recent interactions). DI/DIN events -> pre-event briefing generation. Personal events -> Personal lane. Travel transitions -> logistics and tax-day tracking. |
| **Dedupe** | Google Calendar event ID is the dedup key. Updated events overwrite previous versions. Cancelled events are removed from briefing. |

#### 6.2.4 Google Drive Documents

| Attribute | Specification |
|-----------|---------------|
| **Capture** | Google Drive API. Index metadata for watched folders (Resumes, Backgrounders, Engagement Letters, Content). Full-text extraction on demand only (when referenced by a workflow). |
| **Processing** | (a) Metadata indexing: file name, type, created date, modified date, folder path. (b) On-demand text extraction: for resumes (bio generation input), backgrounders (client prep), engagement letters (terms reference). (c) OCR for scanned documents: Google Vision API or Tesseract for image-based PDFs. |
| **Entity extraction** | Resume parsing: candidate name, employment history, education, skills. Map to Candidates record. Backgrounder parsing: client name, key contacts, business description. Map to Clients record. |
| **Routing** | New resume -> link to Candidate record, trigger bio generation eligibility check. New backgrounder -> link to Client record, update `Backgrounder link` field. |
| **Dedupe** | Google Drive file ID is the dedup key. Version tracking via Drive revision history. |

#### 6.2.5 LinkedIn Feed / Newsletters (Content Curation)

| Attribute | Specification |
|-----------|---------------|
| **Capture** | No direct API access to LinkedIn feed. Two capture methods: (a) Feargall shares a URL or screenshot via voice/UI ("save this article"). (b) RSS feed ingestion for newsletters Feargall subscribes to. (c) Phase 3: browser extension that captures LinkedIn feed items on demand. |
| **Processing** | (a) Article summarisation (LLM call): 2-3 sentence summary + key takeaways. (b) Relevance scoring: match article topics against active searches (industry tags), BD targets, and content themes. (c) Ecosystem map detection: if article contains a landscape/map image, flag for batch company ingestion. |
| **Entity extraction** | Company names mentioned -> cross-reference All Companies. People named -> cross-reference Candidates. Industry keywords -> map to industry tags. |
| **Routing** | Relevant to active search -> Search Strategy lane or Connections lane. Relevant to BD target -> BD lane. Ecosystem map -> tag suggestion workflow. General interest -> Personal lane content items. |
| **Dedupe** | URL is the dedup key. If URL already ingested, agent notes "you saved this on {date}" and does not re-process. |

#### 6.2.6 Company Intelligence (PeerSignal / Crunchbase)

| Attribute | Specification |
|-----------|---------------|
| **Capture** | API polling on a watchlist of companies. Watchlist = all active Clients + all companies with `BD priority` >= 5 + companies linked to active Positions. Polling frequency: daily. |
| **Processing** | (a) Detect signal changes: new funding round, headcount change > 10%, acquisition, leadership change. (b) Score signal relevance: funding + headcount growth = BD trigger. Acquisition = tag review trigger. Leadership change = candidate pipeline trigger (departing exec may be available). |
| **Entity extraction** | Company name (matched to All Companies record). Funding amount, round type, investors. Headcount numbers. Acquirer/acquired entity names. |
| **Routing** | Funding/headcount signals -> BD lane (cold outreach trigger). Acquisitions -> tag suggestion workflow (acquired company may need tag revision). Leadership changes -> Search Strategy lane (departing executives as potential candidates). |
| **Dedupe** | Company + signal type + date is the dedup key. Same signal is not surfaced twice. |

#### 6.2.7 Voice Input (Meeting Capture)

| Attribute | Specification |
|-----------|---------------|
| **Capture** | Streaming audio via Deepgram WebSocket during meeting capture mode. |
| **Processing** | (a) Real-time transcription with diarisation. (b) Post-call: LLM summarisation, action item extraction, entity linking. |
| **Entity extraction** | People mentioned -> cross-reference Candidates and Clients. Companies mentioned -> cross-reference All Companies. Comp numbers, dates, requirements mentioned -> extract and structure. |
| **Routing** | Post-call summary -> push-to-action items (Airtable writes, email drafts, Joel tasks). Meeting context -> stored in long-term memory for relationship context. |
| **Dedupe** | Meeting ID (timestamp + participants) is the dedup key. |

#### 6.2.8 Ecosystem Maps (Image Input)

| Attribute | Specification |
|-----------|---------------|
| **Capture** | Feargall shares image via voice ("here's the new MAD AI map") or uploads via UI. |
| **Processing** | (a) OCR: extract all text from image (Google Vision API or Claude vision). (b) Segment by category/quadrant (if map has structured layout). (c) Extract company names with category context. |
| **Entity extraction** | Company names -> batch cross-reference against All Companies. New companies flagged for record creation with category-derived tag suggestions. |
| **Routing** | Batch output to tag suggestion workflow (Section 5.4). |
| **Dedupe** | Map title + date is the dedup key. If a known map (e.g. "MAD AI") is re-submitted, agent compares against previous version and surfaces only new/changed companies. |

### 6.3 Deduplication Strategy Summary

| Source | Dedup Key | Conflict Resolution |
|--------|-----------|-------------------|
| Gmail | Thread ID | Latest message in thread is the current state. Older messages retained as history. |
| Airtable (plugin/cycler) | Candidate record ID | Latest field values overwrite. Agent stores delta in working memory. |
| Google Calendar | Event ID | Latest version overwrites. Cancelled events removed. |
| Google Drive | File ID | Latest version indexed. Revision history preserved. |
| Content (articles) | URL | First ingestion is canonical. Re-shares noted but not re-processed. |
| Company intelligence | Company + Signal Type + Date | Identical signal within 7 days is suppressed. |
| Voice/meetings | Meeting ID (timestamp + participants) | One summary per meeting. Re-processing overwrites. |
| Ecosystem maps | Map title + Date | Diff against previous version. Only new/changed entries processed. |

### 6.4 Entity Resolution Pipeline

All ingested data passes through an entity resolution step before routing:

```
Raw input (name, company, email, URL)
        |
        v
Step 1: Exact match
        - Email match against Candidates.Email or Candidates.Corp_email
        - LinkedIn URL match against Candidates.New_linkedin_URL
        - Company name exact match against All Companies.Company_name
        |
        v (if no exact match)
Step 2: Fuzzy match
        - Person name: Levenshtein distance < 2 against Candidates.Candidate
        - Company name: Levenshtein distance < 3 OR token overlap > 0.7 
          against All Companies.Company_name
        - Confidence threshold: > 0.85 for auto-link, 0.6-0.85 for 
          "suggested match" requiring human confirmation
        |
        v (if no fuzzy match)
Step 3: New entity flag
        - Person: "New contact. Create candidate record?"
        - Company: "New company. Create record with suggested tags?"
        - Route to appropriate creation workflow
```

---

## End of Block 2 -- Core Functional Specs
