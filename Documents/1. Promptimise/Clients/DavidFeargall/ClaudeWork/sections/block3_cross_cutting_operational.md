# Block 3 -- Cross-Cutting & Operational

Personal Agent / Digital Twin for Feargall Kenny
Builder-Ready Technical Specification
Version 1.0 | May 2026 | CONFIDENTIAL

---

## 1. Content Engine Full Spec

### 1.1 Overview

The content engine supports two streams: original content derived from Feargall's intellectual property, and curated third-party content that feeds relationship-building, BD conversations, and database enrichment. Both streams are integrated into the morning briefing and the communication drafting engine.

### 1.2 Original Content -- Article Library

**Source material:** 30+ LinkedIn articles authored by Feargall. Topics span SaaS sales recruiting, career advice, US market entry for European firms, job search methodology, and sales management.

**Ingestion:**

| Attribute | Specification |
|-----------|---------------|
| **Input format** | Google Drive folder containing article files (PDF, DOCX, or plain text). Alternatively, LinkedIn article URLs for scraping. |
| **Processing on ingest** | For each article: (a) Extract full text. (b) LLM generates a structured summary: title, 3-5 key themes, target audience (candidates / clients / European firms / general), primary matching mode alignment (Mode 1-6). (c) Extract quotable passages (sentences with specific data points, frameworks, or strong opinions). (d) Tag with industry tags, function tags, and vertical tags from the taxonomy where applicable. |
| **Storage** | Article metadata + summary stored in long-term memory (vector store). Full text indexed for semantic retrieval. Each article assigned a stable `article_id`. |
| **Batch rule** | When multiple articles are submitted together (e.g. "here are 15 articles"), the agent ingests all before generating any output. It does not respond per-article. Acknowledgement message: "Received {n} articles. Processing full batch. I'll have output ready when all are indexed." Output is delivered as a single batch payload after all articles are processed. |

**Video topic generation:**

For each article, the agent generates 2 short-form video topic ideas (target: 60+ topics from the full 30-article library).

```json
{
  "article_id": "art_017",
  "article_title": "Why European SaaS Companies Fail Their First US Hire",
  "video_topics": [
    {
      "topic_id": "vid_017a",
      "title": "The Player-Coach Trap: Why Your First US Hire Should NOT Be a VP",
      "hook": "European founders keep hiring VPs who can't sell. Here's the fix.",
      "talking_points": [
        "Player-coach vs VP: the seniority mistake European firms make",
        "Comp benchmark: $250-315k OTE for the right first hire",
        "The 6-month test: what pipeline should look like before you hire a team lead"
      ],
      "target_audience": "European SaaS founders, Enterprise Ireland cohort",
      "mode_alignment": "Mode 4 -- GTM Advisory",
      "estimated_duration_seconds": 90,
      "source_passages": ["art_017:para_4", "art_017:para_7"]
    },
    {
      "topic_id": "vid_017b",
      "title": "Funnel First, Hire Second: The Rule Every European Firm Breaks",
      "hook": "Stop hiring in the US before you have pipeline. Do this instead.",
      "talking_points": [
        "Fractional sellers and US SDR firms as pipeline proof",
        "Land 2-3 US clients before making a full-time hire",
        "Trade shows as the fastest path to US revenue signal"
      ],
      "target_audience": "European SaaS founders, VCs backing European portfolio companies",
      "mode_alignment": "Mode 4 -- GTM Advisory",
      "estimated_duration_seconds": 75,
      "source_passages": ["art_017:para_2", "art_017:para_9"]
    }
  ]
}
```

**Batch output format:** When the full library is processed, the agent delivers a master index:

```json
{
  "library_summary": {
    "total_articles": 32,
    "total_video_topics": 64,
    "theme_distribution": {
      "us_market_entry": 12,
      "sales_recruiting": 18,
      "career_advice": 14,
      "job_search_methodology": 8,
      "sales_management": 6,
      "other": 6
    },
    "mode_alignment_distribution": {
      "mode_1_recruiting_match": 18,
      "mode_2_career_advisory": 14,
      "mode_3_glenborn_bd": 8,
      "mode_4_gtm_advisory": 12,
      "mode_5_din_affinity": 4,
      "mode_6_personal_event": 8
    }
  },
  "articles": [ "...full array of article objects with video topics..." ]
}
```

### 1.3 Enterprise Ireland Advisory Memos

Feargall presents "Scaling US GTM Teams" to Enterprise Ireland cohorts. Before each session, the agent generates a customised pre-session advisory memo for the attending firms.

**Trigger:** Calendar event tagged "Enterprise Ireland" or voice command: "Prep the EI memo for {company_name}."

**Input context:**
- Company profile (if available in All Companies or provided by Feargall): industry, vertical, stage, funding, team size, current US presence.
- If no profile available: Feargall provides a brief verbal description; agent structures it.
- Mode 4 IP framework (US GTM Hiring Guide, Enterprise Ireland deck).
- Comp benchmarks (2026): IC 3-5 yrs $140-220k OTE; Senior IC $200-260k; Player Coach $250-315k; VP $400-450k; CRO $450-500k. Add 15% fully loaded.

**Memo structure:**

```
ENTERPRISE IRELAND -- PRE-SESSION ADVISORY MEMO
Company: {company_name}
Prepared: {date}
Session: Scaling US GTM Teams | {session_date}
----------------------------------------------------

1. COMPANY SNAPSHOT
   Industry: {industry} | Vertical: {vertical} | Stage: {stage}
   Funding: {last_round} ({amount}) | Employees: {count}
   Current US presence: {description_or_none}

2. US READINESS ASSESSMENT
   [ ] Localised website and materials
   [ ] US customer references (min 2-3)
   [ ] Competitive positioning vs US incumbents
   [ ] Legal entity / EIN established
   [ ] PEO or payroll provider identified
   [ ] Immigration pathway assessed (if relocating founders)

3. GTM MODEL RECOMMENDATION
   Recommended model: {PLG / Enterprise / Hybrid}
   Rationale: {based on vertical, ACV, sales motion}

4. LOCATION RECOMMENDATION
   Recommended city: {city}
   Rationale: {vertical-to-city mapping}
   Alternatives: {list}

5. FIRST HIRE PROFILE
   Role: Player-Coach (default) / {alternative if justified}
   Comp range: {range from benchmarks}
   Equity: {range from benchmarks}
   Timeline: Hire after {pipeline_milestone}

6. SCALING TIMELINE
   Months 1-6: AE 1 (player-coach)
   Month 12: Scale to 3 AEs
   Month 18: Scale to 6 AEs
   Year 2+: 20+ AEs, consider VP/CRO hire

7. FUNNEL-FIRST ACTIONS
   - {specific recommendations based on company profile}

8. MONETISATION FLAG
   Entry point: {Paying Glenborn client / DI-DIN firm / EI referral}
   Conversion recommendation: {if free consult, recommend paid follow-up}
```

**Post-session:** Agent prompts follow-up within 7 days. If the attending firm is not a paying Glenborn client, agent flags the monetisation opportunity in the DIN/DI/DIVF briefing lane: "EI consult with {company_name} completed. Free session. Estimated commercial value: {estimate}. Recommend converting to paid engagement."

### 1.4 CFO/COO Summit Tracker

The CFO/COO Summit is an annual event for COOs, CFOs, and CTOs at private market firms. The agent tracks all workstreams.

**Data model:**

```json
{
  "summit": {
    "summit_id": "cfo_coo_2026",
    "date": "2026-TBD",
    "venue": "confirmed (in-kind sponsor)",
    "status": "planning",
    "workstreams": {
      "sponsors": {
        "pipeline": [
          {
            "sponsor_name": "Legacy Sponsor A",
            "status": "re-engagement_pending",
            "last_contact": "2026-04-15",
            "next_action": "Send re-engagement email",
            "next_action_due": "2026-05-29",
            "tier": "gold",
            "contact_name": "Jane Smith",
            "contact_email": "jane@sponsor.com",
            "notes": "Sponsored in 2025. Verbal interest in renewing."
          }
        ],
        "total_target": 8,
        "confirmed": 1,
        "pipeline_count": 4,
        "cold_list_count": 3
      },
      "speakers": {
        "pipeline": [
          {
            "speaker_name": "TBD",
            "topic": "TBD",
            "status": "not_started",
            "source": "TBD"
          }
        ],
        "total_slots": 6,
        "confirmed": 0,
        "outreach_started": 0
      },
      "attendees": {
        "save_the_date_list": {
          "status": "draft_ready",
          "count": 0,
          "source": "Candidates table: CFO event field + manual additions",
          "send_date": null
        },
        "rsvp_count": 0,
        "target_attendance": 80
      },
      "event_structure": {
        "status": "drafted",
        "sessions": [],
        "session_matching_ready": false
      }
    }
  }
}
```

**Morning briefing integration:** Summit items surface in the DIN/DI/DIVF lane when actions are due.

| Trigger | Briefing Item |
|---------|---------------|
| Sponsor follow-up date <= today | `[CFO Summit] Re-engage {sponsor_name}. Last contact: {date}. Action: draft re-engagement email.` |
| Speaker outreach not started AND event < 90 days out | `[CFO Summit] Speaker slots unfilled ({n} of {total}). Begin outreach.` |
| Save-the-date not sent AND event < 120 days out | `[CFO Summit] Save-the-date list ({count} contacts) ready but not sent. Action: review and approve send.` |
| Session matching needed AND event < 60 days out | `[CFO Summit] RSVP list has {n} attendees. Session matching not started. Run matching algorithm.` |

