# Technical Design: Activity Tracking

| Field | Value |
|---|---|
| Bounded Context | Activity Tracking |
| Domain | Labour Market Intelligence (Supporting) |
| SRS | section 3.5.1; FR-115 to FR-119 |
| Key aggregates / entities (Context Map) | ActivityEvent, RetentionPolicy, LiveSession |
| User stories | 4 (3 Must = SRS SHALL, Phase 1; 1 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 2 (1 integration events) |
| Events consumed from other contexts | 13 |
| Module / message prefix | `activity-tracking` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Activity Tracking/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Activity Tracking records what job seekers and employers do on the platform, keeps it only as long as the rules allow, and feeds the live MoL dashboard:

- user activity for analysis and reporting (FR-115);
- job seeker profile views, searches, applications and interactions (FR-116);
- employer postings and candidate searches (FR-117);
- retention policies (FR-118);
- the live dashboard of current logins, with links to the users' profiles (FR-119).

**Domain and type.** It belongs to Labour Market Intelligence, a **Supporting** domain, built in-house.

- It is a **fan-in** context: it consumes 13 events from 6 contexts, and owns only 2.
- It is a conformist downstream: the domain contexts decide what happened; this context only records it.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-121](../../02_User_Stories/Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md) | Track Job Seeker Activity | MoL / PEF Administrator | Must | FR-115, FR-116 |
| [US-122](../../02_User_Stories/Activity%20Tracking/US-122%20Track%20Employer%20Activity.md) | Track Employer Activity | MoL / PEF Administrator | Must | FR-115, FR-117 |
| [US-123](../../02_User_Stories/Activity%20Tracking/US-123%20Retention%20Policy%20for%20Activity%20Logs.md) | Retention Policy for Activity Logs | MoL / PEF Administrator | Must | FR-118 |
| [US-124](../../02_User_Stories/Activity%20Tracking/US-124%20MoL%20Live%20Dashboard%20of%20Current%20Logins.md) | MoL Live Dashboard of Current Logins | MoL / PEF Administrator | Should | FR-119 |

