# Event Storming: AI-Driven Job Matching Platform for Palestine

Day 3 of the Agentic Software Engineering Bootcamp (Clean Architecture and DDD, practical system design).
Source: Annex A, Detailed Software Requirements Specification (SRS), Section 3 (FR-01 to FR-174).
Contexts: the 20 Bounded Contexts in 15 Domains from `01_Context_Map/Bounded Contexts.xlsx`, names used unchanged.

## 1. Summary

I ran the exercise as a facilitator would run it: Big Picture first, then Process Level, then mapping every event to its Bounded Context. Each step is written down below.

- **144 domain events** along a 10-phase timeline. **23 are pivotal.**
- **81 integration events**: another context reacts to each of them.
- **57 policies**, **29 hotspots** and **12 end-to-end flows**.
- **Traceability.** Every non-empty functional requirement is accounted for: 170 FRs are cited by at least one event, 2 are read models with no business event (FR-169, FR-170), and FR-47 and FR-48 are empty in the SRS. Section 9 has the full table.
- **Grounding.** Each event comes from an SRS requirement. Where the SRS leaves out a trigger, an actor or a negative outcome, the event's *Basis / Assumption* column names the assumption. 22 events and 16 policies carry one.
- **Biggest finding.** The SRS has no "apply for a job" or "hire" requirement in Section 3. Yet FR-116 and FR-121 measure applications, hiring rates and time-to-fill, and Section 4.1 describes an application interface. This is hotspot HS-01. It leaves a pivotal event and possibly a whole aggregate (Application) without an owner.
- **Second finding.** The events show 27 context-to-context flows that are not in the Context Map. Some are obvious, for example Job Posting → Job Search & Discovery (search cannot index postings without it) and Employer Verification → Job Posting (the Verified badge). Section 6 lists them as proposed Context Map additions.

### Deliverables (in `data/bootcamp-event-storming/`)

| File | What it is |
|---|---|
| `Event Storming.xlsx` | Sheets: **Domain Events** (the 14 requested columns, plus Timeline Phase and Basis / Assumption), **Policies**, **Hotspots**, **Event Flow** and **Traceability** (every FR). Arial, styled header row, frozen panes, filters, no formulas. |
| `Event Map.drawio` | Page 1 *Event Map by Bounded Context*: one horizontal swimlane per Bounded Context, grouped into Domain pools and ordered as in the workbook. Columns are the timeline phases, and each event's stickies are stacked top to bottom: actor or external system, command, aggregate, event, policy, read model, hotspot. Standard Event Storming colours, integration arrows on toggleable layers, and a legend. Page 2 *Big Picture Timeline*: every event by phase, pivotal events marked, plus all hotspots. |
| `report.md` | This report. |
| `event-storming-data.py`, `event-storming-build.py` | The single source for the workbook, the map and the tables in this report, and the builder that generates them. Run `python event-storming-build.py bounded-contexts-source.py <srs.txt> <out-dir> <stats.json>` with `event-storming-data.py` copied to `es_data.py` beside it. It needs openpyxl, and `<srs.txt>` comes from `pdftotext -layout` on the SRS. |
| `event-storming-report-template.md`, `event-storming-report-fill.py` | The narrative of this report, and the script that fills its tables from the same data. |

## 2. How the session was run

**Inputs read.** I read the SRS PDF in full (`pdftotext -layout`, Section 3, plus Sections 1 to 2 for actors and Section 4.1 for interfaces). I read the Bounded Contexts from `Bounded Contexts.md` and took the exact names from `bounded-contexts-source.py`, which generated `Bounded Contexts.xlsx`. The builder loads that file directly, so a misspelt context name fails the build.

**Step 1, Big Picture (chaotic exploration, then enforced timeline).**
- I walked the SRS section by section. For each requirement I asked: *what fact becomes true in the business when this happens?*
- Each fact became an orange sticky, written in the past tense in the users' language: "Employer Automatically Verified", not "verification API returns 200".
- I sorted the stickies into ten phases that follow the platform's life: set up, onboard job seekers, onboard employers, onboard partners, post jobs, match, search and notify, moderate, measure, close accounts.
- **Pivotal events** are the ones where the story changes hands or a state becomes irreversible (Section 3).
- **Hotspots** went up wherever the SRS was silent, conflicting or ambiguous (Section 5).

**Step 2, Process Level.** For every event I added:
- the **command** that causes it (blue), the **actor or external system** that issues it (yellow for people, light pink for systems and time), and the **aggregate** that decides it (pale yellow);
- the **policies** that react to it, written "whenever X, then Y" (lilac);
- the **read model** the actor needs to decide (green).

Where an event has no human trigger, the actor column says which policy issued the command (for example *Policy PO-09*). This makes automatic chains visible, such as *CV Uploaded → CV Parsed → CV Skills Standardised → Profile Prefilled → Match Scores Calculated*.

**Step 3, map to Bounded Contexts.**
- Each event has **exactly one owning context**: the one whose aggregate makes the decision.
- The Domain and Domain Type come from that context.
- **Consumer contexts** are every other context that reacts: explicitly, or through a policy that lives in that context or produces an event there. The builder derives this, so the Domain Events sheet and the map's arrows cannot drift apart.
- An event with at least one consumer is an **integration event**.

**Checks run by the builder.** The build fails on any of these:
- an unknown context or event key;
- a policy-issued event with no policy producing it;
- an FR with no event and no stated reason;
- malformed draw.io XML.

I also checked the outputs separately:
- In the drawio, every cell id is unique, every parent, source and target resolves, and no stickies overlap (the only overlaps are the deliberate phase separator lines over the pools).
- In the xlsx, every sheet uses Arial only, has frozen panes and a filter, and holds 0 formula cells.
- A rough PNG render of the map's geometry confirmed the lane, phase and sticky layout.

## 3. Big Picture: the timeline and its pivotal events

| Phase | Events | Pivotal events |
|---|---|---|
| 1. Set up the platform | 12 | - |
| 2. Onboard job seekers | 27 | EV-013 Job Seeker Registered, EV-017 Job Seeker Account Activated, EV-023 CV Uploaded, EV-024 CV Parsed |
| 3. Onboard and verify employers | 15 | EV-040 Employer Registered, EV-042 Employer Account Activated, EV-048 Employer Automatically Verified, EV-049 Automatic Verification Failed, EV-051 Employer Manually Verified, EV-053 Verified Employer Badge Granted |
| 4. Onboard partner job sites | 7 | EV-055 Partner Site Registered, EV-056 Partner API Key Issued |
| 5. Post and manage jobs | 25 | EV-064 Job Posting Published, EV-069 Job Posting Expired, EV-076 Partner Job Accepted, EV-078 Imported Job Posting Published |
| 6. Match and recommend | 10 | EV-087 Match Scores Calculated, EV-090 Candidate Shortlist Generated, EV-091 Job Recommendations Generated, EV-093 Candidate Recommendations Generated |
| 7. Search, engage and notify | 17 | - |
| 8. Administer and moderate | 10 | EV-116 User Account Banned, EV-119 Job Offering Suspended |
| 9. Measure and report | 19 | - |
| 10. Close accounts | 2 | EV-144 Account Deletion Requested |