**Session matching:** Uses Mode 1 variables (Function, Seniority, Industry, Vertical) to assign attendees to breakout sessions. Output format mirrors the event matching logic from BRD Section 5.

### 1.5 Content Curation Pipeline

**Source monitoring:**

| Source | Capture Method | Frequency | Relevance Scoring |
|--------|---------------|-----------|-------------------|
| LinkedIn feed | Feargall shares URL or screenshot. Phase 3: browser extension auto-capture. | On-demand (manual share) or daily (extension batch). | Match article topics against: active search industry tags, BD target companies, content themes from article library. Score 0-10. |
| Newsletters | RSS feed ingestion for subscribed newsletters. List maintained in agent config. | On new issue (RSS poll every 4 hours). | Same scoring as LinkedIn. Additional weight for newsletters Feargall has historically engaged with (tracked in long-term memory). |
| Ecosystem maps | Feargall shares image or URL. | On-demand. | Always high relevance (triggers batch company ingestion). Scored separately via tag suggestion workflow. |
| Industry reports | Shared via Google Drive or email attachment. | On detection in watched Drive folder or email attachment keyword match ("report", "landscape", "market map"). | Scored by industry tag overlap with active searches and BD targets. |

**Curation output per item:**

```json
{
  "content_id": "cur_20260527_003",
  "source": "newsletter",
  "source_name": "SaaStr Weekly",
  "title": "The New Enterprise Playbook for European Startups",
  "url": "https://example.com/article",
  "ingested_at": "2026-05-27T08:15:00-04:00",
  "summary": "Analysis of European SaaS companies that successfully entered the US enterprise market in 2025-2026. Key insight: companies that hired a player-coach before a VP had 2.3x faster time-to-first-US-deal.",
  "relevance_score": 8.2,
  "relevance_reasons": [
    "Directly relevant to Mode 4 advisory framework",
    "Data point supports player-coach recommendation",
    "Mentions 3 companies in All Companies table (Pleo, Personio, Spendesk)"
  ],
  "entity_matches": [
    {"entity": "Pleo", "table": "All Companies", "record_id": "rec_pleo"},
    {"entity": "Personio", "table": "All Companies", "record_id": "rec_personio"},
    {"entity": "Spendesk", "table": "All Companies", "record_id": "rec_spendesk"}
  ],
  "suggested_actions": [
    {"action": "share_linkedin", "draft": "New data on European SaaS US expansion: player-coach hires show 2.3x faster time-to-first-deal vs VP hires. Validates what we see at Glenborn every day. [link]"},
    {"action": "save_for_ei_memo", "note": "Add data point to Enterprise Ireland deck: 2.3x metric."},
    {"action": "flag_for_bd", "note": "Pleo, Personio, Spendesk mentioned -- check BD pipeline status."}
  ],
  "newsletter_snippet": "This week in SaaStr: hard data on what works for European firms entering the US enterprise market. The player-coach model wins again."
}
```

### 1.6 LinkedIn Copy Drafting

When Feargall approves a content item for LinkedIn sharing, or requests an original post, the agent drafts copy.

**Input sources:**
- Curated article (share with commentary)
- Original article from library (promote existing content)
- Topical observation from Feargall (voice: "I want to post about...")
- Event recap (post-event summary)

**Output specs:**

| Post Type | Length | Structure | Tone Rules |
|-----------|--------|-----------|------------|
| Share with commentary | 50-80 words | Hook line + 1-2 insight sentences + link | Feargall's voice: specific data or experience, not generic endorsement. |
| Original thought post | 100-250 words | Hook (under 12 words) + body (3-5 short paragraphs) + CTA or question | Direct, experience-backed, opinionated. No hedge words. Short paragraphs (1-2 sentences max). Line breaks between paragraphs. |
| Event recap | 80-150 words | 1 highlight + 1 takeaway + thanks/tag | Warm, community-forward, specific about who was there and what mattered. |
| Article promotion | 60-100 words | Hook referencing a specific insight from the article + link | Pull the most provocative or data-backed claim from the article. |

**Anti-patterns (agent must not produce):**
- "I'm excited to share..."
- "Great article by..."
- Hashtag spam (max 3 hashtags, only if genuinely relevant)
- Summary-style hooks (the hook must provoke, not describe)
- Self-congratulatory tone

### 1.7 Newsletter Snippets

When content items are flagged for newsletter use, the agent drafts short newsletter-ready snippets.

**Format:**

```
HEADLINE: {compelling headline, 8-12 words}
SNIPPET: {2-3 sentences. First sentence = the insight or data point. 
          Second sentence = why it matters to the reader. 
          Third sentence (optional) = Feargall's take.}
LINK: {source URL}
TAGS: {1-3 topic tags for newsletter section placement}
```

**Example:**

```
HEADLINE: European SaaS Firms Win When They Hire Sellers, Not Leaders
SNIPPET: New SaaStr data shows European companies that hired a player-coach 
before a VP achieved 2.3x faster time-to-first-US-deal. This matches what 
we see at Glenborn -- the best first US hires carry a bag, not a title. 
If you're planning US expansion, lead with revenue, not org charts.
LINK: https://example.com/article
TAGS: us-market-entry, hiring, saas
```

---

## 2. Notification & Alerting

### 2.1 Overview

Every system-generated alert follows a standardised notification model. Each notification has a defined trigger condition, urgency level, delivery channel, snooze behaviour, and escalation path. Notifications are never sent to external parties -- they are surfaced to Feargall only.

### 2.2 Urgency Levels

| Level | Label | Delivery Timing | Channels | Behaviour |
|-------|-------|-----------------|----------|-----------|
| P1 | **Immediate** | Within 60 seconds of trigger | Push notification (mobile/desktop) + voice interrupt (if session active) + Web UI badge | Interrupts current workflow. Agent announces: "Priority alert: {summary}." Cannot be auto-dismissed. Requires explicit acknowledgement. |
| P2 | **Same-day** | Next briefing cycle OR within 2 hours if mid-day | Morning briefing lane + Web UI badge + push notification (configurable) | Surfaces in briefing. If briefing already delivered, pushed as a supplemental alert. |
| P3 | **Next-briefing** | Next morning briefing | Morning briefing lane only | Standard briefing item. No out-of-cycle notification. |
| P4 | **Weekly digest** | Weekly summary (Friday PM or Monday AM, configurable) | Web UI digest view + optional email summary | Low-urgency items batched into a weekly review. Not in daily briefing unless explicitly requested. |

### 2.3 Notification Catalogue

#### Finance & Pipeline Alerts

| # | Trigger Condition | Urgency | Channel | Snooze Rule | Escalation |
|---|-------------------|---------|---------|-------------|------------|
| F1 | Position `Net forecast` > $150k AND `Close Probability` drops below 30% | P2 | Briefing + push | Snooze 3 days. Re-fires if probability drops further. | If snoozed twice and probability still declining, escalate to P1. |
| F2 | Position `Status` unchanged for 14+ days | P3 | Briefing | Snooze 7 days. Re-fires if still unchanged. | After 28 days, escalate to P2 with suggested action: "Stalled 28 days. Recommend client check-in or position review." |
| F3 | Retainer not paid (`Retainer paid` = false) AND position age > 30 days | P2 | Briefing + push | Snooze 7 days. Re-fires weekly. | After 60 days unpaid, escalate to P1. |
| F4 | Total pipeline `Net forecast` drops > 15% week-over-week | P2 | Briefing | No snooze. Fires once per weekly snapshot. | N/A -- informational. |
| F5 | Deal reaches "Offer" or "Placement" stage | P2 | Briefing + push | No snooze. Fires once per stage change. | N/A -- positive signal. |
| F6 | Position created with `$$ on table` > $200k | P3 | Briefing | No snooze. | N/A -- informational. |

#### Search & Sourcing Alerts

| # | Trigger Condition | Urgency | Channel | Snooze Rule | Escalation |
|---|-------------------|---------|---------|-------------|------------|
| S1 | Wave `Review status` changes to 'Owner TO Start' | P3 | Briefing (Search Strategy lane) | Snooze 2 days. Re-fires if still unreviewed. | After 5 days unreviewed, escalate to P2: "Wave pending your review for 5 days." |
| S2 | Wave `#infolder` > 50 AND linked Deal count = 0 (high pool, zero conversion) | P3 | Briefing | Snooze 7 days. | After 14 days, escalate to P2: "Boolean may need revision." |
| S3 | Missing-company queue exceeds 50 records | P2 | Briefing | Snooze 7 days. Re-fires if queue still above 50. | After 100 records, escalate to P1: "Tag inheritance blocked for {n} candidates." |
| S4 | Candidate `open_to_opps` changes to true AND candidate is linked to an active Wave | P2 | Briefing (Search Strategy lane) | No snooze. Fires once per status change. | N/A -- outreach timing signal. |
| S5 | Cycler sweep completes for a watched view | P3 | Briefing | No snooze. | N/A -- cleanup queue surfaced. |
| S6 | Joel updates Wave toggles (any of the 3 toggles change) | P3 | Briefing | No snooze. | N/A -- workflow state change. |

