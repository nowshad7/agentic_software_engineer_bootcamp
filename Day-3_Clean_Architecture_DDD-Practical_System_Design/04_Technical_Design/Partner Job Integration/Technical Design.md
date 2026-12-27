# Technical Design: Partner Job Integration

| Field | Value |
|---|---|
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration (Supporting) |
| SRS | section 3.1.3, 3.4.1; FR-22, FR-24 to FR-36, FR-97 to FR-103 |
| Key aggregates / entities (Context Map) | PartnerSite (root), DataMapping, SyncJob, SyncLog, SourceAttribution, IntegrationUsageStatistic |
| User stories | 20 (4 Must = SRS SHALL, Phase 1; 16 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 17 (5 integration events) |
| Events consumed from other contexts | 5 |
| Module / message prefix | `partner-job-integration` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Partner Job Integration/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Partner Job Integration brings jobs in from external job sites such as jobs.ps, and keeps them in sync:

- **Onboarding.** Registration of partner sites, with MoL/PEF approval (FR-22, FR-97), configurable data mapping to the platform's standard schema (FR-25, FR-99), and a sandbox (FR-26).
- **Intake.** Job intake by push API (FR-24, FR-29) or scheduled or on-demand pull (FR-100, FR-102), with clear response codes (FR-27).
- **Sync.** Sync of updates and withdrawals by job ID (FR-31, FR-98), and optional export of platform jobs to partners (FR-100).
- **Attribution and audit.** Source attribution with a backlink (FR-30, FR-35), submission and sync logs (FR-28, FR-101), and a job-level audit trail (FR-36).
- **Monitoring.** Partner and MoL dashboards (FR-32, FR-103) and usage statistics (FR-33).

**Domain and type.** It belongs to External Job Source Integration, a **Supporting** domain, built in-house.

- It is the platform's **Anti-Corruption Layer** for partner job data: partner formats never reach Job Posting.
- It is the busiest lane in the Event Storming (17 events, mostly automated).
- It is the first candidate to extract into its own service once five or more partners are live (SRS 4.3).

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-026](../../02_User_Stories/Partner%20Job%20Integration/US-026%20External%20Job%20Site%20Registration%20and%20Onboarding.md) | External Job Site Registration and Onboarding | External Job Site | Must | FR-22 |
| [US-029](../../02_User_Stories/Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md) | Push a Job via the Push API | External Job Site | Should | FR-24, FR-29 |
| [US-030](../../02_User_Stories/Partner%20Job%20Integration/US-030%20Clear%20API%20Response%20Codes%20and%20Messages.md) | Clear API Response Codes and Messages | External Job Site | Should | FR-27 |
| [US-031](../../02_User_Stories/Partner%20Job%20Integration/US-031%20Configure%20Data%20Mapping%20to%20the%20Standard%20Schema.md) | Configure Data Mapping to the Standard Schema | External Job Site | Must | FR-25 |
| [US-032](../../02_User_Stories/Partner%20Job%20Integration/US-032%20Test%20Integration%20in%20a%20Sandbox.md) | Test Integration in a Sandbox | External Job Site | Should | FR-26 |
| [US-033](../../02_User_Stories/Partner%20Job%20Integration/US-033%20View%20Submission%20Logs.md) | View Submission Logs | External Job Site | Should | FR-28 |
| [US-034](../../02_User_Stories/Partner%20Job%20Integration/US-034%20Tag%20Partner%20Jobs%20with%20Source%20and%20Backlink.md) | Tag Partner Jobs with Source and Backlink | System | Must | FR-30 |
| [US-035](../../02_User_Stories/Partner%20Job%20Integration/US-035%20Synchronise%20Job%20Updates%20by%20Job%20ID.md) | Synchronise Job Updates by Job ID | External Job Site | Should | FR-31, FR-98 |
| [US-036](../../02_User_Stories/Partner%20Job%20Integration/US-036%20Partner%20Sync%20Dashboard.md) | Partner Sync Dashboard | External Job Site | Should | FR-32 |
| [US-037](../../02_User_Stories/Partner%20Job%20Integration/US-037%20Integration%20Usage%20Statistics.md) | Integration Usage Statistics | External Job Site | Should | FR-33 |
| [US-038](../../02_User_Stories/Partner%20Job%20Integration/US-038%20Access%20API%20Schema%20and%20Validation%20Rules.md) | Access API Schema and Validation Rules | External Job Site | Should | FR-34 |
| [US-039](../../02_User_Stories/Partner%20Job%20Integration/US-039%20Configure%20Source%20Attribution%20Visibility.md) | Configure Source Attribution Visibility | External Job Site | Should | FR-35 |
| [US-040](../../02_User_Stories/Partner%20Job%20Integration/US-040%20Job-Level%20Audit%20Trail%20of%20Partner%20Changes.md) | Job-Level Audit Trail of Partner Changes | MoL / PEF Administrator | Should | FR-36 |
| [US-105](../../02_User_Stories/Partner%20Job%20Integration/US-105%20Enable%20Integration%20for%20MoL-%20and%20PEF-Recommended%20Job%20Sites.md) | Enable Integration for MoL- and PEF-Recommended Job Sites | MoL / PEF Administrator | Must | FR-97 |
| [US-106](../../02_User_Stories/Partner%20Job%20Integration/US-106%20Transform%20Partner%20Jobs%20to%20the%20Platform%20Standard.md) | Transform Partner Jobs to the Platform Standard | System | Should | FR-99 |
| [US-107](../../02_User_Stories/Partner%20Job%20Integration/US-107%20Pull%20Jobs%20from%20External%20Sites.md) | Pull Jobs from External Sites | MoL / PEF Administrator | Should | FR-100 |
| [US-108](../../02_User_Stories/Partner%20Job%20Integration/US-108%20Push%20Platform%20Jobs%20to%20External%20Sites.md) | Push Platform Jobs to External Sites | External Job Site | Should | FR-100 |
| [US-109](../../02_User_Stories/Partner%20Job%20Integration/US-109%20Synchronisation%20Logs%20and%20Failure%20Handling.md) | Synchronisation Logs and Failure Handling | MoL / PEF Administrator | Should | FR-101 |
| [US-110](../../02_User_Stories/Partner%20Job%20Integration/US-110%20Scheduled%20and%20On-Demand%20Synchronisation.md) | Scheduled and On-Demand Synchronisation | MoL / PEF Administrator | Should | FR-102 |
| [US-111](../../02_User_Stories/Partner%20Job%20Integration/US-111%20Integration%20Monitoring%20Dashboard.md) | Integration Monitoring Dashboard | MoL / PEF Administrator | Should | FR-103 |