**Why these events are pivotal.**
- *Job Seeker Registered*, *Account Activated*, *CV Uploaded* and *CV Parsed* move a job seeker from a stranger to someone the AI can match.
- *Employer Registered* and *Employer Account Activated* open the employer story. *Employer Automatically Verified*, *Automatic Verification Failed*, *Employer Manually Verified* and *Verified Employer Badge Granted* are the trust decisions. The failure branch hands work from the system to MoL staff.
- *Partner Site Registered*, *Partner API Key Issued*, *Partner Job Accepted* and *Imported Job Posting Published* are where external supply enters the platform.
- *Job Posting Published* and *Job Posting Expired* open and close the window in which a job can be matched.
- *Match Scores Calculated*, *Candidate Shortlist Generated*, *Job Recommendations Generated* and *Candidate Recommendations Generated* are the core domain's output, the reason the platform exists.
- *User Account Banned*, *Job Offering Suspended* and *Account Deletion Requested* are the irreversible or trust-critical exits.

## 4. Process Level: how the system reacts

The policies (full list on the **Policies** sheet) show four reaction patterns.

1. **The AI pipeline is all policies, no humans.**
   - Job seeker side: *CV Uploaded* → PO-05 → *CV Parsed* → PO-06 → *CV Skills Standardised* and *Low-Confidence Fields Flagged* → PO-07 → *Profile Prefilled From CV* → PO-09 → *Match Scores Calculated*.
   - Job side: *Job Posting Drafted* → PO-25 → *Job Description Analysed* → PO-10 → the same scoring step.
   - Then PO-11 ranks both directions, PO-12 builds the top-N shortlist, and PO-13 and PO-14 refresh recommendations.
   - The only human steps are the job seeker's review of low-confidence fields (FR-83, FR-84) and the employer's own filters (FR-92, FR-93).
2. **Verification is automatic with a human fallback.** PO-18 → PO-19 → PO-20 checks government records. On failure, PO-21 puts the employer in the MoL pending queue, PO-22 turns MoL approval into *Employer Manually Verified*, and PO-23 grants the badge.
3. **Partner intake is an anti-corruption pipeline.** PO-29 to PO-32 validate, map, accept, tag and publish. PO-33 applies partner updates to the posting by job ID. PO-34 logs and audits everything (FR-28, FR-36, FR-101).
4. **Generic contexts react to everything.** PO-16 (Notification), PO-38 (Activity Tracking), PO-44 (admin audit) and PO-51 (access log) subscribe to many events. They are conformist downstreams: the domain contexts decide what happened, and these contexts only deliver, record or log it.

**Time is an actor.**
- Deadline auto-close (PO-27), weekly recommendations (PO-15) and the pull-import schedule (PO-35) are time-triggered.
- So are retention purge (PO-39), reporting periods (PO-40 to PO-42), token expiry (PO-37) and monitoring collection.
- The map draws these triggers as light-pink "Time (scheduler)" stickies.

## 5. Hotspots

Each hotspot is a question for the MoL/PEF product owners before design starts. The **Hotspots** sheet has why each one matters, its SRS references and its related events.

| ID | Hotspot | SRS |
|---|---|---|
| HS-01 | There is no 'apply for a job' requirement in Section 3, yet FR-116 tracks 'applications', FR-121 measures application rates, hiring rates and time-to-fill, and Section 4.1 lists a 'job search and application interface', a 'dashboard for tracking applications' and guests prompted to log in 'when they attempt to apply for a job'. Is applying (and recording a hire) in scope, and in which context? | FR-116, FR-121, FR-126; Section 4.1 (User Interfaces) |
| HS-02 | Are FR-40 'approve pending employer registrations' and FR-16 'MoL manual verification' one decision or two? | FR-16, FR-17, FR-40 |
| HS-03 | What can an unverified employer do? Can it publish jobs, see matched candidates and shortlists before verification? | FR-15, FR-17, FR-20, FR-54 |
| HS-04 | What happens if MoL also cannot verify an employer? Is there a rejection, an appeal, a notification? | FR-16 |
| HS-05 | Which channel activates a job seeker: mobile OTP (FR-02), email or mobile (FR-03), or email verification (FR-49)? Are both required? | FR-02, FR-03, FR-49 |
| HS-06 | Who owns corrected CV data: Document Intelligence (FR-84) or Job Seeker Profile (FR-07)? Do corrections feed back to improve parsing? | FR-05, FR-07, FR-84 |
| HS-07 | When does matching run: on every profile or posting change, in a nightly batch, or on demand? Do new weights (FR-78) and thresholds (FR-75) re-score existing matches? | FR-70, FR-71, FR-75, FR-78 |
| HS-08 | How do the admin minimum match threshold (FR-75) and the employer minimum qualification threshold (FR-92) combine? | FR-75, FR-92 |
| HS-09 | 'Shortlist' means three things: the system top-100 (FR-72), the employer's own shortlist (FR-20) and the talent pool 'add to shortlist' (FR-96). | FR-20, FR-72, FR-96 |
| HS-10 | FR-68 lists statuses draft, active, paused, expired, archived, but FR-45 suspends or removes postings and FR-31 closes, deletes or deactivates them. Which status do those map to? | FR-31, FR-45, FR-68, FR-69 |
| HS-11 | Are 'auto-close at deadline' (FR-55) and 'expiration' (FR-58) the same event? What does renewal reset (deadline, matches, shortlists)? | FR-55, FR-58 |
| HS-12 | What is a 'targeted' job posting (FR-57)? Targeted at whom, and who decides? | FR-57 |
| HS-13 | Who approves a partner job site? FR-97 integrates sites 'based on recommendations by MoL and PEF', and FR-26 offers a sandbox. Is MoL/PEF approval and a passed sandbox test required before a key is issued? | FR-22, FR-23, FR-26, FR-97 |
| HS-14 | How is a duplicate job defined (FR-27), across partners and against employer-posted jobs? | FR-27, FR-99 |
| HS-15 | Can a partner update or reopen a posting that MoL suspended (FR-31 vs FR-45)? | FR-31, FR-45 |
| HS-16 | Which jobs are pushed out to partner sites (FR-100 push export), and does the employer consent? | FR-100 |
| HS-17 | Who is the employer behind a partner job? Can partner jobs get the Verified badge, reverse matches and shortlists when the employer is not on the platform? | FR-30, FR-72, FR-77 |
| HS-18 | Does a 'private' profile (FR-10) take the job seeker out of matching and candidate recommendations, or only out of public view? How does it combine with the public URL (FR-11)? | FR-10, FR-11, FR-94 |
| HS-19 | What survives account deletion (FR-10) given activity retention (FR-118), the admin audit log (FR-41) and the government data-exchange audit (FR-108)? | FR-10, FR-41, FR-108, FR-118 |
| HS-20 | Does a deactivation or deletion request take effect immediately, or does an administrator approve it? | FR-10, FR-39 |
| HS-21 | When are government identity and credential checks run (FR-104 to FR-107 are SHOULD), are they mandatory, and what happens when the government systems are unavailable? | FR-104, FR-105, FR-106, FR-107 |
| HS-22 | Where does 'user satisfaction' for matching (FR-129) come from? No feedback-on-match event exists in the SRS. | FR-129 |
| HS-23 | What are the semantics of ban, deactivate and suspend (FR-39, FR-45)? Are they reversible, and what does the user see? | FR-39, FR-45 |
| HS-24 | FR-119 'MOL Life dashboard' (read: live) links current logins to user profiles. Which roles may see who is online? | FR-119, FR-51 |
| HS-25 | How are weekly recommendations (FR-151) delivered: email, in-app or both, and do they honour notification preferences (FR-145, FR-153)? | FR-145, FR-151, FR-153 |
| HS-26 | Which events qualify as 'essential' for SMS (FR-158) beyond registration codes and password reset (FR-156)? | FR-156, FR-158, FR-160 |
| HS-27 | When an administrator adds a job seeker or employer (FR-38), how is the account activated and how is consent captured? | FR-38, FR-02, FR-14 |
| HS-28 | Recommendations use 'platform activity' and 'similar user behaviours' (FR-85, FR-87). Is consent needed for behaviour tracking? | FR-85, FR-87, FR-116 |
| HS-29 | How do taxonomy changes (FR-43, FR-44) reach skills already standardised in profiles and postings? | FR-43, FR-44, FR-82 |