#### BD & Client Alerts

| # | Trigger Condition | Urgency | Channel | Snooze Rule | Escalation |
|---|-------------------|---------|---------|-------------|------------|
| B1 | Client `Next FU date` <= today | P2 | Briefing (BD lane) | Snooze 1 day (moves to tomorrow). Max 3 snoozes, then P1. | After 3 snoozes (3 days overdue), escalate to P1: "Follow-up with {client} is {n} days overdue." |
| B2 | Client `Last #jobs check` > 14 days | P3 | Briefing | Snooze 7 days. | After 30 days, escalate to P2. |
| B3 | PeerSignal/Crunchbase detects funding event for a company with `Glenborn fit` = positive | P2 | Briefing + push | No snooze. Fires once per funding event. | N/A -- BD trigger. |
| B4 | Company headcount growth > 20% YoY detected for a company in `All Companies` with `BD priority` >= 5 | P3 | Briefing | No snooze. | N/A -- BD signal. |
| B5 | Client with `PriorityBD` >= 8 AND no interaction in 30+ days | P2 | Briefing | Snooze 7 days. | After 60 days no interaction, escalate to P1. |
| B6 | New Position created (any client) | P3 | Briefing | No snooze. | N/A -- pipeline addition. |

#### Connection & Introduction Alerts

| # | Trigger Condition | Urgency | Channel | Snooze Rule | Escalation |
|---|-------------------|---------|---------|-------------|------------|
| C1 | Matching engine produces a connection with score >= 75 | P2 | Briefing (Connections lane) + push | Snooze 3 days. | After 7 days unsurfaced, demote to P4 (weekly digest). |
| C2 | Introduction sent (via Brdg or email) with no response in 7 days | P3 | Briefing | Snooze 7 days. Re-fires once. | After 14 days, archive. |
| C3 | Post-event follow-up window approaching 48 hours | P1 | Push + voice interrupt | No snooze. | Hard deadline -- if 48 hours pass, alert downgrades to P2 with "Follow-up window expired. Send anyway?" |
| C4 | DIN contact receives free advisory estimated > $5k value | P3 | Briefing (DIN/DI/DIVF lane) | Snooze 7 days. | After 3 occurrences for same contact, escalate to P2 with monetisation recommendation. |

#### DIN / DI / DIVF Alerts

| # | Trigger Condition | Urgency | Channel | Snooze Rule | Escalation |
|---|-------------------|---------|---------|-------------|------------|
| D1 | DI event within 14 days, pre-event briefing not generated | P2 | Briefing | Snooze 3 days. | At 7 days out, escalate to P1. |
| D2 | DI event within 48 hours, guest list not received | P1 | Push + briefing | No snooze. | N/A -- hard deadline. |
| D3 | DIVF email requires Feargall's response (keyword match: "review", "decision", "approve", "call", "intro request") | P2 | Briefing (DIN/DI/DIVF lane) | Snooze 2 days. | After 5 days, escalate to P1. |
| D4 | DIN project milestone due (from DIN project tracker) | P2 | Briefing | Snooze 3 days. | After milestone date passes, escalate to P1. |
| D5 | CFO/COO Summit workstream action due (see Section 1.4) | P2 | Briefing | Snooze 3 days. | Escalation thresholds defined per workstream (Section 1.4). |

#### Personal Alerts

| # | Trigger Condition | Urgency | Channel | Snooze Rule | Escalation |
|---|-------------------|---------|---------|-------------|------------|
| P1a | Social follow-up within 48-hour window (post-meeting/event) | P2 | Briefing + push | Snooze 12 hours. Max 2 snoozes. | After 48 hours, downgrade to P3 with note: "Window passed. Still worth sending." |
| P2a | Travel transition detected (NYC -> Ireland, NYC -> East Hampton) within 72 hours | P3 | Briefing (Personal lane) | No snooze. | N/A -- logistics reminder. |
| P3a | Tax day count reaches 150 of 184-day NYC/NYS threshold | P2 | Briefing | No snooze. Fires daily once threshold reached. | At 170 days, escalate to P1. At 180 days, P1 with voice interrupt. |
| P4a | Content item scored >= 8 (high relevance) | P3 | Briefing (Personal lane) | Snooze indefinitely ("save for later"). | N/A. |
| P5a | Calendar conflict detected (double-booking) | P1 | Push + voice interrupt | No snooze. | N/A -- requires immediate resolution. |

### 2.4 Snooze Mechanics

| Behaviour | Specification |
|-----------|---------------|
| **Snooze action** | Feargall says "snooze" or taps snooze button on notification. Agent asks: "Snooze for how long?" Default: per-notification snooze rule (see catalogue). Feargall can override: "Snooze until Friday." |
| **Snooze storage** | Snoozed notifications stored in working memory with `snooze_until` timestamp and `snooze_count`. |
| **Re-fire** | When `snooze_until` is reached, notification re-enters the pipeline with the same urgency level unless the underlying condition has resolved. |
| **Snooze limit** | Per-notification max snooze count (see catalogue). After max snoozes, notification escalates one urgency level. |
| **Dismiss** | Feargall says "dismiss" or taps dismiss. Notification is permanently removed. Agent confirms: "Dismissed. This won't resurface unless the condition changes." If the underlying condition later resolves and re-triggers, it is treated as a new notification. |
| **Bulk snooze** | "Snooze all BD alerts until Monday." Agent snoozes all notifications in the BD category until the specified time. |

### 2.5 Notification Delivery Format

**Push notification (mobile/desktop):**
```
[URGENCY_BADGE] [ENTITY_BADGE]
{one-line summary, max 120 characters}
Tap to expand | Snooze | Dismiss
```

**Voice interrupt:**
```
"Priority alert. {entity context}. {one-sentence summary}. 
 Do you want to act on this now, or should I hold it for your briefing?"
```

**Briefing lane item (standard):**
```
{urgency_badge} {item_type}: {description}
Source: {data_source} | Due: {date_or_urgency}
Action: {recommended_action}
[Approve] [Draft] [Snooze] [Dismiss] [Tell me more]
```

---

## 3. Trust & Autonomy Phased Gating

### 3.1 Overview

The trust model governs what the agent can do without human approval. It starts conservative (Draft mode) and can be escalated to higher autonomy levels on a per-action-category basis as confidence builds. Feargall controls the gating. Rollback is instant. Every action is auditable.

### 3.2 Autonomy Phases

| Phase | Label | Description | Default State (Day 1) |
|-------|-------|-------------|----------------------|
| Phase 0 | **Read-Only** | Agent reads all data sources. Generates no outputs. Used during initial data sync and calibration. | Applied to: nothing (this phase is only for initial setup, lasting hours not days). |
| Phase 1 | **Draft** | Agent generates outputs (briefings, drafts, suggestions) but ALL outputs require Feargall's explicit approval before any downstream action fires. No Airtable writes, no email drafts created in Gmail, no external system changes. Everything is displayed in the agent UI for review. | Applied to: ALL action categories on Day 1. |
| Phase 2 | **Selective Autonomy** | Agent can execute approved action categories without per-instance approval. Feargall pre-approves categories (e.g. "you can update `Last #jobs check` dates without asking me"). Unapproved categories remain at Phase 1. | Graduated per-category based on criteria below. |
| Phase 3 | **Full Delegation** | Agent executes actions autonomously with post-hoc reporting. Feargall reviews a daily log of all autonomous actions. Recall/undo available within a time window. | Not available at launch. Earned per-category over months. |

### 3.3 Action Categories and Phase Progression

Each action category has its own phase, independent of others. Phases are graduated individually.

