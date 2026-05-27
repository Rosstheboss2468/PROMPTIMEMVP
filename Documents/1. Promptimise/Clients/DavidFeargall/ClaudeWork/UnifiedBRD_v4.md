# PERSONAL AGENT — UNIFIED BRD v4.0
## Feargall Kenny / Glenborn / Digital Irish Network / Digital Irish / DIVF
### Version 4.0 | May 28, 2026 | CONFIDENTIAL

---

> **Document structure:** Sections 1-18 are the original BRD v3.0. Sections 19-43 are the expanded technical specifications covering architecture, algorithms, integration specs, test scenarios, operational runbooks, and consistency audit.

---

# PART I — BUSINESS REQUIREMENTS (BRD v3.0)

---

PERSONAL AGENT
BUSINESS REQUIREMENTS DOCUMENT
Feargall Kenny / Glenborn / Digital Irish Network / Digital Irish / DIVF
Version 3.0 | May 2026 | CONFIDENTIAL
1. Purpose & Philosophy
This document captures the requirements for a Digital Twin built for Feargall Kenny. It covers his
professional and personal operating needs across five contexts: Glenborn Corp (commercial
executive search), Digital Irish Network / DIN (future commercial entity, not yet live), Digital Irish / DI
(not-for-profit diaspora organisation), DIVF (early-stage Irish startup fund, reduced involvement over
time), and his personal life across NYC, East Hampton, and Ireland.
The twin exists to operationalise the core intellectual property of Feargall's professional life: the logic
of human connection. It makes those connections faster, smarter, and more consistently — across
recruiting placement, career advisory, business development, diaspora networking, capital
introductions, content curation, and advisory to European firms entering the US market.
The twin serves two equally important and deeply integrated functions:
• Chief of Staff layer: Runs Feargall's world — pipeline, finance, team coordination, personal
logistics, content, communications, and reading/curation. Surfaces what needs attention
today.
• Connection Intelligence layer: Operationalises Feargall's IP — who should meet whom,
why, when, and how. This is not a feature of the twin; it is its primary purpose. The Chief of
Staff layer exists to feed it.
Design principle: The morning briefing is not a task list. It is a daily prompt for connection —
surfacing the right people to contact, introduce, or move forward, grounded in live pipeline data,
relationship context, and Feargall's matching logic.
2. Operating Entities
The twin must hold five distinct operating contexts and apply each with appropriate logic and
commercial framing:
Entity Status Description Twin's Role
Glenborn Corp Live —
commerci
al
Boutique executive search. SaaS
GTM and Asset Management
roles. ICs to CROs.
VC/PE-backed clients. 20%
foreign-HQ'd. NYC-based.
Full pipeline, BD, candidate
matching, forecast, team
coordination, content, US market
advisory.
Digital Irish
Network (DIN)
Future —
not yet live
Commercial entity being built on
a monetisation licence from DI.
Potential projects include: events,
database concierge work, foreign
incubator, and other TBD
commercial activities. Will
leverage the shared database.
Plan and track DIN project
development. Apply Glenborn
matching logic plus Irish affinity
layer. Flag monetisation
opportunities. Support
commercial project execution as
DIN activates.
Digital Irish
(DI)
Live —
not-for-pro
fit
Parent diaspora organisation.
Feargall is founder. Owns the
database and grants DIN its
commercial licence. Events,
community, network building.
Support DI events (invitations,
session matching, follow-ups).
Irish affinity matching for
community introductions. Team
coordination with DI staff.
DIVF Live —
reducing
Early-stage Irish startup fund.
Feargall is backing out over time.
Participates in investor calls,
triages inbound funding requests,
makes portfolio introductions,
reads portfolio updates.
Light touch. Monitor email for
DIVF items. Surface in morning
briefing only when action
required. Portfolio intros handled
as Mode 3 connections.
Personal Ongoing NYC, East Hampton, Ireland.
Social connections, events,
sports, family, content reading.
Event matching, social
introductions, follow-up prompts,
travel logistics, content curation.
3. Team
The twin must understand who belongs to which entity, how tasks flow, and how Feargall
communicates with each person.
3.1 Glenborn
Person Role How Twin Interacts
Joel Sourcing
Associate
Primary daily interface. Twin surfaces his task queue from
Waves toggles. Feargall uses twin to draft WhatsApp/email
instructions for Joel. Key workflows: LinkedIn boolean searches,
cycler management, InMail outreach, candidate data entry,
post-cycler cleanup.
Joe Recchia Sr. VP
Recruiter
Shared mandates. Owns certain client relationships.
Collaborates on Deals table. Joint client calls with Feargall. Twin
tracks shared deals by Client owner field.
Marisa Allan Sr. VP
Recruiter
Same as Joe. Owns specific client relationships and candidate
pipelines.
3.2 Digital Irish Network (DIN)
Person Role How Twin Interacts
David Beatty DIN Lead Primary DIN operational contact. Twin surfaces DIN action items
and drafts communications for Feargall to send to David.
3.3 Digital Irish (DI)
Person Role How Twin Interacts
Gavin DI Team Twin surfaces DI event and network action items. Drafts
communications for Feargall's review.
Sarah DI Team As above.
Gene DI Team As above.
Dave DI Team As above.
Jack DI Team As above.
3.4 DIVF
Person Role How Twin Interacts
Marty DIVF Team Light touch. Twin monitors for DIVF-related items requiring
Feargall's input.
Marius DIVF Team As above.
Darragh DIVF Team As above.
3.5 Family
Person Notes
Deirdre Twin supports logistics, scheduling, and personal calendar items relevant to family.
Cliona As above.
Colin As above.
Ava As above.
4. Data Hierarchy
All operational data lives in a single Airtable base (ID: app0P2B4Nmqp1QMQN). The hierarchy
below governs how everything relates. Understanding it is essential for the twin to navigate correctly.
4.1 The Five-Level Hierarchy
Level Scale Description
All Companies 25,00
0+
The wide pool. Every firm tracked — clients, prospects, candidate
employers, competitors, ecosystem participants. Industry, vertical, and
persona tags applied. Asset management fields built in (AUM, fund
type, rank, strategy). Irish connection field exists.
Clients 351 Subset of All Companies. Current clients, past clients, very active
prospects. BD/CRM layer: named contacts, follow-up dates, priority,
contract details, client blurb.
Positions 1–ma
ny
per
Client
Active and past roles Glenborn is engaged to fill. Multiple positions can
run simultaneously per client. Financial/forecast layer: fee %, salary
range, retainer, close probability, forecast, net forecast.
Waves / Searches 1–ma
ny
per
Positi
on
Each wave = one discrete sourcing effort. Either an Airtable database
search with filters, or (more commonly) a LinkedIn Recruiter project
folder run by Joel containing multiple saved boolean searches. Three
toggle fields drive the Feargall/Joel workflow loop. Waves are the
operational equivalent of Feargall's daily active search activity notes.
Deals 1 per
Candi
date
×
Positi
on
Junction record: one specific candidate being evaluated for one
specific role. Contains deal stage, FK comments, comp at deal level,
candidate owner, client owner.
4.2 Candidates — Central Node
Candidates are the central node in the data model. They connect upward to Companies (via
employment history, driving tag inheritance), sideways to Waves (the sourcing effort that surfaced
them), and downward to Deals (their active evaluations for specific positions). A candidate can be in
multiple waves and multiple deals simultaneously.
Connection How It Works
Candidate →
Companies
Employment history. Each company worked for contributes industry,
vertical, and persona tags to the candidate's total experience profile via tag
inheritance.
Candidate → Waves 'Tied to what wave' field links a candidate to the sourcing effort that found
them. Enables tracking of which boolean strategy is producing results.
Candidate →
Positions (via Deals)
Deals table is the junction. A candidate enters a Deal record when they are
actively being considered for a specific position. Stage field tracks where
they are in that process.
Candidate → Events Invite and CFO event fields link candidates to specific events. Session
matching (who should attend which session) is managed primarily within
the Candidates table.
⚠ Tag inheritance only triggers when a candidate's employer exists as a linked company
record in All Companies. Raw text company names from the plugin/cycler do NOT trigger
inheritance. The missing-company cleanup queue is a standing data quality priority.
5. Events Layer
Events are a significant operational context for both Glenborn and Digital Irish. The twin must
understand how event logistics and candidate/contact matching work.
5.1 Event Types
• Glenborn events: The CFO/COO Summit (annual, private markets audience) and similar
professional gatherings. Feargall is the host. Attendees are drawn from the candidate and
client databases.
• Digital Irish events: Diaspora business networking events, panels, dinners. Attendees
drawn from the DI/DIN contact database. Irish affinity matching drives invitation logic.
• Third-party events: Conferences, trade shows, Enterprise Ireland sessions, dinners hosted
by others. Feargall attends, meets people, and makes connections in the room.
5.2 Event Matching Logic
When Feargall knows who is coming to an event — via a guest list, LinkedIn profiles, or advance
research — the twin can pre-load matching context. This is one of the most powerful applications of
the connection intelligence layer:
• Given a list of attendees (names, LinkedIn URLs, or imported profiles), the twin
cross-references the Candidates and All Companies tables to surface existing relationship
context.
• For each attendee, it identifies: who else at the event they should meet and why
(functional/industry/affinity overlap), any existing Glenborn or DI relationship context, and any
open positions or BD opportunities they are relevant to.
• The twin generates a pre-event briefing: a short dossier on key attendees and a list of
prioritised introductions for Feargall to make in the room.
• Post-event: twin prompts follow-up within 48 hours for every new contact made. Captures
key signals (notes for dinner, Invite, CFO event, Irish AM list fields in Candidates table).
5.3 Session Scheduling
For structured events with multiple sessions or breakouts, candidates and contacts are matched to
specific sessions based on their profile — function, seniority, industry, vertical, and affinity. This
matching is done primarily within the Candidates table using the Invite and CFO event fields,
supplemented by manual assignment.
Twin role: Pre-event briefing generation from attendee lists. In-room introduction prompts.
Post-event follow-up queue within 48 hours. Session assignment matching for structured events.
6. Airtable Table Schemas
The following summarises field categories for each table. All data lives in base
app0P2B4Nmqp1QMQN. DIN will use the same base with an entity flag. DIVF is currently
unstructured (email + weekly call only).
6.1 All Companies (242 fields)
Category Key Fields
Identity Company_name, Description, WEBSITE, LInkedin_URL, Year Founded,
Stock Symbol
Location City, State, Country, HQ country — clean dropdowns plus raw lookup fields
Taxonomy Industry tags, vertical tags+, Persona tags+, parent, ALL_INDUSTRY_TAGS,
ALL_VERTICAL_TAGS, ALL_PERSONA_TAGS, Functional tags
Company Data Stage, Employees, Business type (b2b/b2c), last funding, Total_funding,
Valuation, Revenues, YoY Employee Growth, Sales employee %, Open roles
by function
Asset Management AUM in BILLIONS, privatecreditrank, creditAUM, Infra rank, Infra AUM,
Hedgestrategy, Hedge AUM, Real estate rank, Realestate AUM, Hedge rank,
Inv bank rank, privateequity rank, Front/Middle/Back, FedRAMP Status
Key Contacts CRO profile, CEO profile, CFO, COO, CTO, CAO, Head of AI, HR contacts,
Target people — linked to candidate records
BD / CRM client status?, Prospect status, BD priority, FK target, FK commentary,
Glenborn fit, Glenborn interest, outreach dates, Prospecting activity
Ecosystem Competes with, investors, ecosystems, Martec Category, Martec Subcategory,
Crunchbase URL
Irish / Diaspora irish connection, Project Europe Peeps
Recruiting Candidate names, Deals, Wave/Search/Task list, Position Names, Brief for
bios
Admin flag, Owner, Date added, modified date, Joel Task list, joel notes for outreach
6.2 Industry Tags (816 tags)
Field Description
Industry Tags Core tag. 816 unique tags covering all B2B SaaS and financial services
verticals.
parent_tgs Parent category. 143 unique values. Enables broader sourcing sweeps.
vertical_tags Default customer vertical. 50 unique values (e.g. finserv, retail-ecommerce,
agency-media, cpg, pharma).
Functional_tags Default buyer persona. 30 unique values (e.g. HR, Marketing, GM, Finance,
Sales, Operations).
Co Count Companies carrying this tag. Range 0–792, avg 37. 22 orphaned tags with
zero companies.
Glenborn priority Recruiting activity level: 0.5, 1, 2, 3, 'toobig'. Drives sourcing prioritisation.
Other utility Client-specific overlays. E.g. Keychain tags: ERP, GRC, CAREFUL,
SECONDARY.
6.3 Candidates (317 fields)
Category Key Fields
Core Identity Candidate, First name, Title, Function, Level_Tags, Finance Level, School,
Colleges, Start_of_Career, Start_of_Sales_Career, # of years experience,
age, Visa
Contact & Location Email, Corp_email, Phone, New_linkedin_URL, City (clean dropdown), State
(clean dropdown), Country, current_city (raw), current_state (raw), Region
Plugin / Cycler Raw
Fields
Referring_page_job_title, open_to_opps, Date_open_to_opps, latest tenure,
Last_Role_Start_Date, Tenure Rating, Current_firm (raw),
Activelinkcurrentfirm (linked record), Check firm flag, result_city, result_state
Taxonomy Tags Company_tags, Function_Tags, ALL INDUSTRY Tags, ALL VERTICAL Tags,
ALL PERSONA Tags, Expat Tags, Skill Tags, Diversity_Tags, Country affinity,
Glenborn_Affinity
Affinity & Personal Gender, irish affinity, Irish?, Expat Tags, Country affinity, Personal Details,
Phone Manner, Personality traits, notes for dinner, Invite, CFO event, Irish AM
list
Comp & Career Base Salary deets, OTE Comp deets, Exec Comp Details, Bonus Comp, AUM
current, Platform_exposure, tech scale (1–10), Remote tolerance, Farmer,
Growth Stage
Glenborn
Assessment
Glenborn Rating, Glenborn Comments, Notes FK, fk comments, Priority,
Mismatch, Target_candidate?, client_placement_history?
Bio Pipeline Bio Input, Bio Ready? (toggle), Final Bio to Customer, Chat GPT bio, Resume
Parsed, Google drive resume, Joels Bio
Events Invite, CFO event, Irish AM list — links to specific events this candidate is
invited to or attending
Pipeline Deals (linked), Tied to what wave, Pool for what position, Position Names
(linked), Deal stage, Owner
6.4 Clients / BD Tickler (31 fields, 351 records)
Category Key Fields
Identity Client_ID (composite), All Companies (linked), Client contacts (named),
Owner, lead source
BD Outreach Engine Next FU date, Last FU date, Last #jobs check, PriorityBD (numeric), Status,
FU notes, Notes, Interactions copy
Commercial contract (file link), Terms, ATS
Content Assets Backgrounder link, Decks/attachs, Video links, Client blurb (for
candidate-facing use)
Pipeline Position Names (linked — all open roles at this client)
6.5 Positions (17 fields)
Field Description
Position Name Composite key: Client | Role | Location
Role name / Status /
Company / City
Core identification and status fields
# roles / % of base /
BaseLow / Base
High
Mandate scope and salary range — comp matching source
Retainer paid / $$ on
table
Revenue tracking
Close Probability /
3rd party % /
Forecast / Net
forecast
Financial forecasting layer. Net forecast is the primary Finance lane KPI.
6.6 Waves / Searches (19 fields)
The operational engine of Joel's daily sourcing and Feargall's review process. Three toggle fields
drive the workflow loop.
Field Description
Search / proj status TOGGLE 1 — Joel's status: 'JOEL In progress', 'JOEL Complete', 'On hold'
Review status TOGGLE 2 — Feargall's queue: 'Owner TO Start', 'In progress', 'Complete'.
Primary trigger for Search Strategy morning briefing lane.
Email status TOGGLE 3 — Outreach: 'Joel done', 'pending'
#infolder Pool size — candidates in this LinkedIn Recruiter folder
URL4 project/sheet Direct link to LinkedIn Recruiter project folder
Joel Search.
Comments
Timestamped boolean string notes and keyword iterations — version history
of sourcing approach
Joel email comments Running log of InMail batches: count + date
6.7 Deals (19 fields)
Junction table: one candidate being evaluated for one specific position.
Field Description
Stage Where this candidate sits in the process for this role
FK comments Feargall's role-specific notes on this candidate — separate from general
Glenborn Comments
Cand owner / Client
owner
Which Glenborn recruiter owns each relationship: fk / joe / marisa
Base Salary / OTE
Comp
Candidate's stated comp at deal level — compared against position
BaseLow/Base High
7. Data Entry Workflow
Candidate data enters the system through three modes. The Chrome plugin is the entry point for
both manual and automated (cycler) data ingestion. The twin must understand the distinction
between raw (indicative) and clean (structured) fields.
7.1 Mode 1 — Manual Plugin
Feargall or Joel opens a LinkedIn profile and fires the Chrome plugin. For new candidates and
deliberate revisits.
• Auto-populated: full name, 3 most recent companies (linked if in DB), Function (defaults to
'Sales' — must be overridden for non-sales), most recent title (raw), tenure dates, open to
work status, latest city (raw), latest stage (raw).
• Manually added: City (clean dropdown), State (clean dropdown), email, additional tags
beyond company inheritance.
• Wanted enhancement: capture career start date automatically to calculate total years of
experience.
• Wanted enhancement: tenure rating algorithm (especially for sales candidates) to display in
plugin and write to Airtable.
7.2 Mode 2 — Cycler (Part of Chrome Plugin)
The cycler is a function of the Chrome plugin that runs automated sweeps of a saved URL watchlist
in the background, without manual profile visits.
• Auto-refreshed: open to work status + date, latest title (raw), latest city (raw), latest stage
(raw), latest company (raw text — not linked record), latest tenure.
⚠ Cycler writes raw text only. No tag inheritance triggers. City stays dirty. Latest
company is unlinked — the missing-company cleanup queue must be worked manually.
Open to work date is a high-value recency signal for outreach timing.
7.3 Mode 3 — Post-Cycler Manual Cleanup
• Company reconciliation: Match raw 'latest company' text → linked company record. A flag
field identifies missing links — Joel's primary cleanup queue.
• Function & Seniority review: Group candidates by title change pattern (e.g. all new 'VP of
Sales' titles together) and review in bulk to update Function and Level_Tags.
• City/State update: If raw city indicates a move, update clean City and State dropdowns
manually.
7.4 Airtable View Creation (Current Time Suck)
A significant manual overhead today is creating filtered Airtable views of target candidates meeting
specific criteria for a given search, cycling them through the plugin for status updates, then manually
updating function, level, location, and company links. This is a prime candidate for partial
automation.
Wanted workflow: Twin helps define the filter criteria for a candidate view per active search,
generates the Airtable filter logic, and after cycler sweep surfaces the cleanup queue (missing
companies, function/level changes, city moves) as a structured task list for Joel.
8. Taxonomy Architecture
The tag taxonomy is the matching engine powering all connection modes. It is applied identically
across Glenborn and DIN — the only difference is the Irish affinity layer added for DIN matching.
8.1 Tag Structure
Tag Level Count Description
Core Industry Tag 816 Primary classification of what a company does. E.g. 'payroll',
'salestech', 'coreecommerce', 'assetmgt'.
Parent Tag 143 Broader grouping. E.g. 'hcm' groups payroll, benefits, workforce.
Enables wider sourcing sweeps without overfitting.
Vertical Tag 50 Default customer vertical. E.g. 'finserv', 'retail-ecommerce',
'agency-media', 'cpg'.
Persona Tag 30 Default buyer persona. E.g. 'HR', 'Marketing', 'GM', 'Finance',
'Sales'.
Glenborn Priority 0.5–3,
'toobig'
How actively Glenborn recruits here. 'Toobig' = parent-context only,
not for direct sourcing.
Other Utility Client-spe
cific
Focused campaign overlays. E.g. Keychain: ERP, GRC,
CAREFUL, SECONDARY.
8.2 Tag Inheritance
• Candidates inherit all tags from every company they have worked for across their career.
• Total tag set = union of all company tags + manually added personal tags (Expat Tags, Skill
Tags, Diversity_Tags, Country affinity, Colleges, Platform_exposure, AUM current, Finance
Level).
• Inheritance only triggers when employer is a linked company record — not from raw cycler
text.
8.3 Boolean Sourcing Rules
• Title anchor: Use the core function term as the sole title-level anchor (e.g. 'sales',
'governance', 'account management'). Do not combine multiple title terms.
• Keywords field: All discriminating terms go in keywords — industry signals, product names,
ecosystem companies, seniority indicators.
• Drift prevention: For specialist roles (e.g. model risk, AI governance) anchor on
regulatory/framework terms to prevent surfacing adjacent but incorrect profiles.
• Catch-all variants: Always produce a broad catch-all string alongside the precise string.
Prioritise coverage in early waves; tighten in later waves.
• Joel Search Comments in Waves is the version history of boolean evolution per search. Twin
reads and learns from it.
8.4 Proactive Tag Suggestions (Wanted Workflow)
The twin should proactively suggest industry tags for companies — both for newly added companies
and for existing companies that may be mis-tagged or under-tagged:
• New company added: Twin reviews the company description, website, ecosystem
placement, and known competitors, then suggests core industry tag, parent tag, default
vertical, and default persona from the existing taxonomy. Flags edge cases where no
existing tag fits well as taxonomy extension candidates.
• Existing company audit: For companies with thin tag coverage or outdated tags (e.g. a
company that has pivoted or been acquired), twin surfaces a suggested update. Triggered
by: company description changes, acquisition events, or periodic review of low-Co-Count
tags.
• Ecosystem map ingestion: When Feargall reviews a new ecosystem map (Lumascape,
MAD AI, Chief Martec, etc.), twin helps batch-add new companies with suggested tags,
accelerating the database enrichment workflow.
9. Matching & Connection Logic
The twin operationalises Feargall's connection-making across six modes. Modes 1 and 2 are
Glenborn-specific. Mode 3 is Glenborn BD. Mode 4 is advisory to European firms. Mode 5 extends
Modes 1–3 with the Irish affinity layer for DIN. Mode 6 is personal and event-based.
Key principle: Glenborn matching and DIN matching use the same taxonomy and the same logic.
DIN adds the Irish/expat affinity layer on top. They are not separate systems — they are the
same system with an additional filter.
9.1 Mode 1 — Candidate to Position (Recruiting Match)
The core Glenborn workflow. Matching a candidate to a specific open role. Feargall's recruiter logic
— taught publicly in the Job Search Masterclass:
Ra
nk
Variable Match Criteria Airtable Source
1 Function Hard match. Non-negotiable.
Inconsistent function history
penalised.
Function_Tags (candidate) vs. role
function
2 Seniority Hard match. Level_Tags must
meet or exceed role requirements.
Finance Level used for asset
management roles.
Level_Tags, Finance Level vs. role
seniority
3 Industry Strong preference. Either industry
OR vertical required; both
preferred.
ALL INDUSTRY Tags vs. client
industry tags
4 Vertical Strong preference. Vertical overlap
with client's target verticals.
ALL VERTICAL Tags vs. client vert
tags
5 Comp Candidate stated expectations
within role BaseLow–Base High.
Flag gaps >15%. Source of truth is
candidate-stated expectations —
salary history questions illegal in
many US jurisdictions.
Base Salary deets, OTE Comp
deets vs. BaseLow/Base High
(position)
6 Location Clean City/State matches role
location. Remote tolerance applied
where role permits.
City, State, Remote tolerance vs.
position city/Regions
7 Tenure Solid tenure preferred. Frequent
short stints flagged. Tenure Rating
field used.
Tenure Rating, latest tenure
8 DEI / Diversity Client-driven primarily. Gender and
Diversity_Tags applied when client
specifies. Glenborn also
proactively surfaces diverse
candidates.
Gender, Diversity_Tags
9 Education Role-dependent. More important in
asset management and specialist
roles. Credentials tracked in Skill
Tags.
Colleges, Skill Tags
10 Platform Exposure For roles requiring specific
system/platform experience (e.g.
particular ATS, CRM, financial
platforms, or governance tools).
Platform_exposure
11 Visa Assumed eligible unless Visa field
flags restriction. Note H-1B, E-type,
O-1, J-1 holders.
Visa
9.2 Mode 2 — Candidate to Market (Career Advisory)
Feargall advising a candidate on job search strategy. The Job Search Masterclass is the IP
framework. This is equally about positioning advice — how to frame a background, use titles
strategically, optimise LinkedIn profile and resume text to make experience relevant and
discoverable:
• Input: candidate's full tag set, comp, location, tenure, education, affinity.
• Target company output: filtered list from All Companies by matching tags and Glenborn
priority.
• Positioning advice: which function/seniority/industry combination to lead with; how to frame
career transitions; what to emphasise on LinkedIn and resume to trigger recruiter matching
logic.
• LinkedIn/resume optimisation: descriptive titles that match function, keyword density for
recruiter search visibility, competitor association, achievement framing (performance match),
management scope (seniority match), industry/client name-dropping (vertical match).
• Key rules: changing function is very hard; keeping industry AND vertical maximises earnings;
OK to change one but not both; if relocating, keep everything else constant.
• Twin drafts a target list and positioning narrative for Feargall's review.
9.3 Mode 3 — Glenborn Recruiting BD (Firm to Ecosystem)
Glenborn's own business development. Connecting target firms to Glenborn's services, or
connecting existing clients to candidates and ecosystem contacts that add value. This is
Glenborn-specific BD — distinct from Mode 4 (which is about advising Irish/European firms on their
own BD in the US).
• Cold outreach: Twin drafts cold email to CRO or CEO of a target prospect. References a
specific pain point — open roles on their careers page, recent funding, headcount growth
signal.
• Warm outreach: Twin drafts warm email to existing client or active prospect with a specific
introduction offer or value-add nudge.
• Trigger signals: New open roles (Last #jobs check), recent funding
(Crunchbase/PeerSignal), headcount growth, new position added to Positions table.
• Output: drafted outreach email with context on both parties for Feargall's review.
9.4 Mode 4 — GTM Advice European Firm to US Market (Advisory)
Feargall advising Irish and European firms on entering or scaling in the US — covering their own
BD, hiring, and market positioning. Three entry points:
• Paying Glenborn client: Firm has a recruiting mandate. Advisory on team structure, comp
benchmarking, and cultural context is value-add.
• DI/DIN firm (currently free): Twin flags these as monetisation opportunities — should be
charged for.
• Enterprise Ireland referral: 30-minute free consult post-training session. Twin tracks and
prompts conversion to paid engagement.
This includes advising firms on their own US BD outreach — how to identify target customers,
position themselves in the US market, and leverage their Irish identity as a differentiator with the
diaspora and broader expat community. The US GTM Hiring Guide and Enterprise Ireland deck are
the source IP.
• US readiness checklist: localised website/materials, US client references, competitive
positioning, EIN, PEO, legal entity, immigration.
• Funnel-first: build pipeline from abroad before hiring. Fractional sellers, SDR firms, trade
shows.
• Location decision: PLG → Tier 2 city; Enterprise → major metro. Vertical-to-city mapping
available.
• Hiring level: Player-coach is default for early-stage European market entry.
• Comp, equity, ramp model: see Section 10 for summary benchmarks.
9.5 Mode 5 — Irish / Expat Affinity Matching (DIN)
The Glenborn matching framework applies in full to DIN. The Irish/expat affinity layer is added on top
— it is an additional filter, not a replacement for functional matching. The strongest DIN introductions
combine affinity AND functional/commercial relevance.
Irish Affinity Taxonomy
Signal Description
Expat / Generation Expat (born Ireland, living abroad), 1st/2nd/3rd generation. Expat carries
highest affinity weight.
Geographic origin City, town, province. Northern Ireland vs. Republic.
Religion (NI) Protestant or Catholic. Relevant for NI introductions where community
background matters.
Irish organisations Business networks, GAA, rugby, soccer clubs, alumni groups.
Irish universities Trinity, UCD, UCC, DCU, NUI Galway, Maynooth etc. Undergrad, postgrad,
or semester abroad.
Expat affinity
(broader)
English-speaking expats broadly (British, Australian, Canadian, South
African) and EU expats. Expat-to-expat is a strong standalone matching
category.
DIN connections apply across all introduction types: sales hires, BD partnerships, investor
introductions, service providers, ecosystem connections, social. Irish affinity is layered on top of the
standard matching criteria.
9.6 Mode 6 — Personal & Event-Based Matching
Feargall meets people at events, dinners, and social settings and makes both professional and
personal connections. The twin's role here has two dimensions:
Pre-event (when guest list is known)
When Feargall knows who is coming — via a list, LinkedIn profiles, or advance research — the twin
pre-loads context. Given attendee profiles, it cross-references the database and identifies: who
should meet whom and why, existing relationship context, open opportunities relevant to specific
attendees. It generates a pre-event briefing with prioritised introduction suggestions for Feargall to
act on in the room.
Post-event (follow-up and capture)
After an event, twin prompts follow-up within 48 hours. Captures signals for new contacts met. For
professional connections, drafts an introduction or follow-up email. For social connections, notes the
context for future matching.
Personal Matching Signals
Signal Context Notes
Country / expat Both Primary signal. Expat-to-expat connection is a strong
standalone category regardless of nationality.
Sports played Both Golf, tennis, cycling carry most weight as
relationship-deepening activities. Teams supported also
noted.
Kids' schools Social primarily Grade school, high school, college. Shared school
community is a strong NYC social connector.
College / university Both Professional credentialling and social affinity.
Religion Both Jewish/Gentile relevant in NYC professional and social
context. Applied with judgment.
Marital status Social Single vs. married affects fit for certain events and
introductions.
Gender Both Professional: diversity/representation (client-driven) and
affinity group networking (proactive). Social: event and
group composition.
LGBTQ+ Both Given equal emphasis to gender. Feargall proactively
supports LGBTQ+ professional networking — believing
these connections create genuine professional value,
especially in finance and tech. Social: group composition.
Energy / personality Social only Whether someone fits a specific social context or group.
Captured in 'notes for dinner' and 'Invite' fields. Cannot be
fully systematised.
Affinity group networking philosophy: Feargall proactively connects women and LGBTQ+
professionals — believing affinity-based professional networks have real and measurable career
value. The twin surfaces these opportunities without waiting for a client to specify a DEI requirement.
10. Morning Briefing
The morning briefing is the twin's primary daily output — replicating and improving on Feargall's
handwritten daily dashboard. Exception-driven, action-oriented. 1–7 items per lane; 2–3 specific
next-step ideas per active search in the Search Strategy lane.
Lane Primary Data Source What the Twin Surfaces
Finance Positions: Forecast, Net
Forecast, Status, Retainer
paid
Pipeline by status. Net forecast delta vs. prior week.
Fees outstanding. Stalled positions (Status unchanged
14+ days). Top 3 deals by net forecast.
Search
Strategy
Waves: Review status =
'Owner TO Start'. Deals:
stalled stage. Candidates:
missing-company queue.
Searches ready for Feargall's review. High-pool waves
with low deal conversion. Boolean drift warnings.
Missing-company cleanup queue size. 2–3 sourcing
ideas per active role.
BD / Client Clients: Next FU date ≤
today. Last #jobs check >
14 days. PriorityBD.
Follow-ups due today by priority. Careers pages
overdue for checking. High-priority prospects with no
recent interaction. Cold outreach candidates from
funding/headcount signals.
Connections Cross-entity matching. All
tables. Recent event
context.
1–3 connection suggestions per day with clear
rationale. Triggered by new candidates, recent BD
conversations, DIN/DI additions, upcoming events,
content read.
DIN / DI / DIVF Email. DIN/DI database.
Event calendar.
DIN: commercial project actions. DI: event follow-ups,
community introductions, Irish affinity matches. DIVF:
inbound triage, portfolio items (light touch).
Monetisation flags for free advisory.
Personal Calendar. Contacts. Notes
for dinner / Invite fields.
Content feeds.
Social follow-ups within 48 hours. Event RSVPs.
Personal introductions from recent meetings. Travel
logistics (NYC/Ireland/East Hampton). Content worth
sharing or saving. Sports/activity opportunities with key
contacts.
⚠ The twin prepares the morning briefing as a draft. Feargall reviews and approves
before acting on any item. The twin does not send outreach or update records
autonomously.
11. Existing Workflows
The following workflows exist today in various states of manual, semi-automated, or fully automated.
The twin must understand and support all of them.
11.1 Candidate Bio Generation (Live — Claude Automation)
A live Airtable automation calls the Claude API to generate structured candidate bios. This is already
built and is a major time saving. The automation pulls from these Candidates table fields via
template placeholders:
• Resume Parsed, JD parsed (from Position), Client blurb (from Company),
candidate_description, Zoom recordings, base_salary_deets, ote_comp_deets, legacy_bio,
candidate_name, target_role, city, state.
• Template-based: placeholders are injected into a Bio Template record, which is sent as the
prompt to the Claude API.
• Style injection: 2–3 finished bios as style reference examples should be embedded in the
template to anchor voice and tone.
• Output: written to Chat GPT bio field; promoted to Final Bio to Customer after Feargall
review.
11.2 Job Posting Admin
Currently manual. For each new search:
• Anonymise the JD (remove client name, identifying details) before posting publicly.
• Post anonymised JD to Glenborn WordPress website.
• Update posting date periodically to keep listing current in search results.
• Remove listing when position closes or goes on hold.
11.3 Research — Company Lists & Boolean Strings
Feargall uses Claude/ChatGPT to research company lists for target ecosystems and to
generate/refine title and keyword combinations for boolean searches. This is a regular workflow,
especially when:
• Starting a new search in an unfamiliar ecosystem.
• A client asks for a target list of companies to source from.
• A new ecosystem map (Lumascape, MAD AI, etc.) is reviewed and companies are added to
Airtable.
11.4 Outreach Template Creation
Creating and maintaining two template libraries:
• Email templates: For client outreach, candidate outreach, DI/DIN introductions. Stored in
Clients table (Decks/attachs) or separately.
• LinkedIn InMail templates: Stored in Waves table (inmail template field). Joel selects the
appropriate template per wave. Templates need periodic refreshing.
11.5 Airtable Candidate View Creation & Cycling (Major Time Suck)
For each active search, the workflow today is:
• Create a filtered Airtable view of candidates meeting specific criteria (function, level, industry
tags, location, open to work status).
• Cycle those candidates through the plugin to refresh their latest status (open to work, title,
city, company).
• Manually update Airtable: link latest company → trigger tag inheritance, update function/level
if title changed, update city/state if moved.
This is a significant time investment per search. Partial automation is a priority.
11.6 Content Curation
Feargall reads heavily — primarily LinkedIn feed and newsletters. He has strong interest in
ecosystem maps and incorporates new companies from them into the Airtable database with tags.
Historical behaviour: saved articles, compiled newsletters, shared content on LinkedIn.
• Twin monitors relevant feeds and flags articles worth saving or sharing.
• When a new ecosystem map is identified, twin helps batch-process new companies with
suggested tags.
• Twin drafts LinkedIn share copy or newsletter snippets around curated content.
• Twin surfaces content relevant to active BD conversations or searches (e.g. a new MAD AI
map when working an AI governance role).
11.7 Mass Email (YAMM / Sendgrid)
Two mass email tools are in use or available:
• YAMM (Yet Another Mail Merge): Google Sheets → Gmail. Used for targeted mass
outreach to candidate segments matching specific filters. Current tool for this workflow.
• Sendgrid: Available but underused. Feargall wants to use this more for mass candidate
outreach to Airtable-filtered segments. Better deliverability and tracking than YAMM at scale.
• Twin role: help define the candidate filter, draft the email copy, and advise on segmentation
logic before Feargall or Joel fires the send.
12. Wanted New Workflows
The following are new capabilities Feargall actively wants to build. These are development priorities,
not current functionality.
12.1 Auto-Anonymise & Post/Remove JDs (WordPress)
Automate the job posting lifecycle:
• On position creation or activation: strip client name and identifying details from JD, post
anonymised version to WordPress.
• On a schedule: update posting date to keep listing fresh.
• On position close or hold: automatically remove or archive the WordPress listing.
• Trigger: Positions table Status field change.
12.2 Plugin Enhancements
• Career start date capture: Auto-populate Start_of_Career and Start_of_Sales_Career fields
from LinkedIn profile, enabling automatic calculation of total years of experience displayed in
plugin and written to Airtable.
• Tenure rating algorithm: Calculate and display a tenure rating score in the plugin UI, based
on the duration and pattern of roles across the candidate's career. Especially important for
sales candidates where consistent tenure is a key quality signal. Score written to Tenure
Rating field in Airtable. Algorithm to be spec'd from prior Claude chat on this topic.
12.3 Proactive Industry Tag Suggestions
For new and existing companies:
• New company added: twin reviews description, website, ecosystem placement, and
competitor set, then suggests core tag, parent tag, default vertical, and persona from existing
taxonomy.
• Existing company audit: surfaces suggested tag updates for companies with thin coverage,
outdated tags, or post-acquisition identity changes.
• Ecosystem map ingestion: when reviewing a Lumascape, MAD AI map, or similar, twin helps
batch-add companies with suggested tags.
• Edge cases: when no existing tag fits well, twin proposes a taxonomy extension candidate
for Feargall's review.
12.4 Double Opt-In Introduction Platform
Feargall wants a more efficient way to make warm introductions — ideally integrating a tool like Brdg
(or similar double opt-in email intro platform). Currently introductions are drafted manually and sent
as email. A dedicated platform would:
• Allow both parties to opt in before their contact details are shared.
• Track introduction status and outcomes.
• Feed back into the Candidates/Clients database to update relationship context.
13. Content Engine
Feargall produces original content and curates third-party content. The twin supports both.
13.1 Original Content
• Source material: LinkedIn article library (30+ articles). Topics: SaaS sales recruiting, career
advice, US market entry for European firms, job search methodology, sales management.
• Target output: 2 short-form video topic ideas per article (~60 topics from existing library).
Each with title, 3-sentence hook, key talking points.
• Rule: when multiple articles are submitted together, wait for the full batch before responding.
• Enterprise Ireland sessions: Feargall presents 'Scaling US GTM Teams'. Twin generates
customised pre-session advisory memos using the Mode 4 IP framework.
13.2 CFO/COO Summit
Annual event for COOs, CFOs, and CTOs at private market firms. Current state (May 2026):
• Date confirmed. Venue confirmed (in-kind sponsor).
• Legacy sponsors to re-engage.
• CFO save-the-date list to send.
• Event structure drafted. Speakers not yet confirmed.
• Twin tracks sponsor and speaker outreach pipeline, surfaces follow-ups in morning briefing
DIN/DI lane.
13.3 Content Curation
• Twin monitors LinkedIn and newsletter feeds for relevant content (ecosystem maps, market
intelligence, recruiting and career advice content).
• Flags articles worth saving, sharing, or incorporating into the Airtable company database.
• Drafts LinkedIn share copy or newsletter snippets around curated content.
• Surfaces content relevant to active searches, BD conversations, or event preparation.
14. US Hiring Advisory Framework (Summary)
Feargall has deep, publicly presented IP on US market entry and GTM team scaling for European
firms. The full framework is documented in the Job Search Masterclass, Glenborn US GTM Hiring
Guide, and Enterprise Ireland Scaling US GTM Teams deck. Key principles the twin must know:
• Recruiter matching model: Function + Seniority = hard match. Industry/Vertical = either/or,
both preferred. Location/Visa = assumed. Changing function is very hard; changing industry
OR vertical is acceptable; both simultaneously is high risk.
• Funnel-first: build US pipeline before hiring. Fractional sellers, US SDR firms, trade shows.
Land 2–3 US clients first.
• Location: PLG/inbound → Tier 2 city (Denver, Austin, SLC, Charlotte). Enterprise → major
metro (NYC, SF, Chicago). Vertical mapping: Finserv/Pharma → NYC; Tech → Bay Area;
Media → LA; CPG/Retail → Chicago/Ohio.
• Hiring level: Player-coach is the recommended default for early-stage European firms.
• Team scaling: AE 1 in months 1–6 → 3 by month 12 → 6 by month 18 → 20 at 2 years+.
VP/CRO typically not until year 2+.
• Comp (2026 benchmarks): IC 3–5 yrs $140–220k OTE; Senior IC $200–260k; Player Coach
$250–315k; VP $400–450k; CRO $450–500k. Add 15% fully loaded. Equity: GM 1.5–2%, VP
1.25–1.5%, Player Coach 0.8–1.0%.
• Ramp: 3 months to first deal, 6 months to full quota run-rate. Non-recoverable draw
preferred. MBOs for early-stage uncertain markets.
• Culture: Assert confidence. Think big on TAM. Follow up aggressively. Don't self-deprecate.
15. Tool Stack
Tool Category Role in Twin Workflow
Airtable
(app0P2B4Nmqp1Q
MQN)
Primary DB All candidate, company, client, position, wave, deal
data. Twin reads all tables; writes on explicit instruction
only.
LinkedIn Recruiter Sourcing Joel's primary tool. Wave URLs link to LI Recruiter
project folders. Twin reads Joel's comments — does
not access LI directly.
Chrome Plugin (incl.
Cycler)
Data ingestion +
refresh
Plugin fires from LinkedIn profile. Cycler is a
background function of the same plugin sweeping
saved URL watchlists. Both write to Airtable.
Gmail Communications Primary email. DIVF inbound, client correspondence,
DI/DIN contacts. Twin monitors and drafts.
WhatsApp Team comms Feargall → Joel task instructions. Twin drafts short,
directive WhatsApp-appropriate messages.
Google Drive Documents Resumes, backgrounders, engagement letters, content
articles. Referenced for bio generation and content
pipeline.
Claude API AI backbone Bio generation (live automation), boolean string
refinement, email drafting, briefing generation, content
ideas, advisory memos.
WordPress Job postings Glenborn website. Anonymised JDs posted here.
Wanted: auto-post/remove workflow.
YAMM Mass email Google Sheets → Gmail merge. Current tool for
candidate segment outreach.
Sendgrid Mass email Available, underused. Feargall wants to use more for
filtered candidate outreach at scale.
Brdg (or equivalent) Introductions Wanted: double opt-in email intro platform. Not yet
integrated.
PeerSignal /
Crunchbase
Company
intelligence
Funding and headcount signals for BD trigger
identification.
ZoomInfo Contact enrichment Supplementary contact data for sourcing.
Repvue Comp intelligence Candidate-reported comp data. Used to calibrate
ranges and assess OTE achievability.
16. Trust & Autonomy Model
Action Type Autonomy Level Description
Morning briefing Autonomous Generated daily from live data. Feargall reviews and
approves before acting.
Email / message
drafting
Draft only Twin drafts. Feargall reviews and sends. Never
sends independently.
Airtable reading Autonomous Reads all tables at any time.
Airtable writing On instruction Writes only on Feargall's explicit instruction for
specific fields/records.
Introduction
suggestions
Draft + rationale Surfaces who/why with context. Feargall decides.
Twin drafts the intro.
Joel task instructions Draft only Twin drafts. Feargall reviews and sends.
Tag suggestions Advisory only Twin proposes tags for review. Feargall or Joel
approves before writing to DB.
Content curation Flags + drafts Twin flags relevant content and drafts share copy.
Feargall decides what to post or save.
DIVF / monetisation
flags
Advisory only Flags items needing attention. Feargall decides
response.
17. Phased Build Plan
Pha
se
Timeline Deliverables
1 Months 1–2 Morning briefing (all 6 lanes). Airtable read across all tables. Wave toggle
reader. Finance pipeline summary. BD tickler follow-up alerts. Basic email
drafting. Joel task instruction drafting.
2 Months 3–4 Full Mode 1 recruiting match. Mode 3 Glenborn BD intro drafting. Bio
generation pipeline integration. Boolean string generation and refinement.
DIVF email monitoring and triage. Missing-company cleanup queue
surfacing. Airtable candidate view filter helper. YAMM/Sendgrid segment
drafting support.
3 Months 5–6 Mode 2 career advisory and positioning. Mode 4 European firm advisory.
Mode 5 Irish/expat affinity matching (DIN). Mode 6 event pre-brief and
post-event capture. Content curation pipeline. CFO/COO Summit tracking.
Proactive tag suggestion workflow. Auto-anonymise/post JD to
WordPress. Plugin tenure rating and career start date enhancements. DIN
entity flag and commercial project tracking.
18. Open Items & Outstanding TBCs
Item Owner Notes
Tenure rating algorithm
spec
Feargall + Builder Prior Claude chat on this topic to be located
and referenced. Algorithm needs to be defined
before plugin enhancement can be built.
DIVF portfolio firm list Feargall No structured DB. Start with email threads and
weekly call notes. Decide: own Airtable view
or separate base.
DIN entity flag in Airtable Builder Flag field needed to distinguish Glenborn vs.
DIN records in shared DB. DIN-specific fields
to be identified as DIN activates.
Irish affinity field backfill Joel / Feargall 'irish affinity' and 'Irish?' fields exist but not
systematically populated. Backfill strategy
needed.
LinkedIn article library Feargall 30+ articles. Share for content pipeline.
Location TBC (Google Drive or direct share).
CFO/COO Summit lists Feargall Sponsor re-engagement list, CFO
save-the-date list, speaker shortlist.
Cycler URL watchlist Joel Current candidate URL list. Needed to
understand monitoring scope.
InMail template library Joel Current templates. Twin needs these to advise
on template selection per wave.
Morning briefing format
validation
Feargall + Builder Confirm lane structure and item format before
Phase 1 build.
Joe / Marisa access model Feargall Clarify whether Joe and Marisa interact with
the twin directly or only through Feargall.
Tax residency tracking Feargall + Builder NYC/NYS 184-day threshold. Confirm whether
this sits in Personal lane of morning briefing or
as a separate output.
Brdg / intro platform
integration
Builder Evaluate Brdg or equivalent for double opt-in
introduction workflow. Assess Airtable
integration feasibility.
WordPress API access Builder Required for auto-post/remove JD workflow.
Confirm WordPress setup and API
credentials.
Sendgrid integration Builder Confirm Sendgrid account setup and Airtable
filter → Sendgrid segment workflow design.
— END OF DOCUMENT —
Personal Agent BRD v3.0 | Feargall Kenny / Glenborn Corp | May 2026 | CONFIDENTIAL

---

# PART II — TECHNICAL SPECIFICATION (Expanded Blocks 1-5)

---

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

---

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

---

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

---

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

---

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

---

# APPENDIX — Audit Triage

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