## 6. How the events split across the Bounded Contexts

| Domain (type) | Bounded Context | Events owned | Integration events emitted | Events consumed from other contexts |
|---|---|---|---|---|
| AI Job Matching & Recommendation (Core) | Matching | 6 | 4 | 18 |
| AI Job Matching & Recommendation (Core) | Recommendation | 6 | 5 | 11 |
| AI Job Matching & Recommendation (Core) | Document Intelligence (CV & Job Ad Analysis) | 5 | 4 | 6 |
| Job Seeker Profile (Supporting) | Job Seeker Profile | 14 | 12 | 10 |
| Employer Management & Verification (Supporting) | Employer Account & Company Profile | 4 | 2 | 8 |
| Employer Management & Verification (Supporting) | Employer Verification | 6 | 4 | 4 |
| Job Posting & Discovery (Supporting) | Job Posting | 12 | 12 | 11 |
| Job Posting & Discovery (Supporting) | Job Search & Discovery | 5 | 5 | 13 |
| External Job Source Integration (Supporting) | Partner Job Integration | 17 | 5 | 5 |
| Government Data Integration (Supporting) | Government Data Gateway | 5 | 4 | 3 |
| Skills & Occupation Taxonomy (Supporting) | Skills & Occupation Taxonomy | 2 | 2 | 1 |
| Labour Market Intelligence (Supporting) | Activity Tracking | 2 | 1 | 13 |
| Labour Market Intelligence (Supporting) | Labour Market Analytics | 5 | 2 | 2 |
| Platform Administration (Supporting) | Administration & Moderation | 10 | 8 | 3 |
| Identity & Access Management (Generic) | Identity & Access | 14 | 6 | 8 |
| API Management (Generic) | Partner API Access | 4 | 3 | 0 |
| Notification (Generic) | Notification | 10 | 0 | 16 |
| Content Management (Generic) | Content & Help Center | 5 | 0 | 2 |
| Reporting & BI Tooling (Generic) | Report Builder | 7 | 1 | 1 |
| Platform Monitoring (Generic) | System Performance Monitoring | 5 | 1 | 1 |

**Observations.**
- **Partner Job Integration (17 events)** and **Job Seeker Profile and Identity & Access (14 each)** are the busiest lanes.
  - Partner integration is a rich, mostly automated pipeline. It deserves its own team, and its Anti-Corruption Layer role in the Context Map is confirmed.
- **Matching** owns only 6 events but has the most inbound integration (it consumes 18 other events).
  - That is the signature of a core domain: everything else feeds it.
  - Its interface (profile vector, job vector, standardised skills) must be designed first.
- **Notification (consumes 16)** and **Activity Tracking (consumes 13)** are fan-in contexts. This confirms the "all contexts → Notification" relationship.
  - The map puts their arrows on a separate, hidden layer so the domain flows stay readable.
- **Skills & Occupation Taxonomy** emits only 2 events but is upstream of nearly everything through its Published Language.
  - The open question is how taxonomy changes reach data that is already coded (HS-29).
- **Partner API Access** emits but never consumes. That is consistent with an Open Host Service you adopt rather than build.

**Flows the events need that the Context Map does not show.** The Context Map is an input and was not edited. These are proposed additions for whoever owns it. Arrows into Notification and Activity Tracking, and flows out of Identity & Access, are left out because the Context Map already covers them as cross-cutting.