| Action Category | Day 1 Phase | Phase 2 Criteria | Phase 3 Criteria |
|-----------------|-------------|------------------|------------------|
| **Morning briefing generation** | Phase 2 (autonomous generation from Day 1 -- it is read-only output) | N/A -- already Phase 2. | N/A -- briefing is always a read-only output. |
| **Airtable read (all tables)** | Phase 2 (autonomous from Day 1) | N/A | N/A |
| **Email draft creation (Gmail)** | Phase 1 | 20 drafts reviewed with < 10% rejection rate. 30 days elapsed. | 100 drafts reviewed with < 5% rejection rate. 90 days elapsed. Feargall explicitly promotes. |
| **Airtable write: toggle fields** (Wave review status, email status) | Phase 1 | 15 toggle updates approved with 0% error rate. 14 days elapsed. | 50 toggle updates with 0% error rate. 60 days elapsed. |
| **Airtable write: date fields** (Next FU date, Last #jobs check, Last FU date) | Phase 1 | 15 date updates approved with 0% error rate. 14 days elapsed. | 50 updates with 0% error rate. 60 days elapsed. |
| **Airtable write: text fields** (FK comments, FU notes) | Phase 1 | 20 text updates approved with < 5% revision rate. 30 days elapsed. | 100 updates with < 3% revision rate. 90 days elapsed. |
| **Airtable write: tag fields** (Industry tags, persona tags, vertical tags) | Phase 1 | 30 tag suggestions approved with < 10% rejection rate. 45 days elapsed. | Never Phase 3. Tags are high-consequence -- always require human approval. |
| **Airtable write: create records** | Phase 1 | Never Phase 2. Record creation always requires approval. | Never Phase 3. |
| **Airtable write: delete records** | Phase 1 | Never Phase 2. Never Phase 3. Deletion always requires approval. | Blocked. |
| **WordPress post/remove** | Phase 1 | 10 posts approved with 0% error rate. 30 days elapsed. | 30 posts with 0% error rate. 90 days elapsed. Feargall explicitly promotes. |
| **SendGrid campaign send** | Phase 1 | Never Phase 2. Mass email always requires approval. | Never Phase 3. |
| **Calendar event creation** | Phase 1 | 10 events approved with 0% error rate. 14 days elapsed. | 30 events with 0% error rate. 60 days elapsed. |
| **Introduction drafting** | Phase 1 | 15 intros approved with < 10% rejection rate. 30 days elapsed. | Never Phase 3. Introductions always require human judgment. |
| **Joel task instruction drafting** | Phase 1 | 20 instructions approved with < 10% revision rate. 21 days elapsed. | 60 instructions with < 5% revision rate. 90 days. Feargall explicitly promotes. |
| **Tag suggestion (advisory)** | Phase 2 (advisory-only from Day 1 -- no write action) | N/A | N/A -- advisory output, not a write. |
| **Content curation flagging** | Phase 2 (flagging is advisory only) | N/A | N/A |
| **Connection suggestion** | Phase 2 (suggestion is advisory only) | N/A | N/A |
| **Monetisation flag** | Phase 2 (flag is advisory only) | N/A | N/A |

### 3.4 Phase Promotion Mechanics

| Step | Specification |
|------|---------------|
| **Criteria check** | Agent tracks metrics per action category: approval count, rejection count, revision count, error count, days since first action. Metrics stored in working memory. |
| **Eligibility notification** | When an action category meets Phase 2 or Phase 3 criteria, agent surfaces: "The {category} action category has met Phase 2 promotion criteria: {n} approvals, {rejection_rate}% rejection rate, {days} days elapsed. Promote to Selective Autonomy? This means I'll execute {category} actions without asking you each time. You'll see them in the daily autonomy log." |
| **Feargall decision** | Feargall approves or declines. If declined, criteria counter continues accumulating but agent does not re-prompt for 14 days. |
| **Promotion execution** | On approval, agent updates the action category phase in configuration. Logs the promotion with timestamp and criteria met. |
| **Notification on autonomous action** | When operating in Phase 2, every autonomous action is logged and summarised in a daily "Autonomy Report" section of the morning briefing. Format: "{n} autonomous actions taken yesterday. 0 errors detected. [View log]" |

### 3.5 Phase Rollback (Demotion)

| Trigger | Behaviour |
|---------|-----------|
| **Feargall explicit rollback** | "Demote {category} back to Draft." Agent immediately reverts. All pending autonomous actions in that category are halted and queued for approval. |
| **Error detection** | If an autonomous action results in an error (Airtable write fails, wrong field updated, wrong record), the category is automatically demoted to Phase 1 for 7 days. Agent notifies: "I made an error on {action_detail}. I've demoted {category} back to Draft mode for 7 days. Here's what happened: {error_detail}." |
| **High revision rate** | If Feargall revises > 20% of autonomous actions in a category within a 7-day window, agent auto-demotes and notifies: "You've been revising a lot of my {category} actions ({rate}% this week). I've switched back to Draft mode so you can review each one. I'll re-qualify after the usual criteria." |
| **Inactivity** | If an action category has no activity for 60 days, it is demoted one phase. Rationale: model behaviour may have drifted, or context may have changed. Agent notifies on next use. |

### 3.6 Audit Log

Every action the agent takes is logged, regardless of phase.

**Log schema:**

```json
{
  "log_id": "act_20260527_00142",
  "timestamp": "2026-05-27T14:32:18-04:00",
  "action_category": "airtable_write_toggle",
  "action_phase": "phase_2",
  "description": "Updated Wave 'Keychain VP Sales - Wave 3' Review status from 'Owner TO Start' to 'Complete'",
  "target_system": "airtable",
  "target_table": "Waves",
  "target_record_id": "rec_wave_abc123",
  "field_changes": [
    {
      "field": "Review status",
      "old_value": "Owner TO Start",
      "new_value": "Complete"
    }
  ],
  "trigger": "Feargall voice command: 'Mark that wave as reviewed'",
  "approval_required": false,
  "approval_status": "autonomous",
  "approved_by": null,
  "execution_status": "success",
  "error": null,
  "rollback_available": true,
  "rollback_window_expires": "2026-05-27T15:32:18-04:00"
}
```

**Log retention:** 365 days full detail. Summary statistics retained indefinitely for phase promotion metrics.

**Log access:**
- Web UI: filterable audit log view. Filter by: action category, phase, date range, target system, execution status.
- Voice: "What did you do autonomously yesterday?" Agent reads a summary.
- Export: CSV export for compliance review.

### 3.7 Override UX

| Override Type | Mechanism |
|---------------|-----------|
| **Single-action override** | While in Phase 2/3, Feargall says: "Wait, don't do that automatically. Show me first." Agent cancels the pending autonomous action and presents it for review. Does not demote the category -- single exception. |
| **Temporary hold** | "Pause all autonomous actions for the next 2 hours." Agent switches all Phase 2/3 categories to Phase 1 for the specified duration, then automatically reverts. |
| **Category freeze** | "Stop doing {category} automatically." Agent demotes that category to Phase 1 permanently until re-promoted. |
| **Emergency stop** | "Stop everything." Agent halts all pending actions across all categories. Enters Phase 0 (read-only) until Feargall explicitly resumes. Logged as a critical event. |
| **Undo** | "Undo that last action." Agent checks if the last action is within its rollback window (default: 1 hour for Airtable writes, not applicable for sent emails). If within window, reverses the action and logs the undo. If outside window, agent explains: "That action was {minutes} ago -- outside the rollback window. I can manually revert it if you tell me the correct values." |

---

## 4. Security, Privacy & Compliance

### 4.1 Overview

The system handles sensitive recruiting data (candidate PII, compensation, diversity attributes), commercial data (client terms, fees, pipeline), and personal data (family, social connections). Security and compliance are architectural requirements, not afterthoughts.

### 4.2 Data Classification

| Classification | Description | Examples | Handling Rules |
|----------------|-------------|----------|----------------|
| **Critical PII** | Data that, if exposed, creates legal liability or significant personal harm. | Candidate comp (salary, OTE, equity), diversity attributes (gender, LGBTQ+, religion, ethnicity), visa status, Social Security numbers (if ever captured -- they should not be), health information. | Encrypted at rest and in transit. Access logged. Never included in prompts to external LLMs without anonymisation. Never in log files. 90-day retention in agent working memory; source of truth remains Airtable. |
| **Standard PII** | Personal identifiers that are not highly sensitive but are subject to privacy regulation. | Candidate name, email, phone, LinkedIn URL, employment history, education, city/state, age estimate. | Encrypted at rest and in transit. Standard access controls. Can be included in LLM prompts for processing (matching, bio generation) but not for training. |
| **Commercial Confidential** | Glenborn business data not for external sharing. | Client contract terms, fee percentages, retainer amounts, net forecast, BD priority scores, FK comments on candidates. | Encrypted at rest. Entity-scoped access (Glenborn context only). Never surfaced in DIN/DI/DIVF/Personal context outputs. Never included in candidate-facing or external communications. |
| **Entity-Restricted** | Data that must stay within its entity context. | DIN project plans (not for Glenborn outputs). DIVF portfolio details (not for Glenborn outputs). Glenborn deal-level comp (not for DIN/DI outputs). | Entity-scoped access enforced at orchestration layer. Cross-entity matching engine has read access but outputs are filtered by context. |
| **Public / Low Sensitivity** | Data that is publicly available or has minimal sensitivity. | Company names, industry tags, job titles, public LinkedIn profile data, published article content. | Standard encryption. No special handling required. |

### 4.3 Anonymisation

**When anonymisation is required:**

| Context | Anonymisation Applied |
|---------|----------------------|
| LLM prompt for matching/drafting | Candidate comp data is anonymised in prompts where the LLM does not need exact figures. For bio generation: comp is passed (needed for positioning). For general matching: ranges are used ("within range" vs exact dollar amount). |
| JD anonymisation for WordPress | Client name, specific office address, named executives, proprietary product names stripped. Generic framing: "Our client, a [stage] [industry] company..." |
| Cross-entity outputs | Glenborn deal-level comp never appears in DIN/DI context. Candidate names in DIVF context are anonymised unless Feargall explicitly instructs otherwise. |
| External API calls | No candidate PII sent to PeerSignal, Crunchbase, or ZoomInfo for enrichment lookups. Lookups use company name or LinkedIn URL (public data) only. |
| Meeting capture transcripts | Third-party attendee names are stored but marked for restricted access. Transcripts are not sent to external services for processing (STT is the only external processing, and audio is not stored by the STT provider under the data processing agreement). |

**Anonymisation implementation:**

```python
class Anonymiser:
    """
    Applied before data leaves the agent boundary or crosses entity contexts.
    """
    
    CRITICAL_PII_FIELDS = [
        "Base Salary deets", "OTE Comp deets", "Exec Comp Details",
        "Bonus Comp", "Gender", "Diversity_Tags", "Visa",
        "Religion", "LGBTQ+", "age"
    ]
    
    COMMERCIAL_FIELDS = [
        "contract", "Terms", "Retainer paid", "$$ on table",
        "% of base", "Net forecast", "Forecast", "Close Probability",
        "FK comments", "Glenborn Rating", "Glenborn Comments",
        "PriorityBD"
    ]
    
    def anonymise_for_llm_prompt(self, record, context):
        """Strip or generalise fields not needed for the specific LLM task."""
        # ...implementation
    
    def anonymise_for_entity_context(self, record, source_entity, target_entity):
        """Enforce cross-entity data boundaries."""
        # ...implementation
    
    def anonymise_jd(self, jd_text, client_record):
        """Strip client identity from JD for public posting."""
        # ...implementation
```

### 4.4 Encryption

| Layer | Specification |
|-------|---------------|
| **Data in transit** | TLS 1.3 for all API calls (Airtable, Gmail, Calendar, Drive, Claude API, WordPress, SendGrid, STT/TTS providers). WebSocket connections (voice, UI) over WSS. No unencrypted HTTP endpoints. |
| **Data at rest -- agent working memory** | Redis: enable Redis TLS and `requirepass`. SQLite (if used): encrypted at filesystem level (LUKS on Linux, BitLocker on Windows, or application-level encryption via SQLCipher). |
| **Data at rest -- long-term memory (vector store)** | Pinecone: encryption at rest enabled by default (AES-256). Qdrant self-hosted: enable disk encryption. Embeddings do not contain raw PII -- they are numerical vectors, but the metadata payloads stored alongside them must be encrypted. |
| **Data at rest -- audit logs** | Stored in encrypted database. Log entries containing field values (old/new in audit records) are encrypted at the field level for Critical PII fields. |
| **Secrets** | API keys, OAuth tokens, PATs stored in a secrets manager (AWS Secrets Manager, Doppler, or HashiCorp Vault). Never in code, environment variables on shared systems, or version control. Local dev: `.env` file with restricted file permissions (600). |
| **Backups** | All backups encrypted with AES-256. Backup encryption key stored separately from backup media. |

### 4.5 Audit Logging

**Every agent action is logged (see Section 3.6 above for write audit schema). Read access is also logged for sensitive data.**

**Read audit log (for Critical PII fields):**

```json
{
  "read_log_id": "read_20260527_00891",
  "timestamp": "2026-05-27T09:14:02-04:00",
  "user": "feargall (session: sess_abc123)",
  "action": "read",
  "target_table": "Candidates",
  "target_record_id": "rec_cand_xyz",
  "fields_accessed": ["Base Salary deets", "OTE Comp deets", "Diversity_Tags"],
  "context": "Mode 1 matching -- Keychain VP Sales search",
  "data_returned_to_ui": false,
  "data_used_in_llm_prompt": true,
  "anonymised_in_prompt": false
}
```

**Log categories:**

| Category | What Is Logged | Retention |
|----------|---------------|-----------|
| Write actions | All Airtable writes, Gmail draft creations, Calendar event creations, WordPress posts, SendGrid campaigns. Full before/after field values. | 365 days full detail. Aggregated statistics retained indefinitely. |
| Read actions (sensitive) | Access to Critical PII and Commercial Confidential fields. Which fields, which context, whether data was used in LLM prompt. | 365 days. |
| Read actions (standard) | Airtable table reads, Gmail reads, Calendar reads. Metadata only (which table/thread/event, timestamp). | 90 days. |
| Authentication events | Session creation, session expiry, failed auth attempts, role changes (V2). | 365 days. |
| Phase changes | Phase promotions, demotions, overrides, emergency stops. | Indefinite. |
| LLM interactions | Prompt sent to Claude API (with PII fields flagged), response received, token count, model used, cache hit/miss. | 90 days for full prompt/response. Token count statistics retained indefinitely. |
| Errors | All system errors, API failures, timeout events, data inconsistencies detected. | 365 days. |

### 4.6 GDPR Compliance

The system processes data of individuals who may be EU/EEA residents (Irish diaspora, European candidates, DI/DIN contacts). GDPR applies.

| Requirement | Implementation |
|-------------|---------------|
| **Lawful basis** | Legitimate interest (recruiting, professional networking). Documented in a Legitimate Interest Assessment (LIA) covering: Glenborn recruiting operations, DIN/DI community networking, DIVF portfolio support. |
| **Data minimisation** | Agent caches only the fields required for its active workflows. Full Airtable data remains in Airtable (source of truth). Agent working memory retains only metadata + active workflow context. Long-term memory stores embeddings + minimal metadata, not full records. |
| **Right of access (Article 15)** | On request, the system must be able to export all data held about a specific individual. Implementation: search across Airtable (existing), agent working memory (by candidate record ID), long-term memory (by name/email semantic search), and audit logs (by record ID). Export as JSON or CSV. Target response time: 72 hours. |
| **Right to erasure (Article 17)** | On request, delete all data about a specific individual from: Airtable (manual -- Feargall/Joel deletes), agent working memory (automated purge by record ID), long-term memory (delete embeddings + metadata by ID), audit logs (anonymise record references -- retain log structure for audit trail but replace PII with "[REDACTED]"). |
| **Right to rectification (Article 16)** | Corrections made in Airtable (source of truth) propagate to agent cache on next sync. Agent working memory and long-term memory updated accordingly. |
| **Data portability (Article 20)** | Airtable native export covers the master data. Agent-specific data (conversation history, matching calibration, preference data) exportable as JSON via admin endpoint. |
| **Privacy notices** | Glenborn privacy notice must cover AI-assisted processing. Recommended language: "We use AI tools to assist in matching candidates with opportunities. Your data is processed in accordance with our privacy policy and is not used to train AI models." |
| **Data Protection Impact Assessment (DPIA)** | Required before launch. Covers: nature of processing (AI-assisted recruiting matching, profiling), risks (bias in matching, data breach, cross-entity leakage), mitigations (human review of all outputs, entity scoping, encryption, audit logging). |

### 4.7 US Recruiting PII Rules

The system operates in the US recruiting context where specific PII rules apply.

| Rule | Implementation |
|------|---------------|
| **Salary history ban** | In NYC and many US jurisdictions, employers cannot ask about salary history. The system stores candidate-stated comp expectations (`Base Salary deets`, `OTE Comp deets`) -- not salary history. Agent never prompts for salary history. All comp fields represent candidate-stated expectations or market benchmarks. Agent drafts must not include language requesting salary history. |
| **Ban-the-box** | In NYC, cannot ask about criminal history on initial application. Not directly relevant to the agent (it does not ask about criminal history), but agent must never infer or store criminal history data. |
| **EEOC compliance** | Diversity attributes (gender, race, ethnicity, religion, LGBTQ+, disability) are tracked for matching purposes but must not be used as negative selection criteria. The agent's matching engine applies DEI as additive-only (never penalises). Agent outputs must never recommend excluding a candidate based on a protected class. |
| **ADA considerations** | If disability information is encountered in candidate data, it is classified as Critical PII with the highest handling restrictions. Agent does not use disability data in matching. |
| **FCRA** | If background check data is ever integrated (not currently planned), the system must comply with Fair Credit Reporting Act requirements: separate authorisation, adverse action notices, dispute resolution. Currently out of scope. |

### 4.8 Data Retention Policy

| Data Category | Retention Period | Deletion Method |
|---------------|-----------------|-----------------|
| Airtable master data | Indefinite (managed by Feargall/Joel in Airtable) | Airtable native deletion. Agent cache purged on next sync. |
| Agent working memory (pipeline snapshots, briefing state) | Rolling. Pipeline: rebuilt every 2-4 hours. Briefing: rebuilt daily. Email metadata: 90-day rolling window. | Automatic expiry based on TTL. |
| Agent long-term memory (preferences, calibration, relationship context) | Indefinite. Versioned. | Manual deletion on request. GDPR erasure requests trigger targeted deletion. |
| Conversation history | 90 days full transcripts. Summary embeddings indefinite. | Automatic purge at 90 days. Summaries retained unless erasure requested. |
| Audit logs (write actions) | 365 days full detail. Aggregated statistics indefinite. | Automatic archive at 365 days. Statistics retained. PII in archived logs anonymised. |
| Audit logs (read actions -- sensitive) | 365 days. | Automatic purge. |
| Audit logs (read actions -- standard) | 90 days. | Automatic purge. |
| Meeting capture transcripts | 90 days. Post-call summaries and action items retained in long-term memory (summary only, not full transcript). | Transcript auto-deleted at 90 days. Summary retained. |
| Gmail data | Agent stores metadata only (not email bodies). 90-day rolling window. Bodies re-fetched on demand from Gmail API. | Automatic expiry. |
| Content curation items | Indefinite (article summaries, relevance scores, entity matches). | Manual deletion on request. |

### 4.9 Breach Response

| Phase | Action | Timeline |
|-------|--------|----------|
| **Detection** | Automated monitoring: unusual API access patterns, bulk data export attempts, failed auth spikes, unexpected external network calls. Alert to system admin (Feargall or designated technical contact). | Real-time detection, alert within 5 minutes. |
| **Containment** | Immediately revoke compromised credentials. If agent system is compromised: emergency stop (Phase 0 -- read-only). Rotate all API keys and OAuth tokens. Disable external network access. | Within 1 hour of confirmed breach. |
| **Assessment** | Determine scope: which data was accessed/exfiltrated. Review audit logs for unauthorized access patterns. Identify affected individuals (candidates, clients, contacts). | Within 24 hours. |
| **Notification** | GDPR: notify supervisory authority within 72 hours if breach involves EU/EEA resident data and poses risk to rights and freedoms. Notify affected individuals without undue delay if high risk. US: follow state breach notification laws (vary by state; NYC has specific requirements). | GDPR: 72 hours to authority. Individuals: as soon as possible. US: per applicable state law (typically 30-60 days). |
| **Remediation** | Patch vulnerability. Restore from encrypted backup if data integrity compromised. Re-issue all credentials. Post-incident review. Update DPIA. | Within 7 days for immediate fixes. Full remediation per severity. |

### 4.10 Data Processing Agreements (DPAs)

DPAs are required with all sub-processors that handle personal data.

| Sub-Processor | Data Processed | DPA Required | Status |
|---------------|---------------|--------------|--------|
| **Anthropic (Claude API)** | Candidate/company data in prompts (for matching, bio generation, drafting). Under Anthropic's commercial terms, prompt data is not used for model training. | Yes | Anthropic commercial API terms include DPA. Verify current terms cover the processing activities. |
| **Airtable** | All master data (full candidate, company, client records). | Yes | Airtable DPA available under enterprise plans. Confirm in place. |
| **Google (Gmail, Calendar, Drive)** | Email content, calendar events, documents. | Yes | Google Workspace DPA. Confirm data processing addendum is signed. |
| **Deepgram (STT)** | Voice audio (meeting capture, voice commands). | Yes | Confirm Deepgram does not retain audio after processing. DPA required. |
| **ElevenLabs (TTS)** | Text content (briefing text, draft content converted to speech). | Yes | Confirm no data retention. DPA required. |
| **Pinecone / Qdrant (vector store)** | Embedding vectors + metadata (may include names, tags, relationship context). | Yes (if cloud-hosted) | If self-hosted Qdrant, no DPA needed (data stays on own infrastructure). Pinecone cloud: DPA required. |
| **SendGrid** | Candidate email addresses + email content for mass campaigns. | Yes | Twilio/SendGrid DPA. Confirm in place. |
| **WordPress (hosting provider)** | Anonymised JD content only (no PII). | No (no PII processed) | N/A if JDs are properly anonymised. |
| **PeerSignal / Crunchbase** | Company names for lookup (no PII sent). | No (no PII processed) | N/A. |
| **ZoomInfo** | Company names or LinkedIn URLs for contact enrichment lookup. | Verify | ZoomInfo may return PII (contact details). Confirm DPA covers inbound PII. |

---

## 5. Multi-User & Team Model

### 5.1 Overview

V1 is single-user (Feargall only). The architecture is designed so that multi-user access (V2) is additive -- not a re-architecture. This section specifies V2 multi-user behaviour in full, so it can be built when the Joe/Marisa access model decision is made (BRD open item).

### 5.2 User Roles

| Role | Users | Entity Scope | Capabilities |
|------|-------|-------------|--------------|
| **Owner** | Feargall | All entities (Glenborn, DIN, DI, DIVF, Personal) | Full read/write (gated by trust model). Phase promotion/demotion. User management. Audit log access. All matching modes. Morning briefing (all 6 lanes). Override any team member's draft. |
| **Senior Recruiter** | Joe Recchia, Marisa Allan | Glenborn only | Read: All Companies, Candidates (excluding Critical PII fields they don't own), Clients (own clients only), Positions (own positions only), Deals (own deals only), Waves (linked to own positions), Industry Tags. Write: Deal stage updates (own deals), Client FU dates and notes (own clients), Wave toggles (linked to own positions). Drafting: candidate emails, client emails (own clients), InMail templates. No access: DIN, DI, DIVF, Personal data. No access: other recruiter's deal-level comp or FK comments. |
| **Sourcer** | Joel | Glenborn only | Read: All Companies, Candidates (sourcing fields: name, title, function, level, tags, location, open_to_opps, company links, Check firm flag), Waves (all), Industry Tags. Write: Wave toggles (Search/proj status, Email status), Candidate sourcing fields (city/state dropdowns, function/level tags, company links -- the cleanup queue). Drafting: none (receives drafted instructions from Feargall). No access: Candidate comp, Glenborn Rating, FK comments, Deal stage, Client terms, DIN/DI/DIVF/Personal. |
| **Entity Admin** | David Beatty (DIN) | DIN only | Read: DIN-flagged records in All Companies and Candidates (with Irish affinity fields). DIN project data. Write: DIN project status updates. Drafting: DIN communications (for Feargall review). No access: Glenborn pipeline, deal comp, client terms. No access: DI, DIVF, Personal. |
| **Viewer** | DI team (Gavin, Sarah, Gene, Dave, Jack); DIVF team (Marty, Marius, Darragh) | DI-only or DIVF-only respectively | Read-only. DI viewers: DI event data, DI contact database, DI lane of briefing. DIVF viewers: DIVF summary items in briefing (no Glenborn data). No write or draft capabilities. |

### 5.3 Access Resolution Rules

When a user requests data, the system resolves access through this chain:

```
Request: User {user_id} requests {action} on {table}.{record}.{field}
         |
         v
Step 1: Authenticate user (session token -> user role)
         |
         v
Step 2: Resolve entity scope
         - Is the record within the user's entity scope?
         - For Glenborn records: check if record is "owned" by this user
           (Cand owner / Client owner fields for Joe/Marisa)
         - For DIN/DI/DIVF records: check entity flag
         |
         v
Step 3: Resolve field-level access
         - Is the requested field accessible to this role?
         - Critical PII fields: only Owner + record owner (for comp fields)
         - Commercial Confidential fields: only Owner
         - Standard fields: per role definition above
         |
         v
Step 4: Resolve action permission
         - Read: check role allows read on this table/field
         - Write: check role allows write on this table/field
         - Write + trust phase: check current phase for the action category
           (user's own phase progression, not Feargall's)
         |
         v
Step 5: Execute or deny
         - If all checks pass: execute action
         - If any check fails: return "Access denied: {reason}"
         - Log the access attempt (success or failure) in audit log
```

### 5.4 Ownership Semantics

**Deal ownership:** Determined by `Cand owner` and `Client owner` fields in the Deals table.

| Field | Values | Semantics |
|-------|--------|-----------|
| `Cand owner` | fk / joe / marisa | Who owns the candidate relationship for this deal. The candidate owner can view candidate comp at deal level, update deal stage, and add FK comments (even though the field is named "FK" -- it is used by the deal's candidate owner). |
| `Client owner` | fk / joe / marisa | Who owns the client relationship. The client owner can update client FU dates, notes, and interaction log for this client. |

**Shared deals:** When `Cand owner` and `Client owner` are different people (e.g. Joe owns the candidate, Marisa owns the client), both have access to the deal record but with field-level scoping:
- Joe sees: candidate-side fields (comp, candidate notes, candidate history).
- Marisa sees: client-side fields (client FU, client notes, position details).
- Both see: deal stage, position name, candidate name.
- Neither sees the other's private comments (FK comments are scoped to the candidate owner).

**Feargall (Owner) override:** Feargall sees everything regardless of ownership. If a deal has `Cand owner` = joe and `Client owner` = marisa, Feargall sees all fields on both sides.

### 5.5 Task Delegation

In V2, Feargall can delegate tasks directly to team members through the agent.

| Delegation Type | Mechanism |
|----------------|-----------|
| **Task to Joel** | Feargall says "Tell Joel to clean up the missing companies for Keychain search." Agent creates a task record visible in Joel's sourcer interface. Joel sees it as a task queue item with context (which search, which candidates, what action). Joel marks complete when done. |
| **Task to Joe/Marisa** | Feargall says "Ask Joe to follow up with TechVenture." Agent creates a task visible in Joe's senior recruiter interface. Joe sees the context (client record, last interaction, suggested follow-up). Joe can draft the follow-up email through the agent (scoped to his client access). |
| **Task to David Beatty** | Feargall says "Send David the DIN event action items." Agent creates tasks in David's entity admin interface. David sees DIN-scoped items only. |
| **Task tracking** | All delegated tasks tracked with: assignee, status (pending/in-progress/complete), created date, due date, completion date. Overdue tasks surface in Feargall's morning briefing. |

**Task delegation data model:**

```json
{
  "task_id": "task_20260527_014",
  "created_by": "feargall",
  "assigned_to": "joel",
  "entity_context": "glenborn",
  "category": "cleanup",
  "title": "Missing company cleanup -- Keychain VP Sales search",
  "description": "34 candidates have unlinked companies. See cleanup queue for details.",
  "linked_records": {
    "position": "rec_keychain_vp",
    "wave": "rec_wave_abc123"
  },
  "status": "pending",
  "priority": "normal",
  "created_at": "2026-05-27T10:15:00-04:00",
  "due_at": "2026-05-29T17:00:00-04:00",
  "completed_at": null,
  "notes": []
}
```

### 5.6 Deal Visibility Matrix

Comprehensive matrix showing who sees what across deal-related data.

| Data Element | Feargall (Owner) | Joe (deals where Joe = Cand/Client owner) | Joe (deals where Joe is NOT owner) | Marisa (same rules as Joe) | Joel (Sourcer) | David (DIN Admin) | DI/DIVF Viewers |
|-------------|-----------------|-------------------------------------------|-----------------------------------|---------------------------|----------------|-------------------|-----------------|
| Deal exists (record) | Yes | Yes (own deals) | No | Same as Joe | No | No | No |
| Deal stage | Yes | Yes (own deals) | No | Same as Joe | No | No | No |
| Candidate name | Yes | Yes (own deals) | No | Same as Joe | Yes (sourcing context) | No | No |
| Candidate comp (deal-level) | Yes | Yes (if Cand owner) | No | Same as Joe | No | No | No |
| FK comments | Yes | Yes (if Cand owner) | No | Same as Joe | No | No | No |
| Client name | Yes | Yes (own deals) | No | Same as Joe | No | No | No |
| Client terms (contract, fee %) | Yes | Yes (if Client owner) | No | Same as Joe | No | No | No |
| Position details | Yes | Yes (own deals) | No | Same as Joe | Yes (sourcing context) | No | No |
| Net forecast | Yes | Yes (own deals) | No | Same as Joe | No | No | No |
| Wave data | Yes | Yes (linked to own positions) | No | Same as Joe | Yes (all waves) | No | No |

### 5.7 Team Communication Flow (V2)

```
Feargall
  |
  +-- (voice/text) --> Agent --> Draft WhatsApp to Joel
  |                           --> Task in Joel's queue
  |                           --> Draft email for Joe's review
  |
Joel
  |
  +-- (sourcer UI) --> Agent --> Update Wave toggles
  |                          --> Update candidate sourcing fields
  |                          --> Mark tasks complete
  |                          --> No drafting capability
  |
Joe / Marisa
  |
  +-- (recruiter UI) --> Agent --> Update Deal stages (own deals)
  |                            --> Draft client emails (own clients)
  |                            --> Draft candidate emails (own candidates)
  |                            --> View scoped morning briefing
  |                            --> Mark tasks complete
  |
David Beatty
  |
  +-- (DIN admin UI) --> Agent --> Update DIN project status
  |                            --> Draft DIN communications
  |                            --> View DIN briefing lane
  |                            --> Mark tasks complete
  |
DI Team / DIVF Team
  |
  +-- (viewer UI) --> Agent --> View entity-specific briefing lane (read-only)
```

---

## 6. Entity-Specific Workflows

### 6.1 Overview

Each of Feargall's five operating entities has distinct data scope, behavioural rules, and workflow priorities. This section specifies per-entity configurations that the orchestration layer applies when entity context is resolved.

### 6.2 Glenborn Corp

| Attribute | Specification |
|-----------|---------------|
| **Status** | Live -- commercial. Primary revenue entity. |
| **Data scope** | All 7 Airtable tables: All Companies (full), Candidates (full), Clients / BD Tickler (full), Positions (full), Waves (full), Deals (full), Industry Tags (full). Gmail (Glenborn-classified threads). Calendar (client meetings, candidate calls). Google Drive (resumes, backgrounders, engagement letters). |
| **Entity flag** | No flag needed -- Glenborn is the default entity context. Records without an entity flag are assumed Glenborn. |
| **Active matching modes** | Mode 1 (Candidate to Position), Mode 2 (Candidate to Market), Mode 3 (Glenborn BD), Mode 4 (GTM Advisory -- when client is European firm). Mode 6 (Event-based) for Glenborn events. |
| **Team members** | Feargall (owner), Joe Recchia (Sr VP Recruiter), Marisa Allan (Sr VP Recruiter), Joel (Sourcing Associate). |
| **Morning briefing lanes** | Finance, Search Strategy, BD/Client, Connections (Glenborn-sourced). |
| **Key workflows** | Pipeline management (Positions, Deals). Candidate sourcing (Waves, boolean strings). BD outreach (Clients table). Bio generation (existing Claude automation). JD anonymisation and posting (WordPress). Mass email (YAMM/SendGrid). Missing-company cleanup. Tag suggestions. Airtable view creation. |
| **Monetisation logic** | Direct revenue: placement fees (% of base salary). Tracked in Positions table (Forecast, Net forecast). Agent surfaces pipeline health in Finance lane. Stalled positions flagged. Fees outstanding tracked. |
| **Data sensitivity flags** | Candidate comp: Critical PII. Client fee terms: Commercial Confidential. FK comments: Commercial Confidential. Diversity attributes: Critical PII. |
| **Autonomy defaults** | Standard trust model (Section 3). All write actions start at Phase 1 (Draft). |

**Glenborn-specific agent behaviours:**

| Behaviour | Rule |
|-----------|------|
| Client communication tone | Professional, confident, relationship-forward. Reference prior interaction specifics. See Communication Drafting Engine (Block 2, Section 4) for full tone spec. |
| Candidate communication tone | Approachable, respectful, specific. Never salesy. |
| Comp handling | Always reference candidate-stated expectations, never salary history. Flag comp gaps > 15% between candidate expectations and position range. |
| Boolean sourcing | Follow Boolean Sourcing Rules (BRD Section 8.3): single title anchor, keywords for discrimination, drift prevention, catch-all variants. |
| Joel instructions | Direct, directive, short. Numbered if multi-step. No pleasantries. |

### 6.3 Digital Irish Network (DIN)

| Attribute | Specification |
|-----------|---------------|
| **Status** | Future -- not yet live. Agent supports planning and preparation. |
| **Data scope** | All Companies (filtered: `irish connection` populated OR entity flag = DIN). Candidates (filtered: `irish affinity` populated OR `Irish?` = true OR `Expat Tags` populated). DIN project tracker (new data structure -- see below). Shared Airtable base with Glenborn (base `app0P2B4Nmqp1QMQN`). |
| **Entity flag** | New field required in Airtable: `entity_flag` (multi-select: Glenborn, DIN, DI, DIVF). Records can belong to multiple entities. DIN-specific records: `entity_flag` includes 'DIN'. |
| **Active matching modes** | Mode 5 (Irish/Expat Affinity Matching) -- applies Modes 1-3 logic with V12 Irish Affinity activated. Mode 6 for DIN events. |
| **Team members** | Feargall (owner), David Beatty (DIN Lead). |
| **Morning briefing lanes** | DIN items surface in the DIN/DI/DIVF lane. Separated by sub-entity label `[DIN]`. |
| **Key workflows** | DIN project development tracking. Irish affinity matching. Event support (invitations, session matching, follow-ups). Monetisation opportunity flagging. Commercial project planning (events, database concierge, foreign incubator). |

**DIN project tracker data model:**

```json
{
  "din_projects": [
    {
      "project_id": "din_proj_001",
      "project_name": "DIN Events Series 2026",
      "status": "planning",
      "lead": "David Beatty",
      "milestones": [
        {"milestone": "Venue confirmed", "due": "2026-07-01", "status": "pending"},
        {"milestone": "Sponsor outreach complete", "due": "2026-07-15", "status": "not_started"},
        {"milestone": "Guest list finalised", "due": "2026-08-01", "status": "not_started"}
      ],
      "monetisation_model": "ticket_sales + sponsorship",
      "estimated_revenue": null,
      "notes": []
    },
    {
      "project_id": "din_proj_002",
      "project_name": "Database Concierge Service",
      "status": "concept",
      "lead": "David Beatty",
      "milestones": [],
      "monetisation_model": "fee_per_introduction",
      "estimated_revenue": null,
      "notes": ["Leverage Glenborn matching logic + Irish affinity layer for paid introductions"]
    }
  ]
}
```

**Monetisation logic:**

| Signal | Agent Behaviour |
|--------|----------------|
| DI member receives advisory from Feargall (Mode 4 or general business advice) | Agent flags: "Advisory provided to {person/firm} via DI context. Estimated commercial value: {estimate based on hours and comparable Glenborn advisory}. Recommend DIN commercial engagement." |
| Introduction made via DIN matching that has commercial value | Agent flags: "Introduction between {A} and {B} has potential commercial value ({rationale}). Track for DIN commercial activity." |
| Event attendance where attendees are potential Glenborn or DIN clients | Agent flags: "Event attendee {name} from {company} is a potential {Glenborn client / DIN commercial engagement}. Follow up post-event with commercial framing." |

**DIN-specific agent behaviours:**

| Behaviour | Rule |
|-----------|------|
| Communication tone | Community-oriented, warm, Irish identity-forward. Professional but less formal than Glenborn client communications. |
| Irish affinity always surfaced | When matching in DIN context, every output includes the Irish affinity score and sub-signals (geographic origin, university, organisations). |
| Cross-entity intelligence | DIN matching draws on the full Glenborn database but never exposes Glenborn commercial data (fee %, deal comp, client terms) in DIN outputs. |
| David Beatty communications | Agent drafts communications for Feargall to send to David. In V2, David has direct DIN-scoped access. |

### 6.4 Digital Irish (DI)

| Attribute | Specification |
|-----------|---------------|
| **Status** | Live -- not-for-profit. Parent diaspora organisation. |
| **Data scope** | DI contact database (subset of Candidates/All Companies with Irish affinity fields). DI event data (Calendar, event-specific Airtable views). |
| **Entity flag** | Records with `entity_flag` including 'DI'. Overlap with DIN is expected and intentional -- DI is the community layer, DIN is the commercial layer. |
| **Active matching modes** | Mode 5 (Irish/Expat Affinity Matching) for community introductions. Mode 6 for DI events. |
| **Team members** | Feargall (founder), Gavin, Sarah, Gene, Dave, Jack (DI team). |
| **Morning briefing lanes** | DI items in DIN/DI/DIVF lane. Separated by sub-entity label `[DI]`. |
| **Key workflows** | Event management (invitations, session matching, follow-ups). Community introductions (Irish affinity-driven). Team coordination (draft communications for DI team members). Post-event follow-up within 48 hours. |

**DI event lifecycle:**

```
Event created in Calendar (tagged "DI")
         |
         v
14 days before: Agent surfaces [DI] event prep item in briefing.
         |
         v
Guest list received (from DI team member or Feargall):
  -> Agent ingests guest list (names, LinkedIn URLs, or email addresses)
  -> Cross-references against Candidates and All Companies tables
  -> Generates pre-event briefing:
     - Existing relationship context per attendee
     - Irish affinity signals per attendee
     - Suggested introductions (Mode 5 + Mode 6 matching)
     - Attendees relevant to active Glenborn searches (flagged privately
       for Feargall -- not shared with DI team)
         |
         v
48 hours before: Pre-event briefing finalised. Agent delivers via 
                 briefing or voice on request.
         |
         v
Day of event: Agent available for real-time queries.
              "Who should I introduce to Sarah Chen?" -> instant match.
         |
         v
48 hours after: Follow-up queue generated.
  -> For each new contact made: draft follow-up email.
  -> For professional connections: flag for Glenborn or DIN pipeline.
  -> For social connections: note context in long-term memory.
  -> Update Candidates table fields: Invite, CFO event, Irish AM list,
     notes for dinner (on Feargall's instruction).
```

**DI-specific agent behaviours:**

| Behaviour | Rule |
|-----------|------|
| No commercial data in DI outputs | DI is not-for-profit. DI outputs never include Glenborn fee %, deal comp, client terms, or BD priority. Glenborn-relevant signals (potential client, potential candidate for active search) are flagged privately to Feargall only. |
| DI team communications | Agent drafts communications for Feargall to send to DI team. In V2, DI team has read-only viewer access to DI briefing lane. |
| Irish affinity matching emphasis | DI matching weights Irish affinity more heavily than functional match. Community connection is the primary objective. |

### 6.5 DIVF

| Attribute | Specification |
|-----------|---------------|
| **Status** | Live -- reducing. Feargall is backing out over time. |
| **Data scope** | Gmail (DIVF-classified threads: senders Marty, Marius, Darragh; subject keywords 'DIVF', 'fund', 'portfolio'). No structured Airtable data. DIVF is currently unstructured -- email + weekly call only. |
| **Entity flag** | N/A for Airtable (no DIVF records in base). Gmail classification drives DIVF scoping. |
| **Active matching modes** | Mode 3 (limited -- portfolio introduction matching only). Agent surfaces potential introductions between DIVF portfolio companies and Feargall's network, but does not actively manage a DIVF pipeline. |
| **Team members** | Feargall, Marty, Marius, Darragh. |
| **Morning briefing lanes** | DIVF items in DIN/DI/DIVF lane. Separated by sub-entity label `[DIVF]`. Light touch -- only when action required. |
| **Key workflows** | Email monitoring and triage. Portfolio update surfacing. Investor intro requests (Mode 3 matching for bridge rounds, follow-on investors). Weekly call prep (summarise week's DIVF emails before call). |

**DIVF email triage logic:**

```
New Gmail message classified as DIVF
         |
         v
Keyword scan: does message require Feargall's input?
  Action keywords: "review", "decision", "approve", "call", "intro request",
                   "urgent", "bridge", "funding", "board"
  Informational keywords: "update", "newsletter", "FYI", "report"
         |
         v
If action keyword found:
  -> Surface in morning briefing with P2 urgency
  -> Include: sender, subject, 2-sentence summary, recommended action
  -> Example: "[DIVF] Email from Marius: PortfolioCo Q1 update. Revenue miss.
              Requests intro to potential bridge investors. 
              Action: Review email. If intro warranted, run Mode 3 match."
         |
         v
If informational only:
  -> Store in DIVF email summary (working memory)
  -> Surface in weekly digest (P4 urgency)
  -> Do NOT surface in daily briefing unless explicitly requested
```

**DIVF-specific agent behaviours:**

| Behaviour | Rule |
|-----------|------|
| Light touch | Agent does not proactively generate DIVF action items. It monitors and surfaces only when Feargall's input is needed. |
| No pipeline management | DIVF has no Airtable pipeline. Agent does not track DIVF deals, stages, or forecasts. If Feargall decides to create a DIVF Airtable view (BRD open item), this section will be updated. |
| Portfolio intro matching | When a DIVF email requests an intro (e.g. to potential investors), agent runs a limited Mode 3 match against the All Companies and Candidates databases, looking for investor contacts. Output scoped to DIVF context -- no Glenborn commercial data exposed. |
| Reducing involvement posture | Agent recognises Feargall's reducing involvement. It does not prompt for more DIVF engagement. If Feargall dismisses DIVF items frequently, agent reduces DIVF surfacing frequency (snooze duration increases automatically). |

### 6.6 Personal

| Attribute | Specification |
|-----------|---------------|
| **Status** | Ongoing. Covers NYC, East Hampton, Ireland. |
| **Data scope** | Google Calendar (personal events). Candidates table personal fields (`notes for dinner`, `Invite`, personal details, personality traits, sports). Long-term memory (social relationship context, personal preferences). Content feeds (curated articles, newsletters). |
| **Entity flag** | N/A. Personal context is resolved by exclusion (not Glenborn, DIN, DI, or DIVF) or by explicit activation ("personal mode"). |
| **Active matching modes** | Mode 6 (Personal & Event-Based Matching). |
| **Team members** | Feargall only. Family members (Deirdre, Cliona, Colin, Ava) are context -- not system users. |
| **Morning briefing lanes** | Personal lane (Lane 6). |
| **Key workflows** | Social follow-ups within 48 hours. Event RSVPs and logistics. Personal introductions. Travel logistics (NYC/Ireland/East Hampton). Content curation. Tax day tracking (184-day NYC/NYS threshold). |

**Personal matching signals (full specification):**

| Signal | Data Source | Weight in Mode 6 |
|--------|-----------|-------------------|
| Country / expat status | `Country affinity`, `Expat Tags`, `Irish?`, `irish affinity` | 3/10 in V13 |
| Sports | `Personal Details` (free text -- agent extracts mentions of golf, tennis, cycling, teams) | 2/10 in V13 |
| Kids' schools | `Personal Details` (free text -- agent extracts school names, grade level) | 2/10 in V13 |
| College / university | `Colleges`, `School` | 1/10 in V13 |
| Religion | Free text in `Personal Details` or manual note | 1/10 in V13 (applied with judgment) |
| Energy / personality | `notes for dinner`, `Invite`, `Personality traits`, `Phone Manner` | 1/10 in V13 (subjective -- agent surfaces, Feargall decides) |
| LGBTQ+ / Gender affinity networking | `Gender`, `Diversity_Tags` | Additive +1 to V13 when affinity group networking opportunity is identified. Never penalty. |

**Travel logistics:**

| Transition | Agent Behaviour |
|-----------|----------------|
| NYC -> Ireland | 72 hours before travel date (detected from Calendar): surface logistics checklist. Flag pending NYC professional follow-ups to complete before departure. Note time zone shift for scheduled calls. |
| NYC -> East Hampton | 48 hours before: surface weekend social schedule. Flag any contacts in East Hampton for potential social connection. |
| Ireland -> NYC | 72 hours before: rebuild briefing for NYC context. Surface any backlog from NYC lanes (BD follow-ups, search reviews, Joel tasks). |
| Any transition | Update tax day counter (Phase 3). Days in NYC/NYS count toward 184-day threshold. Days outside do not. |

**Tax day tracking:**

```json
{
  "tax_tracker": {
    "year": 2026,
    "threshold": 184,
    "days_in_nyc_nys": 142,
    "days_remaining_in_year": 218,
    "days_to_threshold": 42,
    "alert_level": "normal",
    "projection": "At current rate (3.2 days/week in NYC), you will hit 184 days by approximately October 8. You have 42 days of NYC presence remaining before the threshold.",
    "upcoming_travel": [
      {"destination": "Ireland", "dates": "2026-06-15 to 2026-06-22", "nyc_days_saved": 5}
    ]
  }
}
```

**Personal-specific agent behaviours:**

| Behaviour | Rule |
|-----------|------|
| No commercial data leakage | Personal mode outputs never include Glenborn deal comp, client terms, fee %, or BD priority. If a social connection is also a Glenborn client, agent notes "also a Glenborn contact" without commercial detail. |
| Family logistics | Agent supports scheduling involving Deirdre, Cliona, Colin, Ava. Calendar coordination. Travel bookings (surface reminders, not autonomous booking). |
| Content curation in personal voice | When drafting LinkedIn posts or newsletter snippets from personal mode, tone is Feargall's personal voice -- insightful, practical, opinionated. Not corporate. |
| Social sensitivity | Personal matching signals (religion, marital status, energy/personality) are handled with judgment. Agent surfaces these signals as context but does not make algorithmic decisions based on them alone. Feargall always decides on personal introductions. |

---

## End of Block 3 -- Cross-Cutting & Operational