**Out of scope.**
- *Partner credentials, IP allow-lists, quotas, token expiry, OAuth 2.0 and API version publishing (FR-23, FR-110 to FR-114).* That is Partner API Access, the gateway; this context trusts the gateway's authenticated partner identity.
- *The job posting itself after acceptance.* Job Posting owns it.
- *The moderation decision.* That is Administration & Moderation.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["PartnerJobsController (partner REST, /partner/v1)<br/>PartnerSelfServiceController (mapping, attribution, sandbox, logs, statistics)<br/>PartnerSiteAdministrationController (REST, /api/v1/partner-integration)<br/>PartnerEventConsumer (API version, key issued, token expired, job published, job viewed)<br/>PullImportScheduler<br/>UsageStatisticsScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["RegisterPartnerJobSiteHandler<br/>EnablePartnerIntegrationHandler<br/>ConfigureDataMappingHandler<br/>RunSandboxIntegrationTestHandler<br/>ConfigureAttributionVisibilityHandler<br/>PushJobViaApiHandler<br/>TransformPartnerJobHandler<br/>RejectPartnerSubmissionHandler<br/>ConfirmPartnerJobWithJobIdHandler<br/>TagSourceAndBacklinkHandler<br/>SyncJobUpdateByJobIdHandler<br/>CloseOrDeleteJobByJobIdHandler<br/>RunPullImportHandler<br/>RecordFailedSyncHandler<br/>PushJobToPartnerSiteHandler<br/>RecordSyncLogEntryHandler<br/>RecordJobLevelAuditHandler<br/>CompileUsageStatisticsHandler<br/>Query handlers<br/>Ports: PartnerFeedPort, PartnerExportPort, SkillStandardisationPort, TaxonomyLookupPort, JobPostingQueryPort, MatchingStatisticsPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["PartnerSite<br/>DataMapping<br/>SyncJob<br/>SyncLog<br/>SourceAttribution<br/>IntegrationUsageStatistic<br/>PartnerJobValidator<br/>DuplicateDetectionPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Partner feed adapters (REST JSON, XML or RSS, CSV)<br/>Partner export adapters<br/>Document Intelligence and Taxonomy clients<br/>Outbox and inbox<br/>Scheduler lock<br/>Circuit breakers per partner"]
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
| Aggregate root | `PartnerSite` | An external job site: name, URL, contacts. Status: Registered, Approved, SandboxValidated, Live, Suspended. Integration modes (push, pull, export), pull schedule, export consent, and the attribution setting. |
| Aggregate | `DataMapping` | Versioned field and value mappings from the partner's job format to the platform standard schema: contract types, work formats, locations, categories, education levels, date formats (FR-25, FR-99). |
| Aggregate | `SyncJob` | One unit of synchronisation: a pushed job, an update, a withdrawal, a pulled job or an exported job. Direction, operation, partner job ID, the platform `jobPostingId`, and a status (Received, Rejected, Mapped, Accepted, Failed, Exported). |
| Aggregate | `SyncLog` | Append-only log entries per partner: code, message, the related `SyncJob`, time (FR-28, FR-101). Also the job-level audit entries (FR-36). |
| Aggregate | `SourceAttribution` | Per partner job: source name, backlink URL, and whether the label is public or admin-only (FR-30, FR-35). The job-level audit (EV-085) is recorded against it. |
| Aggregate | `IntegrationUsageStatistic` | Per partner and period: jobs submitted, accepted, rejected, matched and viewed (FR-33). |
| Value objects | `PartnerJobId`, `StandardJob` (the mapped job in the Published Language), `ResponseCode`, `ContentFingerprint`, `PullSchedule`, `SyncStatus` (Synced, Failed, Pending, Archived; FR-32) | |
| Domain services | `PartnerJobValidator` (schema and field rules, FR-27, FR-34), `DuplicateDetectionPolicy` (same partner and partner job ID = update; same content fingerprint within 30 days = duplicate; **Assumption**, HS-14) | |
| Domain events | EV-055, EV-058 to EV-060, EV-073 to EV-077, EV-079 to EV-086 | |
| Repository interfaces | `PartnerSiteRepository`, `DataMappingRepository`, `SyncJobRepository`, `SyncLogRepository`, `SourceAttributionRepository`, `IntegrationUsageStatisticRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `RegisterPartnerJobSiteHandler` | Command | Register Partner Job Site | US-026 | EV-055 Partner Site Registered |
| `EnablePartnerIntegrationHandler` | Command (MoL/PEF approval; **Assumption**: no Event Storming event, HS-13) | - | US-105 | none (status Approved) |
| `ConfigureDataMappingHandler` | Command | Configure Data Mapping | US-031 | EV-058 Partner Data Mapping Configured |
| `RunSandboxIntegrationTestHandler` | Command | Run Sandbox Integration Test | US-032 | EV-059 Partner Sandbox Integration Validated |
| `ConfigureAttributionVisibilityHandler` | Command | Configure Attribution Visibility | US-039 | EV-060 Attribution Visibility Configured |
| `PushJobViaApiHandler` | Command | Push Job via API | US-029 | EV-073 Partner Job Received |
| `TransformPartnerJobHandler` | Command (from PO-29) | Transform Partner Job | US-106 | EV-075 Partner Job Mapped to Platform Schema |
| `RejectPartnerSubmissionHandler` | Command (from PO-29, PO-57) | Reject Partner Submission | US-030 | EV-074 Partner Job Rejected |
| `ConfirmPartnerJobWithJobIdHandler` | Command (from PO-30) | Confirm Partner Job With Job ID | US-029 | EV-076 Partner Job Accepted |
| `TagSourceAndBacklinkHandler` | Command (from PO-31) | Tag Source and Backlink | US-034 | EV-077 Source Attribution Tagged |
| `SyncJobUpdateByJobIdHandler` | Command | Sync Job Update by Job ID | US-035 | EV-079 Partner Job Update Synced |
| `CloseOrDeleteJobByJobIdHandler` | Command | Close or Delete Job by Job ID | US-035 | EV-080 Partner Job Withdrawn |
| `RunPullImportHandler` | Command (from PO-35; scheduled or on demand) | Run Pull Import | US-107, US-110 | EV-081 Partner Jobs Imported |
| `RecordFailedSyncHandler` | Command (from PO-37) | Record Failed Sync | US-109 | EV-082 Partner Sync Failed |
| `PushJobToPartnerSiteHandler` | Command (from PO-36) | Push Job to Partner Site | US-108 | EV-083 Job Exported to Partner Site |
| `RecordSyncLogEntryHandler` | Command (from PO-34) | Record Sync Log Entry | US-033, US-109 | EV-084 Sync Log Entry Recorded |
| `RecordJobLevelAuditHandler` | Command (from PO-34) | Record Job-Level Audit | US-040 | EV-085 Partner Job Change Audited |
| `CompileUsageStatisticsHandler` | Command (scheduler) | Compile Usage Statistics | US-037 | EV-086 Integration Usage Statistics Published |
| `NotifyPartnersOfApiVersionHandler` | Event reaction (PO-56) | Publish API Version and Schema (reaction to it) | US-038 | none |
| `GetStandardSchemaQueryHandler` | Query (standard schema and validation rules) | - | US-038 | - |
| `GetSubmissionLogQueryHandler`, `GetSyncDashboardQueryHandler`, `GetIntegrationDashboardQueryHandler`, `GetUsageStatisticsQueryHandler`, `GetJobLevelAuditQueryHandler`, `GetMappedJobQueryHandler` | Queries | - | US-033, US-036, US-111, US-037, US-040 | - |

**The synchronous intake path (FR-29).**

A push runs in one request:

1. Receive (EV-073).
2. Validate and map (PO-29 → EV-075, or EV-074).
3. Accept (PO-30 → EV-076).

The response therefore carries the platform job ID, or the error codes, at once. Tagging and publishing (PO-31 → EV-077 → Job Posting's PO-32) run asynchronously after the response. The platform `jobPostingId` is allocated at acceptance and used by Job Posting when it publishes, so the ID returned to the partner is the posting's real ID.

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `PartnerFeedPort` | Pulls jobs from a partner (FR-100) | One adapter per partner protocol: REST JSON, XML or RSS feed (SRS 4.4: "XML for legacy"), CSV file |
| `PartnerExportPort` | Pushes platform jobs to a partner (FR-100) | Per-partner adapter |
| `SkillStandardisationPort` | Maps a partner's free-text skills to taxonomy codes | Document Intelligence `POST /skill-standardisations` |
| `TaxonomyLookupPort` | Validates mapped codes | Taxonomy cache |
| `JobPostingQueryPort` | Reads a published posting for export | Job Posting query API |
| `MatchingStatisticsPort` | Counts matches per partner job for the usage statistics | Matching query API |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `partner_job_integration`. Raw partner payloads are kept for 90 days for troubleshooting. **Assumption.**
- **Resilience.** Every partner adapter has its own circuit breaker, retry with backoff and timeout (NFR-59, NFR-69), so one failing partner cannot block the others.
- **Sandbox.** Sandbox submissions are tagged `sandbox = true`. They run the same pipeline but are never tagged or published.

### Interface layer

- **Partner-facing API** under `/partner/v1`, exposed only through the API gateway (Partner API Access), which authenticates the partner and enforces its limits.
- **MoL administration API** under `/api/v1/partner-integration`.
- **Event consumers.**
- **Schedulers** for pulls (PO-35) and statistics.

## 3. Domain model

**Aggregates and invariants.**

- **`PartnerSite`**
  - A partner must be Approved by MoL/PEF before its API credentials are issued (FR-97; **Assumption**, HS-13).
  - It must be SandboxValidated before it goes Live. **Assumption**, HS-13.
  - Only Live partners may push to or be pulled into production.
  - A Suspended partner's submissions are rejected.
- **`DataMapping`**
  - Every mandatory standard-schema field must be mapped, or have a default.
  - Value mappings must target valid taxonomy codes.
  - Only one version is active per partner.
  - A new version applies only to jobs received after it is activated.
- **`SyncJob`**
  - (Partner site, partner job ID) identifies one platform posting. A second Create for the same pair is treated as an update, or rejected as a duplicate when the content is identical (FR-27).
  - Updates and withdrawals must reference a job ID that this partner created (FR-31).
  - A posting that was taken down by moderation cannot be updated or reopened by the partner (HS-15, **Assumption**).
  - Transitions: Received → Mapped → Accepted, or Received → Rejected. Pull and export can also end in Failed.
- **`SourceAttribution`**
  - Every accepted partner job has exactly one attribution, with the source name and backlink (FR-30).
  - Attribution visibility follows the partner's setting (FR-35). Administrators always see it.
- **`SyncLog`**
  - Append-only. Every submission, sync, change and failure writes one entry (PO-34).

```mermaid
classDiagram
  class PartnerSite {
    <<AggregateRoot>>
    +PartnerSiteId id
    +String name
    +Url siteUrl
    +PartnerStatus status
    +Set~IntegrationMode~ modes
    +PullSchedule pullSchedule
    +bool exportConsent
    +bool attributionPublic
    +approve(UserAccountId approver)
    +markSandboxValidated()
    +goLive()
    +suspend(String reason)
  }
  class DataMapping {
    <<AggregateRoot>>
    +PartnerSiteId partnerSiteId
    +int version
    +List~FieldMapping~ fieldMappings
    +List~ValueMapping~ valueMappings
    +bool active
    +transform(RawPartnerJob job) StandardJob
  }
  class SyncJob {
    <<AggregateRoot>>
    +SyncJobId id
    +PartnerSiteId partnerSiteId
    +SyncDirection direction
    +SyncOperation operation
    +PartnerJobId partnerJobId
    +JobPostingId jobPostingId
    +SyncJobStatus status
    +List~ResponseCode~ errors
    +markMapped(StandardJob job)
    +accept(JobPostingId jobPostingId)
    +reject(List~ResponseCode~ errors)
    +fail(String reason)
  }
  class SyncLog {
    <<AggregateRoot>>
    +PartnerSiteId partnerSiteId
    +append(SyncLogEntry entry)
  }
  class SyncLogEntry {
    <<ValueObject>>
    +SyncJobId syncJobId
    +ResponseCode code
    +String message
    +Instant recordedAt
  }
  class SourceAttribution {
    <<AggregateRoot>>
    +JobPostingId jobPostingId
    +PartnerSiteId partnerSiteId
    +String sourceName
    +Url backlink
    +bool publiclyVisible
    +List~JobLevelAuditEntry~ audit
  }
  class IntegrationUsageStatistic {
    <<AggregateRoot>>
    +PartnerSiteId partnerSiteId
    +Period period
    +int jobsSubmitted
    +int jobsAccepted
    +int jobsRejected
    +int jobsMatched
    +int jobsViewed
  }
  class DuplicateDetectionPolicy {
    <<DomainService>>
    +classify(RawPartnerJob job) SubmissionKind
  }
  PartnerSite "1" --> "0..*" DataMapping
  PartnerSite "1" --> "0..*" SyncJob
  SyncLog *-- "0..*" SyncLogEntry
  SyncJob ..> SourceAttribution : accepted job tagged by
  PartnerSite "1" --> "0..*" IntegrationUsageStatistic
```

**Response codes (FR-27, US-030).**

| HTTP | Code | Meaning |
|---|---|---|
| 201 | `ACCEPTED` | Job accepted; the body has `jobId` (FR-29). |
| 200 | `UPDATED` / `WITHDRAWN` | Update or withdrawal applied. |
| 409 | `DUPLICATE` | Same content already received (HS-14). |
| 422 | `VALIDATION_FAILED` | `errors[]` with field, rule and message in Arabic and English. |
| 404 | `UNKNOWN_JOB_ID` | Update for a job this partner did not create. |
| 423 | `LOCKED_BY_MODERATION` | The posting was taken down by MoL (HS-15). |
| 401 / 403 / 429 | (from the gateway) | Bad or expired credentials (PO-57), not allowed, or quota exceeded (FR-23). |

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-055 | Partner Site Registered | Register Partner Job Site | Partner Job Site (e.g. jobs.ps) | PartnerSite | N | FR-22, FR-97 | Y |
| EV-058 | Partner Data Mapping Configured | Configure Data Mapping | Partner Job Site (e.g. jobs.ps) | DataMapping | N | FR-25, FR-99 | N |
| EV-059 | Partner Sandbox Integration Validated | Run Sandbox Integration Test | Partner Job Site (e.g. jobs.ps) | PartnerSite | N | FR-26 | N |
| EV-060 | Attribution Visibility Configured | Configure Attribution Visibility | Partner Job Site (e.g. jobs.ps) | SourceAttribution | Y: Job Posting | FR-35 | N |
| EV-073 | Partner Job Received | Push Job via API | Partner Job Site (e.g. jobs.ps) | SyncJob | N | FR-24, FR-98 | N |
| EV-074 | Partner Job Rejected | Reject Partner Submission | Policy PO-29, PO-57 | SyncJob | N | FR-27, FR-28 | N |
| EV-075 | Partner Job Mapped to Platform Schema | Transform Partner Job | Policy PO-29 | DataMapping | N | FR-25, FR-99 | N |
| EV-076 | Partner Job Accepted | Confirm Partner Job With Job ID | Policy PO-30 | SyncJob | N | FR-29 | Y |
| EV-077 | Source Attribution Tagged | Tag Source and Backlink | Policy PO-31 | SourceAttribution | Y: Job Posting | FR-30, FR-35 | N |
| EV-079 | Partner Job Update Synced | Sync Job Update by Job ID | Partner Job Site (e.g. jobs.ps) | SyncJob | Y: Job Posting | FR-31, FR-98 | N |
| EV-080 | Partner Job Withdrawn | Close or Delete Job by Job ID | Partner Job Site (e.g. jobs.ps) | SyncJob | Y: Job Posting | FR-31 | N |
| EV-081 | Partner Jobs Imported | Run Pull Import | Time (scheduler) | SyncJob | N | FR-100, FR-102 | N |
| EV-082 | Partner Sync Failed | Record Failed Sync | Policy PO-37 | SyncLog | N | FR-101, FR-27 | N |
| EV-083 | Job Exported to Partner Site | Push Job to Partner Site | Policy PO-36 | SyncJob | N | FR-100 | N |
| EV-084 | Sync Log Entry Recorded | Record Sync Log Entry | Policy PO-34 | SyncLog | N | FR-28, FR-32, FR-101, FR-103 | N |
| EV-085 | Partner Job Change Audited | Record Job-Level Audit | Policy PO-34 | SourceAttribution (job-level audit) | Y: Administration & Moderation | FR-36 | N |
| EV-086 | Integration Usage Statistics Published | Compile Usage Statistics | Time (scheduler) | IntegrationUsageStatistic | N | FR-33 | N |

Basis noted in the Event Storming for these events:

- EV-081 Partner Jobs Imported: SRS. Scheduled or on demand (an administrator can also run it).
- EV-083 Job Exported to Partner Site: SRS (SHOULD) + assumption on which jobs are exported (hotspot).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-012 | API Version Published | Partner API Access | PO-56: Whenever the API version or schema changes, then notify partner sites through the integration channel. |
| EV-056 | Partner API Key Issued | Partner API Access | Record on the `PartnerSite` that its API credentials have been issued. That onboarding step is shown on the partner's dashboard. |
| EV-061 | Partner API Token Expired | Partner API Access | PO-57: Whenever a partner's token expires, then refuse its pushes until it is renewed. |
| EV-064 | Job Posting Published | Job Posting | PO-36: Whenever a job posting is published, then push it to partner sites that accept exported jobs. |
| EV-106 | Job Posting Viewed | Job Search & Discovery | When the viewed posting is a partner job (`partnerSiteId` present), count a view for that partner's usage statistics (FR-33). |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-29 | Whenever a partner job is received, then validate it and map it to the platform schema; on failure, reject it with a clear response code. | EV-073 Partner Job Received; EV-081 Partner Jobs Imported | Transform Partner Job; Reject Partner Submission | EV-075 Partner Job Mapped to Platform Schema; EV-074 Partner Job Rejected | SRS |
| PO-30 | Whenever a partner job is mapped, then accept it and return a unique job ID. | EV-075 Partner Job Mapped to Platform Schema | Confirm Partner Job With Job ID | EV-076 Partner Job Accepted | SRS |
| PO-31 | Whenever a partner job is accepted, then tag it with the source platform and backlink. | EV-076 Partner Job Accepted | Tag Source and Backlink | EV-077 Source Attribution Tagged | SRS |
| PO-34 | Whenever a partner submission, sync or change happens, then record it in the sync log and the job-level audit trail. | EV-073 Partner Job Received; EV-074 Partner Job Rejected; EV-076 Partner Job Accepted; EV-079 Partner Job Update Synced; EV-080 Partner Job Withdrawn; EV-081 Partner Jobs Imported; EV-082 Partner Sync Failed; EV-083 Job Exported to Partner Site | Record Sync Log Entry; Record Job-Level Audit | EV-084 Sync Log Entry Recorded; EV-085 Partner Job Change Audited | SRS |
| PO-35 | On schedule, or on demand, pull jobs from partner sites set up for pull import. | Time: sync schedule | Run Pull Import | EV-081 Partner Jobs Imported | SRS |
| PO-36 | Whenever a job posting is published, then push it to partner sites that accept exported jobs. | EV-064 Job Posting Published | Push Job to Partner Site | EV-083 Job Exported to Partner Site | Assumption: which jobs are exported is not stated (hotspot). |
| PO-37 | Whenever a pull import or push export fails, then record the failed sync for error handling. | EV-081 Partner Jobs Imported; EV-083 Job Exported to Partner Site | Record Failed Sync | EV-082 Partner Sync Failed | SRS |
| PO-56 | Whenever the API version or schema changes, then notify partner sites through the integration channel. | EV-012 API Version Published | Publish API Version and Schema | (no new event; updates a read model or state) | Assumption. |
| PO-57 | Whenever a partner's token expires, then refuse its pushes until it is renewed. | EV-061 Partner API Token Expired | Reject Partner Submission | EV-074 Partner Job Rejected | Assumption: behaviour after expiry is not stated. |

**End-to-end flows this context takes part in.**

- **FL-04 Partner onboarding and job push**: steps 1 (Partner Site Registered), 3 (Partner Data Mapping Configured), 4 (Partner Sandbox Integration Validated), 5 (Partner Job Received), 6 (Partner Job Mapped to Platform Schema), 7 (Partner Job Accepted), 8 (Source Attribution Tagged), 10 (Sync Log Entry Recorded), 11 (Partner Job Change Audited).
- **FL-05 Partner job update and withdrawal**: steps 1 (Partner Job Update Synced), 3 (Sync Log Entry Recorded), 4 (Partner Job Withdrawn), 7 (Partner Job Change Audited).

## 5. API design

**Partner-facing REST endpoints** (through the gateway). Base path `/partner/v1`. Role `Partner`, authenticated by Partner API Access, unless shown otherwise. Each endpoint below is a separate list item.

- **`POST /jobs`**
  - Request: a job in the standard schema, or in the partner's mapped format: `{ partnerJobId, title, description, skills, contractType, location, deadline, url, ... }`.
  - Response: `201 { jobId, status: "accepted" }`, or `409` / `422` / `423` with `errors[]`.
  - Stories: US-029, US-030.
- **`PATCH /jobs/{jobId}`**
  - Request: the changed fields, for example `{ applicationDeadline, description }`.
  - Response: `200 { status: "updated" }`, or `404` / `422` / `423`.
  - Story: US-035.
- **`POST /jobs/{jobId}/close`**
  - Request: `{ kind: Closed / Deleted / Deactivated }`.
  - Response: `200 { status: "withdrawn" }`.
  - Story: US-035.
- **`GET /jobs/{jobId}`**
  - Response: `{ jobId, partnerJobId, syncStatus, lastSyncedAt, errors[] }`.
  - Story: US-036.
- **`GET /submissions?status=&from=&to=`**
  - Response: the submission log `[{ syncJobId, partnerJobId, operation, code, message, at }]`.
  - Story: US-033.
- **`GET /sync-dashboard`**
  - Response: counts by status (synced, failed, pending, archived), with the latest failures.
  - Story: US-036.
- **`GET /usage-statistics?period=`**
  - Response: `{ submitted, accepted, rejected, matched, viewed }`.
  - Story: US-037.
- **`GET /schema`**
  - Response: the standard job schema (JSON Schema) with field validation rules, examples and value lists.
  - Role: `Partner`; also public in the docs portal.
  - Story: US-038.
- **`PUT /data-mapping`**
  - Request: `{ fieldMappings[], valueMappings[] }`.
  - Response: `200 { version }`, or `422` for unmapped mandatory fields.
  - Story: US-031.
- **`POST /data-mapping/preview`**
  - Request: a sample partner job.
  - Response: the transformed `StandardJob`, with warnings.
  - Story: US-106.
- **`PUT /attribution`**
  - Request: `{ publiclyVisible }`.
  - Response: `200`.
  - Story: US-039.
- **`POST /sandbox/test-runs`**
  - Request: test jobs, or the standard test suite.
  - Response: `{ passed, results[] }`. EV-059 is published when the suite passes.
  - Story: US-032.

**MoL administration REST endpoints.** Base path `/api/v1/partner-integration`. Each endpoint below is a separate list item.

- **`POST /partner-sites`**
  - Request: `{ name, siteUrl, contacts, modes[], description }`.
  - Response: `201 { partnerSiteId, status: Registered }`.
  - Role: `Guest` (public onboarding form); `Administrator`.
  - Story: US-026.
- **`POST /partner-sites/{partnerSiteId}/enable`**
  - Response: `200` (status Approved; credentials can now be issued in Partner API Access).
  - Role: `Administrator`.
  - Story: US-105.
- **`PUT /partner-sites/{partnerSiteId}/pull-schedule`**
  - Request: `{ cron, feedType, feedUrl }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-110.
- **`POST /partner-sites/{partnerSiteId}/pull-runs`**
  - Response: `202 { pullRunId }` (on demand).
  - Role: `Administrator`.
  - Stories: US-107, US-110.
- **`PUT /partner-sites/{partnerSiteId}/export`**
  - Request: `{ enabled, filter }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-108.
- **`GET /partner-sites/{partnerSiteId}/sync-logs`**
  - Response: logs and failures, filterable.
  - Role: `Administrator`.
  - Story: US-109.
- **`GET /integration-dashboard`**
  - Response: per partner, the status, last sync, error rate and volumes.
  - Role: `Administrator`.
  - Story: US-111.
- **`GET /job-postings/{jobPostingId}/partner-audit`**
  - Response: `[{ partnerSiteId, action, changedFields[], at }]`.
  - Role: `Administrator`.
  - Story: US-040.
- **`GET /partner-jobs/{jobPostingId}/mapped`**
  - Response: the `StandardJob` for Job Posting to publish.
  - Role: `System`.
  - Story: US-034.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-060 Attribution Visibility Configured | `partner-job-integration.AttributionVisibilityConfigured.v1` | Job Posting | `partnerSiteId`, `publiclyVisible`, `configuredAt` |
| EV-077 Source Attribution Tagged | `partner-job-integration.SourceAttributionTagged.v1` | Job Posting | `jobPostingId` (allocated at acceptance), `partnerSiteId`, `partnerJobId`, `sourceName`, `backlinkUrl`, `publiclyVisible`, `mappedJobVersion` (Job Posting reads the mapped job through `GET /partner-jobs/{jobPostingId}/mapped`) |
| EV-079 Partner Job Update Synced | `partner-job-integration.PartnerJobUpdateSynced.v1` | Job Posting | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `changeKind` (Edit / DeadlineExtension), `changedFields[]`, `newDeadline?`, `mappedJobVersion` |
| EV-080 Partner Job Withdrawn | `partner-job-integration.PartnerJobWithdrawn.v1` | Job Posting | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `withdrawalKind` (Closed / Deleted / Deactivated), `withdrawnAt` |
| EV-085 Partner Job Change Audited | `partner-job-integration.PartnerJobChangeAudited.v1` | Administration & Moderation | `auditEntryId`, `jobPostingId`, `partnerSiteId`, `action` (Created / Updated / Withdrawn), `changedFields[]`, `recordedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-012 API Version Published | `partner-api-access.APIVersionPublished.v1` | Partner API Access | `majorVersion`, `schemaVersion`, `status` (Published / Deprecated), `changelogUrl`, `sunsetDate?`, `publishedAt` |
| EV-056 Partner API Key Issued | `partner-api-access.PartnerAPIKeyIssued.v1` | Partner API Access | `apiClientId`, `partnerSiteId`, `credentialId`, `credentialType` (ApiKey / OAuthClient), `environment`, `expiresAt`, `issuedAt` (never the secret) |
| EV-061 Partner API Token Expired | `partner-api-access.PartnerAPITokenExpired.v1` | Partner API Access | `apiClientId`, `partnerSiteId`, `credentialId`, `expiredAt` |
| EV-064 Job Posting Published | `job-posting.JobPostingPublished.v1` | Job Posting | `jobPostingId`, `employerId?`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `employerVerified`, `publishedAt` |
| EV-106 Job Posting Viewed | `job-search.JobPostingViewed.v1` | Job Search & Discovery | `jobPostingId`, `jobSeekerId?`, `partnerSiteId?` (for partner usage statistics, FR-33), `viewedAt` |

## 6. Data model

Schema `partner_job_integration`.

| Table | Key fields | Notes |
|---|---|---|
| `partner_site` | `id`, `name`, `site_url`, `contacts` (json), `status`, `modes[]`, `approved_by?`, `approved_at?`, `sandbox_validated_at?`, `credentials_issued`, `attribution_public`, `export_enabled`, `export_filter` (json), `version` | |
| `data_mapping` | `partner_site_id`, `version`, `field_mappings` (json), `value_mappings` (json), `active`, `configured_at` | PK (`partner_site_id`, `version`). |
| `pull_schedule` | `partner_site_id` (PK), `cron`, `feed_type`, `feed_url`, `last_run_at` | |
| `sync_job` | `id`, `partner_site_id`, `direction` (Push / Pull / Export), `operation` (Create / Update / Withdraw), `partner_job_id`, `job_posting_id?`, `status`, `error_codes[]`, `sandbox`, `received_at` | |
| `sync_job_payload` | `sync_job_id`, `raw_payload` (json), `mapped_job` (json), `expires_at` | Purged after 90 days. |
| `partner_job_link` | (`partner_site_id`, `partner_job_id`) PK, `job_posting_id` (unique), `sync_status` (Synced / Failed / Pending / Archived), `content_fingerprint`, `last_synced_at` | The FR-31 job ID mapping and the FR-32 status. |
| `sync_log_entry` | `id`, `partner_site_id`, `sync_job_id?`, `code`, `message` (json ar/en), `recorded_at` | Append-only. |
| `source_attribution` | `job_posting_id` (PK), `partner_site_id`, `source_name`, `backlink_url`, `publicly_visible` | |
| `job_level_audit_entry` | `id`, `job_posting_id`, `partner_site_id`, `action`, `changed_fields[]`, `recorded_at` | FR-36. Append-only. |
| `integration_usage_statistic` | (`partner_site_id`, `period_start`) PK, `jobs_submitted`, `jobs_accepted`, `jobs_rejected`, `jobs_matched`, `jobs_viewed` | |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Partner API Access | Open Host Service | Context Map #13 | Authenticated partner API calls (keys, OAuth 2.0, versioning). Events: EV-012 API Version Published, EV-056 Partner API Key Issued, EV-061 Partner API Token Expired | Open Host Service. The gateway authenticates the partner (API key or OAuth 2.0 client credentials), enforces the IP allow-list, quotas and expiry, and forwards the request with a trusted `partnerSiteId` header. EV-056 marks the onboarding step. EV-061 triggers PO-57, which rejects pushes as a second line of defence. EV-012 triggers PO-56, which notifies partners of a new schema version. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Administration endpoints use `Administrator` tokens. Partners never use Identity & Access: they are clients of the gateway. |
| Downstream (consumer) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-064 Job Posting Published | Proposed flow. EV-064 Job Posting Published triggers PO-36, which exports the job to partners with export enabled (FR-100, HS-16). The posting is read through `JobPostingQueryPort` and mapped back to each partner's format. |
| Downstream (consumer) | Job Search & Discovery | Domain events | Proposed in Event Storming section 6 | Events: EV-106 Job Posting Viewed | Proposed flow. EV-106 Job Posting Viewed counts views of partner jobs for the FR-33 statistics. |
| Upstream (supplier) | Job Posting | Anti-Corruption Layer | Context Map #12 | Partner jobs translated to the platform schema, tagged with source and backlink. Events: EV-060 Attribution Visibility Configured, EV-077 Source Attribution Tagged, EV-079 Partner Job Update Synced, EV-080 Partner Job Withdrawn | **Anti-Corruption Layer.** Job Posting receives only `StandardJob` data in the platform's Published Language (Schema.org-based, FR-56). EV-077 creates the posting (PO-32) and EV-079 and EV-080 change it (PO-33), always by the platform `jobPostingId`. No partner field name or code ever reaches Job Posting. |
| Upstream (supplier) | Administration & Moderation | Domain events | Proposed in Event Storming section 6 | Events: EV-085 Partner Job Change Audited | Proposed flow. EV-085 Partner Job Change Audited feeds the MoL admin dashboard's view of which partner created or changed each posting (FR-36). |

**External partner sites.** These are not bounded contexts.

- **Inbound** (push): partners call `/partner/v1`.
- **Inbound** (pull): `PartnerFeedPort` adapters call the partners.
- **Outbound** (export): `PartnerExportPort` adapters.

Each partner adapter is a small class behind the port. Onboarding a new partner with an unusual format means writing an adapter and a `DataMapping`, never changing the domain.

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Interoperability | SRS 4.3 (≥ 5 job sites), SRS 4.4, NFR-116, NFR-117 | JSON push API. Pull adapters for JSON, XML and CSV. Standard schema published with validation rules (FR-34). |
| Fault tolerance | NFR-55, NFR-59, NFR-69 | Per-partner circuit breakers and retries. A failed pull or export is logged (EV-082) and retried on the next schedule. Partner outages never affect the platform. |
| Throughput | NFR-09 (500 new postings a day overall) | The synchronous push path is light (validate, map, accept). Tagging and publishing are asynchronous. |
| Security | NFR-45, NFR-48, FR-23 | Only gateway-authenticated partners reach `/partner/v1`. Payloads are validated strictly and size-limited. Sandbox data is isolated from production. |
| Transparency | FR-27, FR-28, FR-32, FR-103 | Every submission gets a code and a log entry. Partners see their own logs, dashboard and statistics; MoL sees all partners. |
| Audit | FR-36, NFR-38 | The job-level audit is append-only and shown in the MoL admin dashboard. |
| Arabic and English | NFR-85, NFR-90 | Error messages in both languages. Partner jobs may arrive in either language and are stored with a language tag. |
| Intellectual property | NFR-125 | Source attribution and backlink on every partner job (FR-30). Attribution visibility follows FR-35. |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The mapping, validation, duplicate rules and attribution are specific to the platform's standard schema and MoL rules.

**Adopted:**

- the API gateway, through Partner API Access, for authentication and limits;
- standard JSON Schema validation;
- parsing libraries for XML and CSV.

A generic integration platform (iPaaS) is not needed at five partners. It would hide the domain rules, such as duplicates and moderation locks, in configuration.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-10 | FR-68 lists statuses draft, active, paused, expired, archived, but FR-45 suspends or removes postings and FR-31 closes, deletes or deactivates them. Which status do those map to? | FR-31, FR-45, FR-68, FR-69 | The JobPosting state machine is incomplete; moderation and partner withdrawal need a defined status and history entry (FR-69). |
| HS-13 | Who approves a partner job site? FR-97 integrates sites 'based on recommendations by MoL and PEF', and FR-26 offers a sandbox. Is MoL/PEF approval and a passed sandbox test required before a key is issued? | FR-22, FR-23, FR-26, FR-97 | Decides whether Partner Site Registered is followed by an approval step, and whether sandbox validation is a pivotal gate. |
| HS-14 | How is a duplicate job defined (FR-27), across partners and against employer-posted jobs? | FR-27, FR-99 | The same vacancy pushed by two partners, or posted by the employer too, would be matched and counted twice in labour statistics. |
| HS-15 | Can a partner update or reopen a posting that MoL suspended (FR-31 vs FR-45)? | FR-31, FR-45 | Partner sync and moderation write to the same JobPosting; precedence must be explicit. |
| HS-16 | Which jobs are pushed out to partner sites (FR-100 push export), and does the employer consent? | FR-100 | Export is a SHOULD with no rule; it affects employer data sharing and partner volume. |
| HS-17 | Who is the employer behind a partner job? Can partner jobs get the Verified badge, reverse matches and shortlists when the employer is not on the platform? | FR-30, FR-72, FR-77 | Two-way matching (FR-77) and shortlists (FR-72) assume an employer who can see them. |

**New questions from this design.**

1. **Duplicates across partners.** Two partners may post the same employer's job. Should both be kept with two attributions, or merged (HS-14)?
2. **Partner employers.** Should the partner job's employer name be matched to a registered employer, so it gets the badge and the dashboard (HS-17)?
3. **Payload retention.** How long must raw partner payloads be kept? The design assumes 90 days.
4. **"Matched" in the usage statistics.** Does it mean "has at least one job seeker above the threshold", or the number of matches?