| Upstream (publisher) | Downstream (consumer) | Events |
|---|---|---|
| Administration & Moderation | Employer Account & Company Profile | EV-114 Core Entity Added by Administrator |
| Administration & Moderation | Identity & Access | EV-115 User Account Approved; EV-116 User Account Banned; EV-117 User Account Deactivated by Administrator; EV-118 Account Credentials Reset by Administrator |
| Administration & Moderation | Job Seeker Profile | EV-114 Core Entity Added by Administrator |
| Document Intelligence (CV & Job Ad Analysis) | Job Posting | EV-063 Job Description Analysed |
| Employer Account & Company Profile | Employer Verification | EV-045 Company Document Uploaded |
| Employer Account & Company Profile | Identity & Access | EV-040 Employer Registered |
| Employer Verification | Administration & Moderation | EV-049 Automatic Verification Failed |
| Employer Verification | Employer Account & Company Profile | EV-052 Employer Verification Rejected; EV-053 Verified Employer Badge Granted |
| Employer Verification | Government Data Gateway | EV-046 Employer Verification Requested |
| Employer Verification | Job Posting | EV-053 Verified Employer Badge Granted |
| Employer Verification | Job Search & Discovery | EV-053 Verified Employer Badge Granted |
| Job Posting | Administration & Moderation | EV-072 Job Status Change Recorded |
| Job Posting | Document Intelligence (CV & Job Ad Analysis) | EV-062 Job Posting Drafted; EV-065 Job Posting Edited; EV-078 Imported Job Posting Published |
| Job Posting | Job Search & Discovery | EV-064 Job Posting Published; EV-065 Job Posting Edited; EV-066 Application Deadline Extended; EV-067 Job Posting Visibility Changed; EV-068 Job Posting Paused; EV-069 Job Posting Expired; EV-070 Job Posting Renewed; EV-071 Job Posting Archived; EV-078 Imported Job Posting Published; EV-121 Job Posting Taken Down by Moderation |
| Job Posting | Labour Market Analytics | EV-072 Job Status Change Recorded |
| Job Posting | Partner Job Integration | EV-064 Job Posting Published |
| Job Posting | Recommendation | EV-067 Job Posting Visibility Changed |
| Job Search & Discovery | Partner Job Integration | EV-106 Job Posting Viewed |
| Job Search & Discovery | Recommendation | EV-102 Job Search Performed; EV-103 Job Added to Interested List |
| Job Seeker Profile | Document Intelligence (CV & Job Ad Analysis) | EV-023 CV Uploaded |
| Job Seeker Profile | Government Data Gateway | EV-021 Onboarding Level 2 Completed; EV-032 Supplementary Document Uploaded |
| Job Seeker Profile | Identity & Access | EV-013 Job Seeker Registered; EV-143 Account Deactivation Requested; EV-144 Account Deletion Requested |
| Job Seeker Profile | Recommendation | EV-030 Job Preferences Set; EV-034 Profile Visibility Changed; EV-143 Account Deactivation Requested; EV-144 Account Deletion Requested |
| Labour Market Analytics | Skills & Occupation Taxonomy | EV-127 Skill Gap Identified |
| Matching | Employer Account & Company Profile | EV-089 Candidates Ranked for Job Posting; EV-090 Candidate Shortlist Generated |
| Matching | Job Search & Discovery | EV-088 Jobs Ranked for Job Seeker |
| Partner Job Integration | Administration & Moderation | EV-085 Partner Job Change Audited |

Every Context Map relationship has at least one event flowing along it. The exceptions are the three cross-cutting rows, which are realised by many events: Identity & Access to all contexts, all contexts to Notification, and Activity Tracking to Recommendation (now carried by *User Activity Recorded* through PO-13).

## 7. Event flows (end to end)

The **Event Flow** sheet lists each flow step by step, with the owning context and a flag wherever the flow crosses a context boundary.

| Flow | Steps | Contexts crossed | Events in order |
|---|---|---|---|
| FL-01 Job seeker onboarding to first match | 17 | 11 | Job Seeker Registered → Activation OTP Issued → SMS Sent → Job Seeker Account Activated → Onboarding Level 2 Completed → CV Uploaded → CV Parsed → CV Skills Standardised → Low-Confidence Fields Flagged → Profile Prefilled From CV → Parsed CV Corrected → Job Seeker Profile Updated → Job Preferences Set → Match Scores Calculated → Jobs Ranked for Job Seeker → Job Recommendations Generated → In-App Notification Delivered |
| FL-02 Employer registration and verification | 14 | 10 | Employer Registered → Employer Activation OTP Issued → SMS Sent → Employer Account Activated → Company Profile Completed → Company Document Uploaded → Employer Verification Requested → Employer Registry Record Checked → Government Data Exchange Audited → Automatic Verification Failed → Pending Employer Registration Approved → Employer Manually Verified → Verified Employer Badge Granted → Email Notification Sent |
| FL-03 Employer job posting to shortlist | 12 | 8 | Job Posting Drafted → Job Description Analysed → Job Posting Published → Job Status Change Recorded → Match Scores Calculated → Candidates Ranked for Job Posting → Candidate Shortlist Generated → Candidate Recommendations Generated → In-App Notification Delivered → Candidate Search Performed → Job Seeker Profile Viewed → Candidate Saved to Talent Pool |
| FL-04 Partner onboarding and job push | 15 | 7 | Partner Site Registered → Partner API Key Issued → Partner Data Mapping Configured → Partner Sandbox Integration Validated → Partner Job Received → Partner Job Mapped to Platform Schema → Partner Job Accepted → Source Attribution Tagged → Imported Job Posting Published → Sync Log Entry Recorded → Partner Job Change Audited → Job Description Analysed → Match Scores Calculated → Jobs Ranked for Job Seeker → Job Recommendations Generated |
| FL-05 Partner job update and withdrawal | 7 | 4 | Partner Job Update Synced → Application Deadline Extended → Sync Log Entry Recorded → Partner Job Withdrawn → Job Posting Archived → Job Status Change Recorded → Partner Job Change Audited |
| FL-06 Job posting lifecycle to expiry and renewal | 7 | 0 | Job Posting Published → Job Posting Edited → Job Posting Paused → Job Posting Expired → Job Posting Renewed → Job Posting Archived → Job Status Change Recorded |
| FL-07 Job search with saved-search alert | 9 | 7 | User Signed In → Job Recommendations Generated → Job Search Performed → User Activity Recorded → Job Added to Interested List → Search Saved → Job Posting Published → New Matching Job Found for Saved Search → Email Notification Sent |
| FL-08 Moderation of an inappropriate posting | 4 | 1 | Job Offering Suspended → Administrative Action Audited → Job Posting Taken Down by Moderation → Job Status Change Recorded |
| FL-09 Activity to labour market report | 8 | 4 | User Activity Recorded → Labour Market Metrics Computed → Skill Gap Identified → Periodic Labour Market Report Generated → Recurring Report Scheduled → Scheduled Report Distributed → Email Notification Sent → Report Dataset Published to Power BI |
| FL-10 Password reset | 5 | 2 | Password Reset Requested → SMS Sent → SMS Delivery Status Recorded → Password Reset → Access Attempt Logged |
| FL-11 Job seeker leaves the platform | 4 | 2 | Profile Visibility Changed → Account Deletion Requested → User Account Disabled → Activity Log Purged |
| FL-12 Matching quality monitoring | 4 | 2 | Match Scores Calculated → Matching Performance Measured → Performance Alert Raised → In-App Notification Delivered |

## 8. Assumptions

These are the only places where the model goes beyond what the SRS states. Each one is also on its row in the workbook.

**Events**

