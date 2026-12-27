# Technical Design: Job Posting

| Field | Value |
|---|---|
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery (Supporting) |
| SRS | section 3.2.1, 3.2.4; FR-54 to FR-58, FR-67 to FR-69 |
| Key aggregates / entities (Context Map) | JobPosting (root), JobStatus (draft, active, paused, expired, archived), StatusHistory, Deadline, Visibility, ContractType, WorkFormat |
| User stories | 10 (10 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 12 (12 integration events) |
| Events consumed from other contexts | 11 |
| Module / message prefix | `job-posting` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Job Posting/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Job Posting owns every job posting on the platform, from draft to archive:

- **Creation.** A structured form (FR-54, FR-55) stores the data in Schema.org JobPosting form, with standard categories, skills and qualifications (FR-56).
- **Management.** Editing, deadline extension and visibility (public, private or targeted) (FR-57); expiry and renewal (FR-58).
- **Status.** The status lifecycle with a full history (FR-67 to FR-69).
- **Imported postings.** It also publishes partner jobs that Partner Job Integration has translated (FR-30), and takes postings down on moderation (FR-45).

**Domain and type.** It belongs to Job Posting & Discovery, a **Supporting** domain, built in-house.

- It is the job side of the matching supply chain.
- Two of its events open and close the window in which a job can be matched: EV-064 and EV-069, both pivotal.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-062](../../02_User_Stories/Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md) | Create Job Posting with Title, Summary and Skills | Employer | Must | FR-54, FR-55 |
| [US-063](../../02_User_Stories/Job%20Posting/US-063%20Set%20Contract%20Type%2C%20Education%20Level%20and%20Work%20Format.md) | Set Contract Type, Education Level and Work Format | Employer | Must | FR-55 |
| [US-064](../../02_User_Stories/Job%20Posting/US-064%20Set%20Application%20Deadline%20with%20Auto-Close.md) | Set Application Deadline with Auto-Close | Employer | Must | FR-55 |
| [US-065](../../02_User_Stories/Job%20Posting/US-065%20Add%20Gender%2C%20Headcount%2C%20Languages%20and%20Job%20Link.md) | Add Gender, Headcount, Languages and Job Link | Employer | Must | FR-55 |
| [US-066](../../02_User_Stories/Job%20Posting/US-066%20Store%20Job%20Data%20in%20Schema.org%20JobPosting%20Form.md) | Store Job Data in Schema.org JobPosting Form | System | Must | FR-56 |
| [US-068](../../02_User_Stories/Job%20Posting/US-068%20Edit%20Job%20Details%20and%20Extend%20Deadline.md) | Edit Job Details and Extend Deadline | Employer | Must | FR-57 |
| [US-069](../../02_User_Stories/Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md) | Set Job Posting Visibility | Employer | Must | FR-57 |
| [US-070](../../02_User_Stories/Job%20Posting/US-070%20Job%20Posting%20Expiration%20and%20Renewal.md) | Job Posting Expiration and Renewal | Employer | Must | FR-58 |
| [US-082](../../02_User_Stories/Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md) | Manage Job Posting Status | Employer | Must | FR-67, FR-68 |
| [US-083](../../02_User_Stories/Job%20Posting/US-083%20Job%20Status%20Change%20History.md) | Job Status Change History | Employer | Must | FR-69 |