**Out of scope.**
- *Turning activity into labour market statistics and reports.* That is Labour Market Analytics.
- *Technical telemetry: page loads, errors, resource use.* That is System Performance Monitoring.
- *The security access log (FR-53).* That is Identity & Access. This context records business activity, not authentication attempts.
- *Applications (FR-116 "applications").* No context publishes an application event yet (HS-01). The activity type is reserved.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["ActivityController (REST, administrator queries)<br/>LiveDashboardController (REST and server-sent events)<br/>ActivityEventConsumer (13 event types)<br/>RetentionScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["RecordUserActivityHandler<br/>PurgeExpiredActivityRecordsHandler<br/>ErasePersonActivityHandler<br/>ConfigureRetentionPolicyHandler<br/>TrackLiveSessionHandler<br/>Query handlers (activity by person, summaries, live sessions)<br/>Ports: ProfileLinkPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["ActivityEvent<br/>ActivityType<br/>RetentionPolicy<br/>LiveSession<br/>ActivityClassifier<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL time-partitioned tables (monthly)<br/>In-memory or cache store for live sessions<br/>Outbox and inbox<br/>Scheduler lock"]
  end
  InterfaceLayer -->|calls use cases| ApplicationLayer
  ApplicationLayer -->|loads and saves aggregates, raises events| DomainLayer
  InfrastructureLayer -.->|implements repository and port interfaces| DomainLayer
  InfrastructureLayer -.->|implements application ports| ApplicationLayer
```

Dependencies point inwards only: the Domain layer depends on nothing; Application depends on Domain; Interface and Infrastructure depend on Application and Domain abstractions, never the reverse.

### Domain layer

| Building block | Name | Notes |
|---|---|---|
| Aggregate | `ActivityEvent` | One recorded interaction: actor type (JobSeeker, Employer, Guest), actor ID (absent for guests), activity type, subject (job posting, profile, search), the codes needed for statistics (sector, location, category), time, and the source event ID. Immutable. |
| Value object | `ActivityType` | SignIn, Registration, ProfileUpdated, ProfileViewed, JobSearch, JobViewed, InterestAdded, SearchSaved, JobPostingPublished, CandidateSearch, CandidateSaved. ApplicationSubmitted is reserved (HS-01). |
| Aggregate | `RetentionPolicy` | Retention period per activity type, with its legal basis (FR-118). **Assumption**: default 24 months, configurable by administrators. |
| Aggregate | `LiveSession` | One current sign-in: user, role, signed-in time, last seen time, expiry. Used by the live dashboard (FR-119). |
| Domain service | `ActivityClassifier` | Maps each consumed event type to an `ActivityType` and to the statistics codes. |
| Domain events | EV-124, EV-125 | |
| Repository interfaces | `ActivityEventRepository`, `RetentionPolicyRepository`, `LiveSessionRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `RecordUserActivityHandler` | Command (from PO-38, for each tracked event) | Record User Activity | US-121, US-122 | EV-124 User Activity Recorded |
| `PurgeExpiredActivityRecordsHandler` | Command (from PO-39, daily) | Purge Expired Activity Records | US-123 | EV-125 Activity Log Purged |
| `ConfigureRetentionPolicyHandler` | Command (**Assumption**: administration of FR-118) | - | US-123 | none |
| `ErasePersonActivityHandler` | Event reaction (EV-144) | - | US-123 | none |
| `TrackLiveSessionHandler` | Event projection (EV-097; expiry by inactivity) | - | US-124 | none |
| `GetPersonActivityQueryHandler` | Query | - | US-121, US-122 | - |
| `GetActivitySummaryQueryHandler` | Query | - | US-121, US-122 | - |
| `GetLiveSessionsQueryHandler` | Query, and a server-sent event stream | - | US-124 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `ProfileLinkPort` | Builds the profile link for each live user (FR-119) without copying profile data | URL templates for Job Seeker Profile and Employer Account & Company Profile |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Activity store.** PostgreSQL schema `activity_tracking`. `activity_event` is partitioned by month, so the retention purge drops whole partitions cheaply (NFR-14).
- **Live sessions.** Kept in a fast store with a time-to-live, and mirrored to a table for "last sessions".

### Interface layer

- REST under `/api/v1/activity`.
- A server-sent events stream for the live dashboard (SRS 4.4: real-time).
- Consumers.
- The retention scheduler.

## 3. Domain model

**Aggregates and invariants.**

- **`ActivityEvent`**
  - Immutable, and recorded at most once per source event ID (idempotent consumer).
  - Guest activity carries no personal identifier.
- **`RetentionPolicy`**
  - Every activity type has a policy.
  - The retention period may not exceed the legal maximum (NFR-41). Shortening it takes effect at the next purge.
- **`LiveSession`**
  - Expires at the last-seen time plus the session timeout configured in Identity & Access.
  - Expired sessions move to "last sessions" (FR-119).
- **Erasure**
  - When an account is deleted (EV-144), every `ActivityEvent` of that person is erased or irreversibly pseudonymised.
  - Pseudonymised events keep only the codes needed for aggregate statistics. **Assumption**, HS-19.

```mermaid
classDiagram
  class ActivityEvent {
    <<AggregateRoot>>
    +ActivityEventId id
    +ActorType actorType
    +ActorId actorId
    +ActivityType type
    +SubjectReference subject
    +Map~String, String~ statisticsCodes
    +EventId sourceEventId
    +Instant occurredAt
    +pseudonymise()
  }
  class RetentionPolicy {
    <<AggregateRoot>>
    +ActivityType activityType
    +Duration retentionPeriod
    +String legalBasis
    +isExpired(ActivityEvent event, Instant now) bool
  }
  class LiveSession {
    <<AggregateRoot>>
    +UserAccountId userAccountId
    +String role
    +Instant signedInAt
    +Instant lastSeenAt
    +Instant expiresAt
    +touch(Instant at)
  }
  class ActivityClassifier {
    <<DomainService>>
    +classify(IntegrationEvent event) ActivityEvent
  }
  ActivityClassifier ..> ActivityEvent : creates
  RetentionPolicy ..> ActivityEvent : governs
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-124 | User Activity Recorded | Record User Activity | Policy PO-38 | ActivityEvent | Y: Recommendation, Labour Market Analytics | FR-115, FR-116, FR-117, FR-119, FR-87 | N |
| EV-125 | Activity Log Purged | Purge Expired Activity Records | Time (scheduler) | RetentionPolicy | N | FR-118 | N |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-013 | Job Seeker Registered | Job Seeker Profile | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-029 | Job Seeker Profile Updated | Job Seeker Profile | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-040 | Employer Registered | Employer Account & Company Profile | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-064 | Job Posting Published | Job Posting | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-095 | Candidate Search Performed | Recommendation | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-096 | Candidate Saved to Talent Pool | Recommendation | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-097 | User Signed In | Identity & Access | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity.<br/>`TrackLiveSessionHandler` also opens a `LiveSession` for the live dashboard (FR-119). |
| EV-102 | Job Search Performed | Job Search & Discovery | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-103 | Job Added to Interested List | Job Search & Discovery | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-104 | Search Saved | Job Search & Discovery | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-106 | Job Posting Viewed | Job Search & Discovery | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-107 | Job Seeker Profile Viewed | Job Seeker Profile | PO-38: Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. |
| EV-144 | Account Deletion Requested | Job Seeker Profile | `ErasePersonActivityHandler` erases or pseudonymises all of the person's activity (NFR-33, NFR-37). It also ends any live session. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-38 | Whenever a user takes a tracked action (sign-in, profile view, search, interest, posting, candidate search), then record it as user activity. | EV-097 User Signed In; EV-107 Job Seeker Profile Viewed; EV-102 Job Search Performed; EV-103 Job Added to Interested List; EV-104 Search Saved; EV-106 Job Posting Viewed; EV-064 Job Posting Published; EV-095 Candidate Search Performed; EV-029 Job Seeker Profile Updated; EV-013 Job Seeker Registered; EV-040 Employer Registered; EV-096 Candidate Saved to Talent Pool | Record User Activity | EV-124 User Activity Recorded | SRS |
| PO-39 | Whenever activity records pass the retention period, then purge them. | Time: retention period | Purge Expired Activity Records | EV-125 Activity Log Purged | SRS |

**End-to-end flows this context takes part in.**

- **FL-07 Job search with saved-search alert**: steps 4 (User Activity Recorded).
- **FL-09 Activity to labour market report**: steps 1 (User Activity Recorded).
- **FL-11 Job seeker leaves the platform**: steps 4 (Activity Log Purged).

## 5. API design

**REST endpoints.** Base path `/api/v1/activity`. Each endpoint below is a separate list item.

- **`GET /job-seekers/{jobSeekerId}`**
  - Request: `from`, `to`, `type`, `cursor`.
  - Response: `[{ type, subject, occurredAt }]`.
  - Role: `Administrator`.
  - Story: US-121.
- **`GET /employers/{employerId}`**
  - Request: `from`, `to`, `type`, `cursor`.
  - Response: `[{ type, subject, occurredAt }]`.
  - Role: `Administrator`.
  - Story: US-122.
- **`GET /summary`**
  - Request: `actorType`, `type`, `from`, `to`, `groupBy` (day, sector, location).
  - Response: `[{ bucket, count }]`.
  - Role: `Administrator`; `GovernmentOfficial`.
  - Stories: US-121, US-122.
- **`GET /retention-policies`**
  - Response: `[{ activityType, retentionDays, legalBasis }]`.
  - Role: `Administrator`.
  - Story: US-123.
- **`PUT /retention-policies/{activityType}`**
  - Request: `{ retentionDays, legalBasis }`.
  - Response: `200`, or `422` if above the legal maximum.
  - Role: `Administrator`.
  - Story: US-123.
- **`GET /live-sessions`**
  - Response: `{ currentCount, sessions: [{ userAccountId, role, displayName, profileUrl, signedInAt, lastSeenAt }], lastSessions[] }`.
  - Role: `Administrator` with the live-dashboard permission (HS-24).
  - Story: US-124.
- **`GET /live-sessions/stream`**
  - Response: server-sent events with count changes and session starts and ends.
  - Role: as for `GET /live-sessions`.
  - Story: US-124.

The display name on the live dashboard is fetched at view time through the profile owners' query APIs. It is not stored here.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-124 User Activity Recorded | `activity-tracking.UserActivityRecorded.v1` | Recommendation, Labour Market Analytics | `activityEventId`, `actorType`, `actorId?`, `activityType`, `subjectType`, `subjectId?`, `statisticsCodes{}` (sector, category, location, contract type where relevant), `sourceEventId`, `occurredAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-013 Job Seeker Registered | `job-seeker-profile.JobSeekerRegistered.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `preferredLanguage`, `registrationChannel` (Self / Administrator), `registeredAt` |
| EV-029 Job Seeker Profile Updated | `job-seeker-profile.JobSeekerProfileUpdated.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `sectionsChanged[]`, `completionPercentage` |
| EV-040 Employer Registered | `employer-account.EmployerRegistered.v1` | Employer Account & Company Profile | `employerId`, `userAccountId`, `hasRegistrationNumber`, `preferredLanguage`, `registrationChannel` (Self / Administrator), `registeredAt` |
| EV-064 Job Posting Published | `job-posting.JobPostingPublished.v1` | Job Posting | `jobPostingId`, `employerId?`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `employerVerified`, `publishedAt` |
| EV-095 Candidate Search Performed | `recommendation.CandidateSearchPerformed.v1` | Recommendation | `searchId`, `employerId`, `criteria{}` (filter names and values, no free-text personal data), `resultCount`, `performedAt` |
| EV-096 Candidate Saved to Talent Pool | `recommendation.CandidateSavedToTalentPool.v1` | Recommendation | `talentPoolId`, `poolKind`, `employerId`, `jobPostingId?`, `jobSeekerId`, `savedAt` |
| EV-097 User Signed In | `identity-access.UserSignedIn.v1` | Identity & Access | `userAccountId`, `role`, `partyType`, `partyId`, `mfaUsed`, `signedInAt` |
| EV-102 Job Search Performed | `job-search.JobSearchPerformed.v1` | Job Search & Discovery | `searchId`, `jobSeekerId?` (absent for guests), `mode`, `keywords`, `filters{}`, `resultCount`, `performedAt` |
| EV-103 Job Added to Interested List | `job-search.JobAddedToInterestedList.v1` | Job Search & Discovery | `jobSeekerId`, `jobPostingId`, `addedAt` |
| EV-104 Search Saved | `job-search.SearchSaved.v1` | Job Search & Discovery | `savedSearchId`, `jobSeekerId`, `query{}`, `alertsOn`, `frequency`, `savedAt` |
| EV-106 Job Posting Viewed | `job-search.JobPostingViewed.v1` | Job Search & Discovery | `jobPostingId`, `jobSeekerId?`, `partnerSiteId?` (for partner usage statistics, FR-33), `viewedAt` |
| EV-107 Job Seeker Profile Viewed | `job-seeker-profile.JobSeekerProfileViewed.v1` | Job Seeker Profile | `jobSeekerId`, `viewerEmployerId`, `viewSource` (Recommendation / CandidateSearch / Shortlist / PublicLink), `viewedAt` |
| EV-144 Account Deletion Requested | `job-seeker-profile.AccountDeletionRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt`, `erasureDueAt` |

## 6. Data model

Schema `activity_tracking`.

| Table | Key fields | Notes |
|---|---|---|
| `activity_event` | `id`, `actor_type`, `actor_id?`, `activity_type`, `subject_type`, `subject_id?`, `statistics_codes` (json), `source_event_id` (unique), `occurred_at` | Range-partitioned by month on `occurred_at`. Indexes on (`actor_id`, `occurred_at`) and (`activity_type`, `occurred_at`). |
| `retention_policy` | `activity_type` (PK), `retention_days`, `legal_basis`, `updated_by`, `updated_at` | |
| `purge_run` | `id`, `ran_at`, `partitions_dropped`, `rows_deleted` | Source of EV-125. |
| `live_session` | `user_account_id` (PK), `role`, `signed_in_at`, `last_seen_at`, `expires_at` | Mirror of the cache. |
| `session_history` | `user_account_id`, `signed_in_at`, `ended_at` | For "last sessions". Same retention as sign-in activity. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions. Events: EV-097 User Signed In | EV-097 User Signed In is recorded and opens a `LiveSession` (FR-119). **New proposal**: also consume sign-out and EV-098 Session Timed Out, so the live dashboard is exact rather than inferred from inactivity. |
| Downstream (consumer) | Job Seeker Profile | Domain events | Context Map #17 | Profile views and updates. Events: EV-013 Job Seeker Registered, EV-029 Job Seeker Profile Updated, EV-107 Job Seeker Profile Viewed, EV-144 Account Deletion Requested | Domain events (Context Map #17). EV-013, EV-029 and EV-107 are recorded through PO-38. EV-144 triggers erasure. Activity Tracking is conformist: it never asks the publisher for more data. |
| Downstream (consumer) | Job Search & Discovery | Domain events | Context Map #18 | Searches, saved searches and favourites. Events: EV-102 Job Search Performed, EV-103 Job Added to Interested List, EV-104 Search Saved, EV-106 Job Posting Viewed | Domain events (Context Map #18). EV-102, EV-103, EV-104 and EV-106 are recorded. Guest searches are recorded without an actor ID. |
| Downstream (consumer) | Employer Account & Company Profile | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-040 Employer Registered | EV-040 Employer Registered is recorded, for registration statistics (FR-46) and employer activity (FR-117). |
| Downstream (consumer) | Job Posting | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-064 Job Posting Published | EV-064 Job Posting Published is recorded as employer activity (FR-117), with its sector and location codes. |
| Downstream (consumer) | Recommendation | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-095 Candidate Search Performed, EV-096 Candidate Saved to Talent Pool | EV-095 Candidate Search Performed and EV-096 Candidate Saved to Talent Pool are recorded as employer activity (FR-117). |
| Upstream (supplier) | Recommendation | Customer / Supplier | Context Map #9 | Behaviour signals for collaborative filtering. Events: EV-124 User Activity Recorded | Customer / Supplier. EV-124 is a behaviour signal for collaborative filtering (FR-87). Recommendation drops activity types it does not use, and de-duplicates by `sourceEventId` with the events it already receives directly. |
| Upstream (supplier) | Labour Market Analytics | Customer / Supplier | Context Map #19 | Activity events for statistics and the live MoL dashboard. Events: EV-124 User Activity Recorded | Customer / Supplier. EV-124, with its statistics codes, is the raw material for activity statistics, top searches and interactions (FR-46, FR-120). Labour Market Analytics keeps its own aggregates, so the activity purge never deletes statistics. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Volume | NFR-06, NFR-07, NFR-21 | Append-only writes in batches. Monthly partitions. Rough estimate: about 100,000 records a day in year 1, doubling yearly. |
| Retention | FR-118, NFR-41, NFR-135 | A configurable policy per type. Purge by dropping whole partitions. Each purge is recorded (EV-125). |
| Privacy | NFR-36, NFR-37, NFR-39, HS-28 | IDs and codes only, no free-text personal data. Erasure on account deletion. Guests are anonymous. Behaviour tracking for personalisation depends on consent (HS-28). |
| Access control | NFR-24, HS-24 | Per-person activity and the live dashboard need specific permissions. Every view of a person's activity is itself audited (NFR-38). |
| Real time | SRS 4.4, FR-119 | Server-sent events for the live dashboard. The session count updates within seconds. |
| Fault tolerance | NFR-55 | Recording is asynchronous. If this context is down, the events wait in the broker, and the platform is unaffected. |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The recording is simple, but the retention, privacy and live-dashboard rules are MoL-specific.

- Product analytics tools are not a fit. Activity data is personal data under Palestinian regulation, and it must feed labour statistics.
- **Adopted:** the database's native partitioning, and a cache store for live sessions.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-19 | What survives account deletion (FR-10) given activity retention (FR-118), the admin audit log (FR-41) and the government data-exchange audit (FR-108)? | FR-10, FR-41, FR-108, FR-118 | Deletion and retention pull in opposite directions; each context must know what to erase and what to anonymise. |
| HS-24 | FR-119 'MOL Life dashboard' (read: live) links current logins to user profiles. Which roles may see who is online? | FR-119, FR-51 | Live session data plus profile links is personal data; access must follow role-based control (FR-51). |
| HS-28 | Recommendations use 'platform activity' and 'similar user behaviours' (FR-85, FR-87). Is consent needed for behaviour tracking? | FR-85, FR-87, FR-116 | Activity Tracking feeds Recommendation; privacy rules (FR-94, FR-109) suggest consent may be required. |

**New questions from this design.**

1. **Retention periods.** What retention period applies to each activity type? Does Palestinian law set a maximum?
2. **Sign-out and timeout events.** Should Identity & Access publish sign-out and session-timeout events (EV-098 is internal today), so the live dashboard is exact?
3. **Guest tracking.** Is guest activity (searches, views) wanted for statistics, given the cookie consent rules in SRS 4.1 (5)?