- EV-004 Authentication Policy Configured: SRS. Assumption: password and session parameters are held in Identity & Access, not in System Settings.
- EV-010 Article Archived: SRS + assumption: FR-166 requires an archive; the explicit archive action is inferred.
- EV-012 API Version Published: SRS + assumption: the platform's integration team (here an administrator) publishes versions.
- EV-015 SMS Sent: SRS. The SMS Gateway delivers the message.
- EV-020 Guided Tour Offered: Assumption: the tour is offered when a new account is activated; FR-173 says only 'for new users'.
- EV-024 CV Parsed: SRS. The AI engine does the extraction.
- EV-028 Parsed CV Corrected: SRS. Owner follows Bounded Contexts.xlsx (FR-84 is in Document Intelligence); see hotspot on ownership.
- EV-031 Profile Completion Prompted: SRS + assumption: prompted when the profile is incomplete after activation or a level is saved.
- EV-035 Educational Credential Verified: SRS (SHOULD). Assumption: requested when education or a certificate is added; the SRS does not name the trigger.
- EV-036 Job Seeker Identity Verified: SRS (SHOULD). Trigger not stated: optional per FR-107.
- EV-037 Profile Enriched From Government Data: SRS (SHOULD). What data is enriched is not stated (hotspot).
- EV-045 Company Document Uploaded: SRS + assumption: MoL uses uploaded registration documents as evidence for manual verification (FR-16).
- EV-046 Employer Verification Requested: SRS + assumption: requested automatically once the account is activated and a registration number is on file.
- EV-052 Employer Verification Rejected: Assumption: the SRS states only the positive outcome of manual verification; a rejection outcome is inferred (hotspot).
- EV-056 Partner API Key Issued: SRS (SHOULD) + assumption: an administrator issues the key after MoL/PEF accept the partner (FR-97).
- EV-081 Partner Jobs Imported: SRS. Scheduled or on demand (an administrator can also run it).
- EV-083 Job Exported to Partner Site: SRS (SHOULD) + assumption on which jobs are exported (hotspot).
- EV-108 Email Notification Sent: SRS. The Email Service delivers the message (assumption: an external mail service).
- EV-121 Job Posting Taken Down by Moderation: SRS + assumption: the resulting job status is not in FR-68's list (hotspot).
- EV-127 Skill Gap Identified: SRS + assumption: Taxonomy administrators use emerging skills to extend the skills list.
- EV-128 Employment Outcome Recorded: SRS ('where data is available') + assumption: outcome data comes from MoL/PEF systems; no hiring event exists in the SRS (hotspot).
- EV-137 Report Dataset Published to Power BI: SRS + assumption: Power BI pulls a published dataset.

**Policies**

- PO-04: Whenever a new account is activated, then offer the guided tour. *Basis:* Assumption: trigger inferred from 'for new users'.
- PO-08: Whenever parsed CV information is corrected, then update the profile with the corrected values. *Basis:* Assumption: corrections flow back into the profile.
- PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. *Basis:* Assumption: event-driven recalculation; the SRS does not state when scoring runs (hotspot).
- PO-10: Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. *Basis:* Assumption: event-driven recalculation (hotspot).
- PO-18: Whenever an employer account is activated and a registration number is on file, then request automatic verification. *Basis:* Assumption: trigger timing not stated in the SRS.
- PO-22: Whenever MoL approves a pending employer registration, then record the employer as manually verified. *Basis:* Assumption: FR-40 approval and FR-16 manual verification are one decision (hotspot).
- PO-36: Whenever a job posting is published, then push it to partner sites that accept exported jobs. *Basis:* Assumption: which jobs are exported is not stated (hotspot).
- PO-45: Whenever an account is banned or deactivated (by an administrator or by the job seeker), then disable sign-in for it. *Basis:* Assumption: a deactivation request takes effect without approval (hotspot).
- PO-47: Whenever a job seeker deactivates or deletes the account, or sets the profile to private, then withdraw the profile from matching, recommendations and candidate search. *Basis:* Assumption: the SRS states privacy must be respected, not the mechanism.
- PO-48: Whenever the matching weights or the minimum threshold change, then recalculate and re-rank matches. *Basis:* Assumption: configuration changes apply to existing matches (hotspot).
- PO-49: Whenever the taxonomy or reference data changes, then re-standardise affected skills and job categories in profiles and postings. *Basis:* Assumption: the SRS does not say how taxonomy changes reach existing data (hotspot).
- PO-52: Whenever a job seeker's profile is still incomplete after activation or a saved level, then prompt completion and suggest broader opportunities. *Basis:* Assumption: trigger inferred.
- PO-54: Whenever a government verification or enrichment result arrives, then update the job seeker's profile and its verification status. *Basis:* Assumption: the SRS does not say how results show on the profile.
- PO-55: Whenever a job seeker adds education or a certificate, then request credential verification from the educational institution. *Basis:* Assumption: trigger not stated in the SRS (FR-106 is a SHOULD).
- PO-56: Whenever the API version or schema changes, then notify partner sites through the integration channel. *Basis:* Assumption.
- PO-57: Whenever a partner's token expires, then refuse its pushes until it is renewed. *Basis:* Assumption: behaviour after expiry is not stated.

**Modelling conventions**
- "MoL/PEF Administrator" stands for the SRS's administrators. "MoL Verification Officer" is the MoL role in FR-16 and FR-40.
- "Time (scheduler)" is an actor for deadline, schedule and retention triggers.
- A query that the SRS asks to be tracked (FR-116, FR-117) is modelled as an event with no aggregate state change: *Job Posting Viewed*, *Job Seeker Profile Viewed* and *Candidate Search Performed*. The Aggregate column says so.
- Business rules and quality constraints (for example FR-148 anti-spam and FR-160 telecom rules) are cited on the event they constrain, not modelled as events.

## 9. Traceability check

Each of the 174 FR numbers was checked against the events' *SRS Refs* (`FR-\d+` matched in each event's refs):

- **170 FRs are cited by at least one event.** That includes umbrella FRs and rules that constrain an event; the Note column says which.
- **2 FRs produce no business event**, with the reason given.
- **2 are empty** in the SRS (FR-47, FR-48).
- **0 FRs are unaccounted for.** The build fails if any FR is neither cited nor explained.

So every SRS functional requirement that produces a business event is covered. The same table is the **Traceability** sheet in the workbook, with the full requirement text.