**Out of scope.**
- *Search and discovery.* That is Job Search & Discovery.
- *Semantic analysis of the description (FR-74).* That is Document Intelligence; Job Posting only stores its suggestions.
- *Receiving and transforming partner jobs.* That is Partner Job Integration, the Anti-Corruption Layer; Job Posting only receives clean, mapped postings.
- *The moderation decision (FR-45).* That is Administration & Moderation; Job Posting only applies it.
- *Applications and hires.* No artefact defines them (HS-01; README section 7).

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["JobPostingController (REST)<br/>JobPostingSchemaOrgController (JSON-LD)<br/>JobPostingEventConsumer (partner, moderation, verification, analysis, taxonomy, administrator events)<br/>DeadlineScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["CreateJobPostingHandler<br/>PublishJobPostingHandler<br/>EditJobPostingHandler<br/>ExtendApplicationDeadlineHandler<br/>SetVisibilityHandler<br/>PauseJobPostingHandler<br/>ExpireJobPostingHandler<br/>RenewJobPostingHandler<br/>ArchiveJobPostingHandler<br/>RecordStatusChangeHandler<br/>PublishImportedJobPostingHandler<br/>TakeDownJobPostingHandler<br/>ApplyPartnerJobChangeHandler<br/>Query handlers<br/>Ports: TaxonomyLookupPort, PublishingRulePort, FileStoragePort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["JobPosting<br/>JobStatus<br/>StatusHistory<br/>Deadline<br/>Visibility<br/>ContractType<br/>WorkFormat<br/>SourceAttribution (value)<br/>SchemaOrgJobPostingMapper<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Schema.org JSON-LD serializer<br/>Taxonomy cache<br/>System settings client<br/>Object storage (skills file upload)<br/>Outbox and inbox<br/>Scheduler lock"]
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
| Aggregate root | `JobPosting` | Title, summary and description (bilingual), required skills (codes, primary or secondary), contract type, required education level, application deadline with auto-close, work format and location, gender, number of openings, required languages and proficiency, job link (FR-55). Also: category and occupation (FR-56), salary range, experience range, visibility, status, employer (or external employer name for partner jobs), the employer-verified flag, and source attribution for imported jobs. |
| Value object | `JobStatus` | Draft, Active, Paused, Expired, Archived (FR-68), plus **TakenDown**, which carries a reason (Suspended / Removed) and is added for FR-45. **Assumption**, HS-10. |
| Entity (aggregate in the Event Storming) | `StatusHistory` | Append-only list of status changes: from, to, actor, role, reason, time (FR-69). Stored with the posting, but written only through PO-28, which publishes EV-072. |
| Value objects | `Deadline` (date, auto-close flag), `Visibility` (Public, Private, Targeted plus `TargetAudience`), `ContractType` (full-time, part-time, training, project-based; extensible), `WorkFormat` (Physical with location, Online, Hybrid), `SalaryRange`, `ExperienceRange`, `LanguageRequirement`, `SkillRequirement`, `SourceAttribution` (partner site, partner job ID, backlink, public or admin-only label) | |
| Domain service | `SchemaOrgJobPostingMapper` | Maps the aggregate to and from Schema.org JobPosting (FR-56): `title`, `description`, `datePosted`, `validThrough`, `employmentType`, `hiringOrganization`, `jobLocation` / `jobLocationType`, `baseSalary`, `educationRequirements`, `experienceRequirements`, `skills`, `occupationalCategory`, `totalJobOpenings`, `url`. Gender and the language levels are platform extensions. |
| Domain events | EV-062, EV-064 to EV-072, EV-078, EV-121 | |
| Repository interface | `JobPostingRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `CreateJobPostingHandler` | Command | Create Job Posting | US-062, US-063, US-064, US-065, US-066 | EV-062 Job Posting Drafted |
| `PublishJobPostingHandler` | Command (also resumes a paused posting; **Assumption**) | Publish Job Posting | US-082 | EV-064 Job Posting Published |
| `EditJobPostingHandler` | Command (also from PO-33) | Edit Job Posting | US-068 | EV-065 Job Posting Edited |
| `ExtendApplicationDeadlineHandler` | Command (also from PO-33) | Extend Application Deadline | US-068 | EV-066 Application Deadline Extended |
| `SetVisibilityHandler` | Command | Set Visibility (public, private, targeted) | US-069 | EV-067 Job Posting Visibility Changed |
| `PauseJobPostingHandler` | Command | Pause Job Posting | US-082 | EV-068 Job Posting Paused |
| `ExpireJobPostingHandler` | Command (from PO-27, scheduler) | Expire Job Posting | US-064, US-070 | EV-069 Job Posting Expired |
| `RenewJobPostingHandler` | Command | Renew Job Posting | US-070 | EV-070 Job Posting Renewed |
| `ArchiveJobPostingHandler` | Command (also from PO-33) | Archive Job Posting | US-082 | EV-071 Job Posting Archived |
| `RecordStatusChangeHandler` | Command (from PO-28) | Record Status Change | US-083 | EV-072 Job Status Change Recorded |
| `PublishImportedJobPostingHandler` | Command (from PO-32) | Publish Imported Job Posting | US-066 (Schema.org for imported jobs) | EV-078 Imported Job Posting Published |
| `TakeDownJobPostingHandler` | Command (from PO-46) | Take Down Job Posting | US-082 (status), US-083 (history) | EV-121 Job Posting Taken Down by Moderation |
| `ApplyPartnerJobChangeHandler` | Event reaction (PO-33): routes EV-079 to Edit Job Posting or Extend Application Deadline, and EV-080 to Archive Job Posting | - | US-068 | EV-065, EV-066 or EV-071 |
| `GetJobPostingQueryHandler`, `GetSchemaOrgJobPostingQueryHandler`, `ListEmployerJobPostingsQueryHandler`, `GetStatusHistoryQueryHandler`, `GetMatchingProfileQueryHandler`, `ListJobPostingsForOversightQueryHandler` | Queries | - | US-066, US-082, US-083 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `TaxonomyLookupPort` | Validates category, occupation, skill, education and language codes (FR-56) | Taxonomy cache |
| `PublishingRulePort` | Reads platform settings that gate publishing, for example "only verified employers may publish" (HS-03) and the default expiry period | Administration & Moderation settings query (cached) |
| `FileStoragePort` | Stores a skills file uploaded with the posting (FR-55 "file upload or copy/paste") | Object storage |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `job_posting`. A JSON-LD serializer produces the Schema.org view, which is embedded in the public job page for SEO (SRS 4.1).
- **Deadline scheduler.** It runs every 15 minutes (**Assumption**) under a distributed lock. It finds active or paused postings whose auto-close deadline or expiry has passed, and sends Expire Job Posting for each (PO-27).

### Interface layer

- REST controllers under `/api/v1/job-postings`.
- JSON-LD endpoint.
- Event consumers.
- The scheduler.

## 3. Domain model

**Aggregates and invariants.**

- **Publishing a posting**
  - Allowed only from Draft or Paused.
  - Requires: a title, summary, at least one required skill, contract type, education level, work format (and a location if Physical or Hybrid), category, and a deadline in the future.
  - Every code must be a valid taxonomy code (FR-56).
- **Allowed status transitions**
  - Draft → Active (publish).
  - Active → Paused (pause); Paused → Active (publish again).
  - Active or Paused → Expired: deadline with auto-close, or expiry date (FR-55, FR-58).
  - Expired → Active (renew, with a new future deadline).
  - Any status except Archived → Archived.
  - Active or Paused → TakenDown (moderation).
  - No other transition is allowed.
- **Editing and history**
  - Every status change appends exactly one `StatusHistory` entry (FR-69).
  - A posting that was published once cannot go back to Draft.
  - An extended deadline must be later than the current one (FR-57).
- **Taken down postings**
  - Only an administrator can reverse a take-down (HS-23).
  - A partner cannot edit or reopen it (HS-15, **Assumption**).
- **Imported postings**
  - Always carry `SourceAttribution`: source name and backlink (FR-30).
  - May have no platform employer (HS-17).
  - Are changed only through partner sync (PO-33) or moderation, never by an employer.
- **Visibility**
  - A Targeted posting must name its `TargetAudience`. Until HS-12 is answered, the audience is a list of governorates and/or job seeker groups. **Assumption.**
- **Publishing gate**
  - When the platform setting `requireVerifiedEmployerToPublish` is on, publishing needs `employerVerified` = true. Default off (HS-03).

```mermaid
stateDiagram-v2
  [*] --> Draft : Create Job Posting
  Draft --> Active : Publish Job Posting
  Active --> Paused : Pause Job Posting
  Paused --> Active : Publish Job Posting
  Active --> Expired : Expire Job Posting (PO-27)
  Paused --> Expired : Expire Job Posting (PO-27)
  Expired --> Active : Renew Job Posting
  Active --> TakenDown : Take Down Job Posting (PO-46)
  Paused --> TakenDown : Take Down Job Posting (PO-46)
  Draft --> Archived : Archive Job Posting
  Active --> Archived : Archive Job Posting
  Paused --> Archived : Archive Job Posting
  Expired --> Archived : Archive Job Posting
  TakenDown --> Archived : Archive Job Posting
  Archived --> [*]
```

```mermaid
classDiagram
  class JobPosting {
    <<AggregateRoot>>
    +JobPostingId id
    +EmployerId employerId
    +LocalizedText title
    +LocalizedText summary
    +LocalizedText description
    +List~SkillRequirement~ skills
    +ContractType contractType
    +EducationLevelCode educationLevel
    +Deadline deadline
    +Date validThrough
    +WorkFormat workFormat
    +JobCategoryCode category
    +SalaryRange salary
    +Visibility visibility
    +JobStatus status
    +bool employerVerified
    +SourceAttribution sourceAttribution
    +publish(PublishingRule rule)
    +edit(JobPostingChanges changes)
    +extendDeadline(Deadline newDeadline)
    +setVisibility(Visibility visibility)
    +pause()
    +expire(Instant now)
    +renew(Deadline newDeadline)
    +archive(String reason)
    +takeDown(ModerationAction action)
  }
  class StatusHistory {
    <<Entity>>
    +List~StatusChange~ changes
    +append(StatusChange change)
  }
  class StatusChange {
    <<ValueObject>>
    +JobStatus fromStatus
    +JobStatus toStatus
    +ActorReference changedBy
    +String reason
    +Instant changedAt
  }
  class Deadline {
    <<ValueObject>>
    +Date date
    +bool autoClose
  }
  class Visibility {
    <<ValueObject>>
    +VisibilityKind kind
    +TargetAudience targetAudience
  }
  class WorkFormat {
    <<ValueObject>>
    +WorkFormatKind kind
    +LocationCode location
  }
  class SkillRequirement {
    <<ValueObject>>
    +SkillCode skill
    +bool primary
    +bool required
  }
  class SourceAttribution {
    <<ValueObject>>
    +PartnerSiteId partnerSiteId
    +String partnerJobId
    +Url backlink
    +bool publiclyVisible
  }
  class SchemaOrgJobPostingMapper {
    <<DomainService>>
    +toJsonLd(JobPosting posting) String
  }
  JobPosting *-- "1" StatusHistory
  StatusHistory *-- "1..*" StatusChange
  JobPosting *-- Deadline
  JobPosting *-- Visibility
  JobPosting *-- WorkFormat
  JobPosting *-- "1..*" SkillRequirement
  JobPosting *-- "0..1" SourceAttribution
  SchemaOrgJobPostingMapper ..> JobPosting
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-062 | Job Posting Drafted | Create Job Posting | Employer | JobPosting | Y: Document Intelligence (CV & Job Ad Analysis) | FR-54, FR-55, FR-68 | N |
| EV-064 | Job Posting Published | Publish Job Posting | Employer | JobPosting | Y: Matching, Job Search & Discovery, Partner Job Integration, Activity Tracking | FR-54, FR-56, FR-67, FR-68 | Y |
| EV-065 | Job Posting Edited | Edit Job Posting | Employer | JobPosting | Y: Matching, Document Intelligence (CV & Job Ad Analysis), Job Search & Discovery | FR-57, FR-31 | N |
| EV-066 | Application Deadline Extended | Extend Application Deadline | Employer | JobPosting (Deadline) | Y: Job Search & Discovery | FR-57, FR-31 | N |
| EV-067 | Job Posting Visibility Changed | Set Visibility (public, private, targeted) | Employer | JobPosting (Visibility) | Y: Matching, Recommendation, Job Search & Discovery | FR-57 | N |
| EV-068 | Job Posting Paused | Pause Job Posting | Employer | JobPosting | Y: Matching, Job Search & Discovery | FR-67, FR-68 | N |
| EV-069 | Job Posting Expired | Expire Job Posting | Policy PO-27 | JobPosting | Y: Matching, Job Search & Discovery | FR-55, FR-58, FR-68 | Y |
| EV-070 | Job Posting Renewed | Renew Job Posting | Employer | JobPosting | Y: Matching, Job Search & Discovery | FR-58 | N |
| EV-071 | Job Posting Archived | Archive Job Posting | Employer | JobPosting | Y: Matching, Job Search & Discovery | FR-68, FR-31 | N |
| EV-072 | Job Status Change Recorded | Record Status Change | Policy PO-28 | StatusHistory | Y: Labour Market Analytics, Administration & Moderation | FR-69, FR-45 | N |
| EV-078 | Imported Job Posting Published | Publish Imported Job Posting | Policy PO-32 | JobPosting (with source attribution) | Y: Matching, Document Intelligence (CV & Job Ad Analysis), Job Search & Discovery | FR-30, FR-99, FR-56 | Y |
| EV-121 | Job Posting Taken Down by Moderation | Take Down Job Posting | Policy PO-46 | JobPosting | Y: Matching, Job Search & Discovery | FR-45, FR-68 | N |

Basis noted in the Event Storming for these events:

- EV-121 Job Posting Taken Down by Moderation: SRS + assumption: the resulting job status is not in FR-68's list (hotspot).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-001 | Taxonomy Entry Updated | Skills & Occupation Taxonomy | Refresh the taxonomy cache. Codes retired by the change are flagged on active postings for the employer to update (HS-29). Bulk re-standardisation is PO-49 in Document Intelligence. |
| EV-002 | Reference Dataset Updated | Skills & Occupation Taxonomy | As for EV-001, for reference datasets (education levels, locations, languages). |
| EV-053 | Verified Employer Badge Granted | Employer Verification | Set `employerVerified` = true on all of the employer's postings, so the Verified badge shows (FR-17), and allow publishing when the HS-03 gate is on. |
| EV-060 | Attribution Visibility Configured | Partner Job Integration | Set `SourceAttribution.publiclyVisible` on the partner's postings: public "Source: site" label, or admin-only (FR-35). |
| EV-063 | Job Description Analysed | Document Intelligence (CV & Job Ad Analysis) | Store the analysis (suggested skills, category, experience level) as suggestions on the draft or posting. The employer confirms them on the form. Imported postings accept them automatically. **Assumption.** |
| EV-077 | Source Attribution Tagged | Partner Job Integration | PO-32: Whenever source attribution is tagged, then publish the partner job as a job posting. |
| EV-079 | Partner Job Update Synced | Partner Job Integration | PO-33: Whenever a partner updates or withdraws a job through the API, then apply the change to the job posting by job ID. |
| EV-080 | Partner Job Withdrawn | Partner Job Integration | PO-33: Whenever a partner updates or withdraws a job through the API, then apply the change to the job posting by job ID. |
| EV-114 | Core Entity Added by Administrator | Administration & Moderation | When an administrator adds a job offering (FR-38), run `CreateJobPostingHandler` with the administrator as actor and the chosen employer. |
| EV-119 | Job Offering Suspended | Administration & Moderation | PO-46: Whenever a job offering is suspended or removed by moderation, then take the job posting off public view. |
| EV-120 | Job Offering Removed | Administration & Moderation | PO-46: Whenever a job offering is suspended or removed by moderation, then take the job posting off public view. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-27 | Whenever an application deadline passes on a posting with auto-close on (or the posting reaches its expiry), then expire the posting. | Time: deadline reached | Expire Job Posting | EV-069 Job Posting Expired | SRS |
| PO-28 | Whenever a job posting's status changes, then append the change to its status history. | EV-064 Job Posting Published; EV-068 Job Posting Paused; EV-069 Job Posting Expired; EV-070 Job Posting Renewed; EV-071 Job Posting Archived; EV-121 Job Posting Taken Down by Moderation; EV-078 Imported Job Posting Published | Record Status Change | EV-072 Job Status Change Recorded | SRS |
| PO-32 | Whenever source attribution is tagged, then publish the partner job as a job posting. | EV-077 Source Attribution Tagged | Publish Imported Job Posting | EV-078 Imported Job Posting Published | SRS |
| PO-33 | Whenever a partner updates or withdraws a job through the API, then apply the change to the job posting by job ID. | EV-079 Partner Job Update Synced; EV-080 Partner Job Withdrawn | Edit Job Posting; Archive Job Posting | EV-065 Job Posting Edited; EV-066 Application Deadline Extended; EV-071 Job Posting Archived | SRS |
| PO-46 | Whenever a job offering is suspended or removed by moderation, then take the job posting off public view. | EV-119 Job Offering Suspended; EV-120 Job Offering Removed | Take Down Job Posting | EV-121 Job Posting Taken Down by Moderation | SRS |

**End-to-end flows this context takes part in.**

- **FL-03 Employer job posting to shortlist**: steps 1 (Job Posting Drafted), 3 (Job Posting Published), 4 (Job Status Change Recorded).
- **FL-04 Partner onboarding and job push**: steps 9 (Imported Job Posting Published).
- **FL-05 Partner job update and withdrawal**: steps 2 (Application Deadline Extended), 5 (Job Posting Archived), 6 (Job Status Change Recorded).
- **FL-06 Job posting lifecycle to expiry and renewal**: steps 1 (Job Posting Published), 2 (Job Posting Edited), 3 (Job Posting Paused), 4 (Job Posting Expired), 5 (Job Posting Renewed), 6 (Job Posting Archived), 7 (Job Status Change Recorded).
- **FL-07 Job search with saved-search alert**: steps 7 (Job Posting Published).
- **FL-08 Moderation of an inappropriate posting**: steps 3 (Job Posting Taken Down by Moderation), 4 (Job Status Change Recorded).

## 5. API design

**REST endpoints.** Base path `/api/v1/job-postings`. Each endpoint below is a separate list item.

- **`POST /`**
  - Request: `{ title{ar,en}, summary{ar,en}, description{ar,en}, skills[{skillCode, primary, required}], contractType, educationLevelCode, applicationDeadline{date, autoClose}, workFormat{kind, locationCode?}, gender?, numberOfOpenings, languages[{code, proficiency}], jobLink?, categoryCode, salaryRange?, experienceRange?, visibility }`.
  - Response: `201 { jobPostingId, status: Draft, suggestions: pending }`.
  - Role: `Employer`; `Administrator`.
  - Stories: US-062, US-063, US-064, US-065, US-066.
- **`POST /{jobPostingId}/skills-file`**
  - Request: a multipart file (FR-55 skills upload).
  - Response: `202`; skills are suggested through Document Intelligence.
  - Role: `Employer` (owner).
  - Story: US-062.
- **`PATCH /{jobPostingId}`**
  - Request: the changed fields, with `If-Match`.
  - Response: `200`, or `409` if taken down or archived.
  - Role: `Employer` (owner).
  - Story: US-068.
- **`POST /{jobPostingId}/publish`**
  - Response: `200`, or `422` with the missing fields, or `403` if the verification gate is on.
  - Role: `Employer` (owner); `Administrator`.
  - Story: US-082.
- **`POST /{jobPostingId}/pause`**
  - Response: `200`.
  - Role: `Employer` (owner).
  - Story: US-082.
- **`POST /{jobPostingId}/extend-deadline`**
  - Request: `{ newDeadline }`.
  - Response: `200`, or `422` if not later than the current deadline.
  - Role: `Employer` (owner).
  - Story: US-068.
- **`PUT /{jobPostingId}/visibility`**
  - Request: `{ visibility: Public / Private / Targeted, targetAudience? }`.
  - Response: `200`.
  - Role: `Employer` (owner).
  - Story: US-069.
- **`POST /{jobPostingId}/renew`**
  - Request: `{ newDeadline, validThrough? }`.
  - Response: `200`, or `409` if not expired.
  - Role: `Employer` (owner).
  - Story: US-070.
- **`POST /{jobPostingId}/archive`**
  - Request: `{ reason? }`.
  - Response: `200`.
  - Role: `Employer` (owner); `Administrator`.
  - Story: US-082.
- **`GET /{jobPostingId}`**
  - Response: the posting, with the employer name, the Verified flag and the source label.
  - Role: `Guest` if Active and Public; owner, `Administrator` and `System` always.
  - Story: US-066.
- **`GET /{jobPostingId}/schema-org`**
  - Response: `application/ld+json`, a Schema.org JobPosting.
  - Role: as for `GET /{jobPostingId}`.
  - Story: US-066.
- **`GET /?employerId=me&status=`**
  - Response: the employer's postings, paginated.
  - Role: `Employer`.
  - Story: US-082.
- **`GET /{jobPostingId}/status-history`**
  - Response: `[{ fromStatus, toStatus, changedBy, role, reason, changedAt }]`.
  - Role: `Employer` (owner); `Administrator`.
  - Story: US-083.
- **`GET /{jobPostingId}/matching-profile`**
  - Response: codes and ranges for Matching and Document Intelligence.
  - Role: `System`.
  - Story: US-066.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-062 Job Posting Drafted | `job-posting.JobPostingDrafted.v1` | Document Intelligence (CV & Job Ad Analysis) | `jobPostingId`, `employerId?`, `version`, `source` (Employer / Administrator), `createdAt` |
| EV-064 Job Posting Published | `job-posting.JobPostingPublished.v1` | Matching, Job Search & Discovery, Partner Job Integration, Activity Tracking | `jobPostingId`, `employerId?`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `employerVerified`, `publishedAt` |
| EV-065 Job Posting Edited | `job-posting.JobPostingEdited.v1` | Matching, Document Intelligence (CV & Job Ad Analysis), Job Search & Discovery | `jobPostingId`, `version`, `changedFields[]`, `editedBy` (Employer / Partner / Administrator) |
| EV-066 Application Deadline Extended | `job-posting.ApplicationDeadlineExtended.v1` | Job Search & Discovery | `jobPostingId`, `version`, `previousDeadline`, `newDeadline` |
| EV-067 Job Posting Visibility Changed | `job-posting.JobPostingVisibilityChanged.v1` | Matching, Recommendation, Job Search & Discovery | `jobPostingId`, `version`, `visibility`, `targetAudience?` |
| EV-068 Job Posting Paused | `job-posting.JobPostingPaused.v1` | Matching, Job Search & Discovery | `jobPostingId`, `version`, `pausedAt` |
| EV-069 Job Posting Expired | `job-posting.JobPostingExpired.v1` | Matching, Job Search & Discovery | `jobPostingId`, `version`, `reason` (DeadlineReached / ExpiryReached), `expiredAt` |
| EV-070 Job Posting Renewed | `job-posting.JobPostingRenewed.v1` | Matching, Job Search & Discovery | `jobPostingId`, `version`, `newDeadline`, `validThrough`, `renewedAt` |
| EV-071 Job Posting Archived | `job-posting.JobPostingArchived.v1` | Matching, Job Search & Discovery | `jobPostingId`, `version`, `reason` (Employer / PartnerWithdrawn / Administrator), `archivedAt` |
| EV-072 Job Status Change Recorded | `job-posting.JobStatusChangeRecorded.v1` | Labour Market Analytics, Administration & Moderation | `jobPostingId`, `employerId?`, `partnerSiteId?`, `fromStatus`, `toStatus`, `changedByRole`, `reason`, `jobCategoryCode`, `industryCode`, `locationCode`, `contractType`, `changedAt` (codes let Labour Market Analytics compute trends by sector and region without reading postings) |
| EV-078 Imported Job Posting Published | `job-posting.ImportedJobPostingPublished.v1` | Matching, Document Intelligence (CV & Job Ad Analysis), Job Search & Discovery | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `publishedAt` |
| EV-121 Job Posting Taken Down by Moderation | `job-posting.JobPostingTakenDownByModeration.v1` | Matching, Job Search & Discovery | `jobPostingId`, `version`, `moderationDecisionId`, `action` (Suspended / Removed), `takenDownAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-001 Taxonomy Entry Updated | `taxonomy.TaxonomyEntryUpdated.v1` | Skills & Occupation Taxonomy | `taxonomyVersion`, `kind`, `changes[]` (`code`, `changeType`: Added / Updated / Deprecated / Merged, `replacementCode?`), `changedAt` |
| EV-002 Reference Dataset Updated | `taxonomy.ReferenceDatasetUpdated.v1` | Skills & Occupation Taxonomy | `dataset`, `datasetVersion`, `taxonomyVersion`, `changes[]` (`code`, `changeType`, `replacementCode?`), `appliedAt` |
| EV-053 Verified Employer Badge Granted | `employer-verification.VerifiedEmployerBadgeGranted.v1` | Employer Verification | `employerId`, `verificationRequestId`, `method` (Automatic / Manual), `grantedAt` |
| EV-060 Attribution Visibility Configured | `partner-job-integration.AttributionVisibilityConfigured.v1` | Partner Job Integration | `partnerSiteId`, `publiclyVisible`, `configuredAt` |
| EV-063 Job Description Analysed | `document-intelligence.JobDescriptionAnalysed.v1` | Document Intelligence (CV & Job Ad Analysis) | `jobPostingId`, `postingVersion`, `requiredSkills[]` (`skillCode`, `confidence`), `experienceRange` (`minMonths`, `maxMonths`), `experienceLevel`, `jobCategoryCode`, `occupationCode`, `educationLevelCode`, `languageCodes[]`, `taxonomyVersion`, `modelVersion` |
| EV-077 Source Attribution Tagged | `partner-job-integration.SourceAttributionTagged.v1` | Partner Job Integration | `jobPostingId` (allocated at acceptance), `partnerSiteId`, `partnerJobId`, `sourceName`, `backlinkUrl`, `publiclyVisible`, `mappedJobVersion` (Job Posting reads the mapped job through `GET /partner-jobs/{jobPostingId}/mapped`) |
| EV-079 Partner Job Update Synced | `partner-job-integration.PartnerJobUpdateSynced.v1` | Partner Job Integration | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `changeKind` (Edit / DeadlineExtension), `changedFields[]`, `newDeadline?`, `mappedJobVersion` |
| EV-080 Partner Job Withdrawn | `partner-job-integration.PartnerJobWithdrawn.v1` | Partner Job Integration | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `withdrawalKind` (Closed / Deleted / Deactivated), `withdrawnAt` |
| EV-114 Core Entity Added by Administrator | `administration.CoreEntityAddedByAdministrator.v1` | Administration & Moderation | `adminActionId`, `entityType` (JobSeeker / Employer / JobOffering), `employerId?` (for a job offering), `requestedBy`, `requestedAt` (the entity data is read through `GET /admin-actions/{id}/submitted-data`) |
| EV-119 Job Offering Suspended | `administration.JobOfferingSuspended.v1` | Administration & Moderation | `jobPostingId`, `moderationDecisionId`, `reasonCode`, `decidedBy`, `decidedAt` |
| EV-120 Job Offering Removed | `administration.JobOfferingRemoved.v1` | Administration & Moderation | `jobPostingId`, `moderationDecisionId`, `reasonCode`, `decidedBy`, `decidedAt` |

## 6. Data model

Schema `job_posting`.

| Table | Key fields | Notes |
|---|---|---|
| `job_posting` | `id`, `employer_id?`, `external_employer_name?`, `status`, `take_down_reason?`, `visibility`, `target_audience` (json), `title`, `summary`, `description` (json ar/en), `contract_type`, `work_format`, `location_code`, `education_level_code`, `experience_min_months`, `experience_max_months`, `salary_min`, `salary_max`, `currency`, `gender_requirement?`, `number_of_openings`, `application_deadline`, `auto_close`, `valid_through`, `job_link_url`, `job_category_code`, `occupation_code`, `industry_code`, `employer_verified`, `source` (Employer / Partner / Administrator), `partner_site_id?`, `partner_job_id?`, `backlink_url?`, `attribution_public`, `published_at`, `version` | Unique (`partner_site_id`, `partner_job_id`). Indexes on `status`, `application_deadline` and `valid_through` for the scheduler. |
| `job_posting_skill` | `job_posting_id`, `skill_code`, `primary`, `required` | |
| `job_posting_language` | `job_posting_id`, `language_code`, `proficiency` | |
| `job_status_history` | `id`, `job_posting_id`, `from_status`, `to_status`, `changed_by`, `changed_by_role`, `reason`, `changed_at` | Append-only (FR-69). |
| `analysis_suggestion` | `job_posting_id`, `posting_version`, `suggested_skill_codes[]`, `suggested_category_code`, `suggested_experience_level`, `accepted` | From EV-063. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Skills & Occupation Taxonomy | Published Language | Context Map #2 | Job categories, required skills and qualifications (FR-56). Events: EV-001 Taxonomy Entry Updated, EV-002 Reference Dataset Updated | Published Language, with Job Posting as a conformist. Category, occupation, skill, education level and language codes come from the taxonomy (FR-56), and labels are shown in the user's language. Retired codes are flagged (HS-29). |
| Downstream (consumer) | Partner Job Integration | Anti-Corruption Layer | Context Map #12 | Partner jobs translated to the platform schema, tagged with source and backlink. Events: EV-060 Attribution Visibility Configured, EV-077 Source Attribution Tagged, EV-079 Partner Job Update Synced, EV-080 Partner Job Withdrawn | Anti-Corruption Layer on the partner side. Job Posting only receives clean, already-mapped jobs. EV-077 Source Attribution Tagged starts PO-32, which reads the mapped job through Partner Job Integration's query and publishes it. EV-079 and EV-080 drive PO-33 by `partnerJobId`. EV-060 sets the attribution visibility. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. `Employer` tokens carry the employer ID, which is used for ownership checks. `Administrator` may act on any posting. |
| Downstream (consumer) | Administration & Moderation | Customer / Supplier | Context Map #22 | Suspend or remove job offerings (FR-45). Events: EV-114 Core Entity Added by Administrator, EV-119 Job Offering Suspended, EV-120 Job Offering Removed | Customer / Supplier. EV-119 and EV-120 make PO-46 take the posting down. EV-114 creates a posting for an administrator. Job Posting decides how it applies the decision (state rules); Administration & Moderation decides whether to moderate. |
| Downstream (consumer) | Document Intelligence (CV & Job Ad Analysis) | Domain events | Proposed in Event Storming section 6 | Events: EV-063 Job Description Analysed | Proposed flow. EV-063 provides suggested skills, category and experience level for the employer to confirm. |
| Downstream (consumer) | Employer Verification | Domain events | Proposed in Event Storming section 6 | Events: EV-053 Verified Employer Badge Granted | Proposed flow. EV-053 sets `employerVerified` on all the employer's postings. |
| Upstream (supplier) | Matching | Customer / Supplier | Context Map #6 | Active job postings and requirements (job vector). Events: EV-064 Job Posting Published, EV-065 Job Posting Edited, EV-067 Job Posting Visibility Changed, EV-068 Job Posting Paused, EV-069 Job Posting Expired, EV-070 Job Posting Renewed, EV-071 Job Posting Archived, EV-078 Imported Job Posting Published, EV-121 Job Posting Taken Down by Moderation | Customer / Supplier, with Job Posting as the supplier. Lifecycle events tell Matching when a posting enters, changes or leaves the matchable window. `GET /{jobPostingId}/matching-profile` is the agreed contract. |
| Upstream (supplier) | Administration & Moderation | Domain events | Proposed in Event Storming section 6 | Events: EV-072 Job Status Change Recorded | Proposed flow. EV-072 feeds the administrators' oversight view of active and inactive postings and their changes (FR-45, US-051). |
| Upstream (supplier) | Document Intelligence (CV & Job Ad Analysis) | Domain events | Proposed in Event Storming section 6 | Events: EV-062 Job Posting Drafted, EV-065 Job Posting Edited, EV-078 Imported Job Posting Published | Proposed flow. EV-062, EV-065 and EV-078 start description analysis (PO-25). |
| Upstream (supplier) | Job Search & Discovery | Domain events | Proposed in Event Storming section 6 | Events: EV-064 Job Posting Published, EV-065 Job Posting Edited, EV-066 Application Deadline Extended, EV-067 Job Posting Visibility Changed, EV-068 Job Posting Paused, EV-069 Job Posting Expired, EV-070 Job Posting Renewed, EV-071 Job Posting Archived, EV-078 Imported Job Posting Published, EV-121 Job Posting Taken Down by Moderation | Proposed flow (Event Storming section 6, recommended first). Every lifecycle event updates the search index. Search reads the full posting through `GET /{jobPostingId}` when it indexes. |
| Upstream (supplier) | Labour Market Analytics | Domain events | Proposed in Event Storming section 6 | Events: EV-072 Job Status Change Recorded | Proposed flow. EV-072 carries the category, industry, location and contract type, so posting trends and time-to-fill can be computed without reading postings (FR-120, FR-121). |
| Upstream (supplier) | Partner Job Integration | Domain events | Proposed in Event Storming section 6 | Events: EV-064 Job Posting Published | Proposed flow. EV-064 lets PO-36 export the posting to partner sites that accept exports (FR-100, HS-16). |
| Upstream (supplier) | Recommendation | Domain events | Proposed in Event Storming section 6 | Events: EV-067 Job Posting Visibility Changed | Proposed flow. EV-067 removes private and targeted postings from recommendations they no longer fit. |
| Upstream (supplier) | Activity Tracking | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-064 Job Posting Published | EV-064 Job Posting Published is recorded as employer activity (FR-117). |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Volume | NFR-09 (500 new postings a day), NFR-20 (50,000 active) | A simple relational model, indexed on status and dates. The scheduler works in pages. |
| SEO and standards | SRS 4.1, FR-56 | Schema.org JSON-LD on public job pages. Status changes update `validThrough`, so expired jobs leave search engines. |
| Arabic and English | NFR-85, NFR-90 | Title, summary and description are stored in both languages, or in one with a language tag. Codes are rendered in the reader's language. |
| Gender and politics | NFR-158 to NFR-161 | The gender field (FR-55) is shown with neutral wording and its use is flagged for policy (Matching open question 1). Postings can be moderated (FR-45). |
| Reliability | NFR-58 | Missed scheduler runs catch up on the next run, because it selects every overdue posting. |
| Audit | FR-69, NFR-38 | An append-only status history, plus EV-072 for each change. Partner changes are also audited by Partner Job Integration (FR-36). |
| Error handling | NFR-66, NFR-68 | Validation errors are returned per field, in the user's language. |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The lifecycle and the Schema.org mapping are specific, and the model is moderate in size.

**Adopted:** the Schema.org JobPosting vocabulary itself, as the published standard (FR-56), and a JSON-LD library.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-03 | What can an unverified employer do? Can it publish jobs, see matched candidates and shortlists before verification? | FR-15, FR-17, FR-20, FR-54 | Decides whether verification is a gate (pivotal) or only a trust badge, and shapes the employer onboarding flow and the risk of fake job postings. |
| HS-10 | FR-68 lists statuses draft, active, paused, expired, archived, but FR-45 suspends or removes postings and FR-31 closes, deletes or deactivates them. Which status do those map to? | FR-31, FR-45, FR-68, FR-69 | The JobPosting state machine is incomplete; moderation and partner withdrawal need a defined status and history entry (FR-69). |
| HS-11 | Are 'auto-close at deadline' (FR-55) and 'expiration' (FR-58) the same event? What does renewal reset (deadline, matches, shortlists)? | FR-55, FR-58 | Decides whether there is one Job Posting Expired event or two, and what Matching must do on renewal. |
| HS-12 | What is a 'targeted' job posting (FR-57)? Targeted at whom, and who decides? | FR-57 | Targeting changes who Matching and Search may show the job to; the rule is unspecified. |
| HS-14 | How is a duplicate job defined (FR-27), across partners and against employer-posted jobs? | FR-27, FR-99 | The same vacancy pushed by two partners, or posted by the employer too, would be matched and counted twice in labour statistics. |
| HS-15 | Can a partner update or reopen a posting that MoL suspended (FR-31 vs FR-45)? | FR-31, FR-45 | Partner sync and moderation write to the same JobPosting; precedence must be explicit. |
| HS-17 | Who is the employer behind a partner job? Can partner jobs get the Verified badge, reverse matches and shortlists when the employer is not on the platform? | FR-30, FR-72, FR-77 | Two-way matching (FR-77) and shortlists (FR-72) assume an employer who can see them. |

**New questions from this design.**

1. **Expiry when there is no deadline.** What is the default expiry period for a posting without auto-close? The design uses a platform setting, default 60 days.
2. **Resuming a paused posting.** Is it the same command as publishing? The Event Storming has no *Job Posting Resumed* event.
3. **Salary.** Salary is not among the FR-55 fields, but FR-62, FR-71 and FR-125 need it. Should it be a required field, an optional one, or a range?
4. **Gender field.** Is the gender field (FR-55) a requirement, a preference, or informational only (see Matching)?