| FR | SRS section | Covered? | Events, or why no event |
|---|---|---|---|
| FR-01 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-013 Job Seeker Registered |
| FR-02 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-014 Activation OTP Issued; EV-017 Job Seeker Account Activated |
| FR-03 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-013 Job Seeker Registered; EV-021 Onboarding Level 2 Completed; EV-022 Onboarding Level 3 Completed |
| FR-04 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-023 CV Uploaded |
| FR-05 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-023 CV Uploaded; EV-024 CV Parsed; EV-027 Profile Prefilled From CV |
| FR-06 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-021 Onboarding Level 2 Completed; EV-029 Job Seeker Profile Updated; EV-030 Job Preferences Set |
| FR-07 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-029 Job Seeker Profile Updated |
| FR-08 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-031 Profile Completion Prompted |
| FR-09 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-030 Job Preferences Set |
| FR-10 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-034 Profile Visibility Changed; EV-123 User Account Disabled; EV-143 Account Deactivation Requested; EV-144 Account Deletion Requested |
| FR-11 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-033 Public Profile Link Generated |
| FR-12 | 3.1.1 Job Seeker Registration and Profile Management | Y | EV-032 Supplementary Document Uploaded |
| FR-13 | 3.1.2 Employer Registration and Profile Management | Y | EV-040 Employer Registered; EV-043 Company Profile Completed |
| FR-14 | 3.1.2 Employer Registration and Profile Management | Y | EV-041 Employer Activation OTP Issued; EV-042 Employer Account Activated |
| FR-15 | 3.1.2 Employer Registration and Profile Management | Y | EV-046 Employer Verification Requested; EV-047 Employer Registry Record Checked; EV-048 Employer Automatically Verified; EV-049 Automatic Verification Failed |
| FR-16 | 3.1.2 Employer Registration and Profile Management | Y | EV-049 Automatic Verification Failed; EV-050 Pending Employer Registration Approved; EV-051 Employer Manually Verified; EV-052 Employer Verification Rejected |
| FR-17 | 3.1.2 Employer Registration and Profile Management | Y | EV-053 Verified Employer Badge Granted |
| FR-18 | 3.1.2 Employer Registration and Profile Management | Y | EV-043 Company Profile Completed |
| FR-19 | 3.1.2 Employer Registration and Profile Management | Y | EV-044 Company Logo and Images Uploaded; EV-045 Company Document Uploaded |
| FR-20 | 3.1.2 Employer Registration and Profile Management | Y | EV-090 Candidate Shortlist Generated; EV-096 Candidate Saved to Talent Pool |
| FR-21 | 3.1.2 Employer Registration and Profile Management | Y | EV-045 Company Document Uploaded |
| FR-22 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-055 Partner Site Registered |
| FR-23 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-056 Partner API Key Issued; EV-057 Partner Access Limits Configured; EV-061 Partner API Token Expired |
| FR-24 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-073 Partner Job Received |
| FR-25 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-058 Partner Data Mapping Configured; EV-075 Partner Job Mapped to Platform Schema |
| FR-26 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-059 Partner Sandbox Integration Validated |
| FR-27 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-074 Partner Job Rejected; EV-082 Partner Sync Failed |
| FR-28 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-074 Partner Job Rejected; EV-084 Sync Log Entry Recorded |
| FR-29 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-076 Partner Job Accepted |
| FR-30 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-077 Source Attribution Tagged; EV-078 Imported Job Posting Published |
| FR-31 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-065 Job Posting Edited; EV-066 Application Deadline Extended; EV-071 Job Posting Archived; EV-079 Partner Job Update Synced; EV-080 Partner Job Withdrawn |
| FR-32 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-084 Sync Log Entry Recorded |
| FR-33 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-086 Integration Usage Statistics Published; EV-106 Job Posting Viewed |
| FR-34 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-012 API Version Published |
| FR-35 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-060 Attribution Visibility Configured; EV-077 Source Attribution Tagged |
| FR-36 | 3.1.3 Third-Party Job Portals Registration and Integration (i.e. jobs.ps) | Y | EV-085 Partner Job Change Audited |
| FR-37 | 3.1.4 Administrator User Management | Y | EV-114 Core Entity Added by Administrator |
| FR-38 | 3.1.4 Administrator User Management | Y | EV-114 Core Entity Added by Administrator |
| FR-39 | 3.1.4 Administrator User Management | Y | EV-115 User Account Approved; EV-116 User Account Banned; EV-117 User Account Deactivated by Administrator; EV-118 Account Credentials Reset by Administrator; EV-123 User Account Disabled |
| FR-40 | 3.1.4 Administrator User Management | Y | EV-050 Pending Employer Registration Approved; EV-118 Account Credentials Reset by Administrator |
| FR-41 | 3.1.4 Administrator User Management | Y | EV-122 Administrative Action Audited |
| FR-42 | 3.1.4 Administrator User Management | Y | EV-003 System Setting Changed |
| FR-43 | 3.1.4 Administrator User Management | Y | EV-002 Reference Dataset Updated |
| FR-44 | 3.1.4 Administrator User Management | Y | EV-001 Taxonomy Entry Updated |
| FR-45 | 3.1.4 Administrator User Management | Y | EV-072 Job Status Change Recorded; EV-119 Job Offering Suspended; EV-120 Job Offering Removed; EV-121 Job Posting Taken Down by Moderation |
| FR-46 | 3.1.4 Administrator User Management | Y | EV-130 Statistics Report Downloaded |
| FR-47 | 3.1.4 Administrator User Management | Empty | FR-47 and FR-48 are empty in the SRS. |
| FR-48 | 3.1.4 Administrator User Management | Empty | FR-47 and FR-48 are empty in the SRS. |
| FR-49 | 3.1.5 Authentication and Authorization | Y | EV-018 Email Address Verified; EV-019 Multi-Factor Authentication Enabled; EV-097 User Signed In; EV-100 Password Reset Requested |
| FR-50 | 3.1.5 Authentication and Authorization | Y | EV-004 Authentication Policy Configured; EV-101 Password Reset |
| FR-51 | 3.1.5 Authentication and Authorization | Y | EV-005 Role Permissions Assigned; EV-123 User Account Disabled |
| FR-52 | 3.1.5 Authentication and Authorization | Y | EV-004 Authentication Policy Configured; EV-097 User Signed In; EV-098 Session Timed Out |
| FR-53 | 3.1.5 Authentication and Authorization | Y | EV-099 Access Attempt Logged |
| FR-54 | 3.2.1 Job Creation and Publishing | Y | EV-062 Job Posting Drafted; EV-064 Job Posting Published |
| FR-55 | 3.2.1 Job Creation and Publishing | Y | EV-062 Job Posting Drafted; EV-069 Job Posting Expired |
| FR-56 | 3.2.1 Job Creation and Publishing | Y | EV-001 Taxonomy Entry Updated; EV-064 Job Posting Published; EV-078 Imported Job Posting Published |
| FR-57 | 3.2.1 Job Creation and Publishing | Y | EV-065 Job Posting Edited; EV-066 Application Deadline Extended; EV-067 Job Posting Visibility Changed |
| FR-58 | 3.2.1 Job Creation and Publishing | Y | EV-069 Job Posting Expired; EV-070 Job Posting Renewed |
| FR-59 | 3.2.2 Job Search and Filtering | Y | EV-102 Job Search Performed |
| FR-60 | 3.2.2 Job Search and Filtering | Y | EV-102 Job Search Performed |
| FR-61 | 3.2.2 Job Search and Filtering | Y | EV-102 Job Search Performed |
| FR-62 | 3.2.2 Job Search and Filtering | Y | EV-102 Job Search Performed |
| FR-63 | 3.2.2 Job Search and Filtering | Y | EV-088 Jobs Ranked for Job Seeker; EV-091 Job Recommendations Generated; EV-097 User Signed In; EV-102 Job Search Performed |
| FR-64 | 3.2.2 Job Search and Filtering | Y | EV-103 Job Added to Interested List |
| FR-65 | 3.2.2 Job Search and Filtering | Y | EV-104 Search Saved; EV-105 New Matching Job Found for Saved Search |
| FR-66 | 3.2.3 Job Interaction Process | Y | EV-103 Job Added to Interested List; EV-104 Search Saved |
| FR-67 | 3.2.4 Job Status Tracking | Y | EV-064 Job Posting Published; EV-068 Job Posting Paused |
| FR-68 | 3.2.4 Job Status Tracking | Y | EV-062 Job Posting Drafted; EV-064 Job Posting Published; EV-068 Job Posting Paused; EV-069 Job Posting Expired; EV-071 Job Posting Archived; EV-121 Job Posting Taken Down by Moderation |
| FR-69 | 3.2.4 Job Status Tracking | Y | EV-072 Job Status Change Recorded |
| FR-70 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-087 Match Scores Calculated |
| FR-71 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-006 Matching Factor Weights Configured; EV-087 Match Scores Calculated |
| FR-72 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-090 Candidate Shortlist Generated |
| FR-73 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-024 CV Parsed; EV-063 Job Description Analysed; EV-087 Match Scores Calculated |
| FR-74 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-063 Job Description Analysed |
| FR-75 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-007 Minimum Match Threshold Adjusted; EV-088 Jobs Ranked for Job Seeker |
| FR-76 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-088 Jobs Ranked for Job Seeker |
| FR-77 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-088 Jobs Ranked for Job Seeker; EV-089 Candidates Ranked for Job Posting |
| FR-78 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-006 Matching Factor Weights Configured |
| FR-79 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-024 CV Parsed |
| FR-80 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-024 CV Parsed |
| FR-81 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-024 CV Parsed |
| FR-82 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-025 CV Skills Standardised |
| FR-83 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-026 Low-Confidence Fields Flagged |
| FR-84 | 3.3.1 A Vector-Based (Skills-Based and Behavior) Matching Algorithms | Y | EV-028 Parsed CV Corrected |
| FR-85 | 3.3.2 Job Recommendation Engine | Y | EV-091 Job Recommendations Generated |
| FR-86 | 3.3.2 Job Recommendation Engine | Y | EV-093 Candidate Recommendations Generated |
| FR-87 | 3.3.2 Job Recommendation Engine | Y | EV-091 Job Recommendations Generated; EV-124 User Activity Recorded |
| FR-88 | 3.3.2 Job Recommendation Engine | Y | EV-091 Job Recommendations Generated; EV-103 Job Added to Interested List |
| FR-89 | 3.3.2 Job Recommendation Engine | Y | EV-030 Job Preferences Set; EV-091 Job Recommendations Generated |
| FR-90 | 3.3.3 Candidate Recommendation for Employers | Y | EV-093 Candidate Recommendations Generated |
| FR-91 | 3.3.3 Candidate Recommendation for Employers | Y | EV-093 Candidate Recommendations Generated |
| FR-92 | 3.3.3 Candidate Recommendation for Employers | Y | EV-094 Qualification Threshold Set |
| FR-93 | 3.3.3 Candidate Recommendation for Employers | Y | EV-095 Candidate Search Performed |
| FR-94 | 3.3.3 Candidate Recommendation for Employers | Y | EV-034 Profile Visibility Changed; EV-093 Candidate Recommendations Generated; EV-095 Candidate Search Performed |
| FR-95 | 3.3.3 Candidate Recommendation for Employers | Y | EV-093 Candidate Recommendations Generated |
| FR-96 | 3.3.3 Candidate Recommendation for Employers | Y | EV-096 Candidate Saved to Talent Pool |
| FR-97 | 3.4.1 External Job Site Integration | Y | EV-055 Partner Site Registered |
| FR-98 | 3.4.1 External Job Site Integration | Y | EV-073 Partner Job Received; EV-079 Partner Job Update Synced |
| FR-99 | 3.4.1 External Job Site Integration | Y | EV-058 Partner Data Mapping Configured; EV-075 Partner Job Mapped to Platform Schema; EV-078 Imported Job Posting Published |
| FR-100 | 3.4.1 External Job Site Integration | Y | EV-081 Partner Jobs Imported; EV-083 Job Exported to Partner Site |
| FR-101 | 3.4.1 External Job Site Integration | Y | EV-082 Partner Sync Failed; EV-084 Sync Log Entry Recorded |
| FR-102 | 3.4.1 External Job Site Integration | Y | EV-081 Partner Jobs Imported |
| FR-103 | 3.4.1 External Job Site Integration | Y | EV-084 Sync Log Entry Recorded |
| FR-104 | 3.4.2 Government Database Integration | Y | EV-035 Educational Credential Verified; EV-036 Job Seeker Identity Verified; EV-037 Profile Enriched From Government Data; EV-047 Employer Registry Record Checked |
| FR-105 | 3.4.2 Government Database Integration | Y | EV-037 Profile Enriched From Government Data; EV-047 Employer Registry Record Checked |
| FR-106 | 3.4.2 Government Database Integration | Y | EV-035 Educational Credential Verified |
| FR-107 | 3.4.2 Government Database Integration | Y | EV-036 Job Seeker Identity Verified |
| FR-108 | 3.4.2 Government Database Integration | Y | EV-054 Government Data Exchange Audited |
| FR-109 | 3.4.2 Government Database Integration | Y | EV-054 Government Data Exchange Audited |
| FR-110 | 3.4.3 API Framework | Y | EV-012 API Version Published |
| FR-111 | 3.4.3 API Framework | Y | EV-012 API Version Published |
| FR-112 | 3.4.3 API Framework | Y | EV-012 API Version Published |
| FR-113 | 3.4.3 API Framework | Y | EV-056 Partner API Key Issued |
| FR-114 | 3.4.3 API Framework | Y | EV-012 API Version Published |
| FR-115 | 3.5.1 User Activity Monitoring | Y | EV-124 User Activity Recorded |
| FR-116 | 3.5.1 User Activity Monitoring | Y | EV-106 Job Posting Viewed; EV-107 Job Seeker Profile Viewed; EV-124 User Activity Recorded |
| FR-117 | 3.5.1 User Activity Monitoring | Y | EV-095 Candidate Search Performed; EV-124 User Activity Recorded |
| FR-118 | 3.5.1 User Activity Monitoring | Y | EV-125 Activity Log Purged |
| FR-119 | 3.5.1 User Activity Monitoring | Y | EV-124 User Activity Recorded |
| FR-120 | 3.5.2 Employment Statistics | Y | EV-126 Labour Market Metrics Computed |
| FR-121 | 3.5.2 Employment Statistics | Y | EV-126 Labour Market Metrics Computed |
| FR-122 | 3.5.2 Employment Statistics | Y | EV-126 Labour Market Metrics Computed |
| FR-123 | 3.5.2 Employment Statistics | Y | EV-127 Skill Gap Identified |
| FR-124 | 3.5.2 Employment Statistics | Y | EV-126 Labour Market Metrics Computed |
| FR-125 | 3.5.2 Employment Statistics | Y | EV-126 Labour Market Metrics Computed |
| FR-126 | 3.5.2 Employment Statistics | Y | EV-128 Employment Outcome Recorded |
| FR-127 | 3.5.2 Employment Statistics | Y | EV-129 Periodic Labour Market Report Generated |
| FR-128 | 3.5.3 System Performance Metrics | Y | EV-138 Performance Metrics Collected |
| FR-129 | 3.5.3 System Performance Metrics | Y | EV-140 Matching Performance Measured |
| FR-130 | 3.5.3 System Performance Metrics | Y | EV-139 Usage Patterns Analysed |
| FR-131 | 3.5.3 System Performance Metrics | Y | EV-138 Performance Metrics Collected |
| FR-132 | 3.5.3 System Performance Metrics | Y | EV-138 Performance Metrics Collected; EV-139 Usage Patterns Analysed |
| FR-133 | 3.5.3 System Performance Metrics | Y | EV-141 Performance Alert Raised |
| FR-134 | 3.5.3 System Performance Metrics | Y | EV-142 Performance History Archived |
| FR-135 | 3.5.4 Custom Report Generation | Y | EV-137 Report Dataset Published to Power BI |
| FR-136 | 3.5.4 Custom Report Generation | Y | EV-131 Report Template Defined |
| FR-137 | 3.5.4 Custom Report Generation | Y | EV-131 Report Template Defined; EV-132 Custom Report Built |
| FR-138 | 3.5.4 Custom Report Generation | Y | EV-134 Recurring Report Scheduled; EV-135 Scheduled Report Distributed |
| FR-139 | 3.5.4 Custom Report Generation | Y | EV-136 Report Exported |
| FR-140 | 3.5.4 Custom Report Generation | Y | EV-132 Custom Report Built |
| FR-141 | 3.5.4 Custom Report Generation | Y | EV-133 Report Saved to Library |
| FR-142 | 3.5.4 Custom Report Generation | Y | EV-005 Role Permissions Assigned; EV-132 Custom Report Built |
| FR-143 | 3.6.1 Email Notifications | Y | EV-108 Email Notification Sent |
| FR-144 | 3.6.1 Email Notifications | Y | EV-008 Notification Template Customised; EV-108 Email Notification Sent |
| FR-145 | 3.6.1 Email Notifications | Y | EV-038 Notification Preferences Updated |
| FR-146 | 3.6.1 Email Notifications | Y | EV-038 Notification Preferences Updated; EV-109 Email Digest Sent |
| FR-147 | 3.6.1 Email Notifications | Y | EV-108 Email Notification Sent; EV-109 Email Digest Sent |
| FR-148 | 3.6.1 Email Notifications | Y | EV-108 Email Notification Sent |
| FR-149 | 3.6.2 In-App Notifications | Y | EV-110 In-App Notification Delivered |
| FR-150 | 3.6.2 In-App Notifications | Y | EV-110 In-App Notification Delivered |
| FR-151 | 3.6.2 In-App Notifications | Y | EV-092 Weekly Job Recommendations Compiled |
| FR-152 | 3.6.2 In-App Notifications | Y | EV-110 In-App Notification Delivered |
| FR-153 | 3.6.2 In-App Notifications | Y | EV-038 Notification Preferences Updated |
| FR-154 | 3.6.2 In-App Notifications | Y | EV-110 In-App Notification Delivered |
| FR-155 | 3.6.2 In-App Notifications | Y | EV-111 Notification Marked as Read; EV-112 Notification Deleted |
| FR-156 | 3.6.3 SMS Notifications | Y | EV-014 Activation OTP Issued; EV-015 SMS Sent; EV-041 Employer Activation OTP Issued; EV-100 Password Reset Requested; EV-101 Password Reset |
| FR-157 | 3.6.3 SMS Notifications | Y | EV-039 SMS Notifications Opted In |
| FR-158 | 3.6.3 SMS Notifications | Y | EV-015 SMS Sent |
| FR-159 | 3.6.3 SMS Notifications | Y | EV-016 SMS Delivery Status Recorded |
| FR-160 | 3.6.3 SMS Notifications | Y | EV-015 SMS Sent |
| FR-161 | 3.7.1 News and Updates | Y | EV-009 Article Published |
| FR-162 | 3.7.1 News and Updates | Y | EV-009 Article Published |
| FR-163 | 3.7.1 News and Updates | Y | EV-009 Article Published |
| FR-164 | 3.7.1 News and Updates | Y | EV-009 Article Published |
| FR-165 | 3.7.1 News and Updates | Y | EV-009 Article Published |
| FR-166 | 3.7.1 News and Updates | Y | EV-010 Article Archived |
| FR-167 | 3.7.2 FAQ and Help Center | Y | EV-011 Help Content Updated |
| FR-168 | 3.7.2 FAQ and Help Center | Y | EV-011 Help Content Updated |
| FR-169 | 3.7.2 FAQ and Help Center | N | Read model / query: help content search. |
| FR-170 | 3.7.2 FAQ and Help Center | N | Read model: context-sensitive help. |
| FR-171 | 3.7.2 FAQ and Help Center | Y | EV-011 Help Content Updated |
| FR-172 | 3.7.2 FAQ and Help Center | Y | EV-113 Help Feedback Submitted |
| FR-173 | 3.7.2 FAQ and Help Center | Y | EV-020 Guided Tour Offered |
| FR-174 | 3.7.2 FAQ and Help Center | Y | EV-011 Help Content Updated |

## 10. Recommendations

1. **Settle HS-01 (applications and hires) before design.**
   - If applying is in scope, add an *Application* aggregate. The natural owner is a new context in the Job Posting & Discovery domain, or Job Posting itself.
   - Add the events *Application Submitted*, *Application Withdrawn*, *Candidate Hired* and *Job Posting Filled*.
   - Without them, FR-121 (application rate, hiring rate, time-to-fill), FR-126 (outcomes) and FR-129 (matching accuracy) have no data source.
2. **Resolve the ubiquitous-language conflict on "shortlist" (HS-09)** and the incomplete job status list (HS-10) in the next SRS revision. Both change aggregate boundaries.
3. **Add the missing Context Map relationships in Section 6.** The most important are Job Posting → Job Search & Discovery, Employer Verification → Job Posting and Job Search (badge), Job Seeker Profile → Document Intelligence (CV upload) and Job Posting → Partner Job Integration (push export).
4. **Decide matching's trigger model (HS-07).** It sets the event volume of the whole core domain and the load on the AI engine.
5. **Use this board as the Day 3 hands-on exercise.**
   - Teams can start from page 2 (Big Picture), argue about the pivotal events and hotspots, then move to page 1 to check their aggregates and policies against it.
   - The workbook's Basis column marks what is SRS fact and what is a facilitator assumption, so teams can challenge the assumptions.

No code or repository change is needed. As instructed, firstmate will place these files in the Day 3 "Event Map" folder.
