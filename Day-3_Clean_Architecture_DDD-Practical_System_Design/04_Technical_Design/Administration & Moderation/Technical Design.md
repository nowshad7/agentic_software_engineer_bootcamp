# Technical Design: Administration & Moderation

| Field | Value |
|---|---|
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration (Supporting) |
| SRS | section 3.1.4; FR-37 to FR-42, FR-45 |
| Key aggregates / entities (Context Map) | AdminAction, ModerationDecision, SystemSetting, AdminAuditLog |
| User stories | 10 (10 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 10 (8 integration events) |
| Events consumed from other contexts | 3 |
| Module / message prefix | `administration` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Administration & Moderation/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Administration & Moderation gives MoL/PEF administrators control over the platform's people, employers and jobs:

- **People and entities.** A user management interface (FR-37); adding and managing job seekers, employers and job offerings (FR-38); approving, banning or deactivating accounts and resetting credentials (FR-39).
- **Support and approvals.** Helping with account recovery, and approving pending employer registrations (FR-40).
- **Jobs.** Overseeing job offerings, and suspending or removing inappropriate ones (FR-45).
- **Platform.** System settings (FR-42).
- **Audit.** An audit log of every administrative action (FR-41).

**Domain and type.** It belongs to Platform Administration, a **Supporting** domain, built in-house.

- It decides; the owning contexts apply. A ban is decided here and enforced by Identity & Access. A suspension is decided here and applied by Job Posting.
- So it never edits another context's data.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-041](../../02_User_Stories/Administration%20%26%20Moderation/US-041%20Administrator%20User%20Management%20Interface.md) | Administrator User Management Interface | MoL / PEF Administrator | Must | FR-37, FR-39 |
| [US-042](../../02_User_Stories/Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md) | Add and Manage Job Seekers, Employers and Job Offerings | MoL / PEF Administrator | Must | FR-38 |
| [US-043](../../02_User_Stories/Administration%20%26%20Moderation/US-043%20Approve%2C%20Ban%20or%20Deactivate%20User%20Accounts.md) | Approve, Ban or Deactivate User Accounts | MoL / PEF Administrator | Must | FR-39 |
| [US-044](../../02_User_Stories/Administration%20%26%20Moderation/US-044%20Reset%20User%20Account%20Credentials.md) | Reset User Account Credentials | MoL / PEF Administrator | Must | FR-39 |
| [US-045](../../02_User_Stories/Administration%20%26%20Moderation/US-045%20Assist%20Users%20with%20Account%20Recovery%20and%20Technical%20Issues.md) | Assist Users with Account Recovery and Technical Issues | MoL / PEF Administrator | Must | FR-40 |
| [US-046](../../02_User_Stories/Administration%20%26%20Moderation/US-046%20Approve%20Pending%20Employer%20Registrations.md) | Approve Pending Employer Registrations | MoL / PEF Administrator | Must | FR-40 |
| [US-047](../../02_User_Stories/Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md) | Audit Log of Administrative Actions | MoL / PEF Administrator | Must | FR-41 |
| [US-048](../../02_User_Stories/Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md) | Define and Update System Settings | MoL / PEF Administrator | Must | FR-42 |
| [US-051](../../02_User_Stories/Administration%20%26%20Moderation/US-051%20Oversee%20Active%20and%20Inactive%20Job%20Postings.md) | Oversee Active and Inactive Job Postings | MoL / PEF Administrator | Must | FR-45 |
| [US-052](../../02_User_Stories/Administration%20%26%20Moderation/US-052%20Suspend%20or%20Remove%20Inappropriate%20Job%20Offerings.md) | Suspend or Remove Inappropriate Job Offerings | MoL / PEF Administrator | Must | FR-45 |

**Out of scope.**
- *Taxonomies and reference files (FR-43, FR-44).* Skills & Occupation Taxonomy owns them, though administrators use the same admin UI.
- *Password and session policy, and roles and permissions (FR-50 to FR-52).* Identity & Access owns them (EV-004, EV-005).
- *Matching weights and thresholds.* Matching owns them.
- *Statistics downloads (FR-46).* That is Labour Market Analytics.
- *The employer verification decision record and the badge.* Employer Verification owns them; this context only holds the MoL approval step (HS-02).

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["UserManagementController (REST)<br/>EntityAdministrationController (REST)<br/>PendingEmployerRegistrationController (REST)<br/>JobOfferingOversightController (REST)<br/>SystemSettingController (REST, plus a settings query for other contexts)<br/>AdminAuditLogController (REST)<br/>AdministrationEventConsumer (verification failed, job status change, partner change)"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["AddCoreEntityHandler<br/>ApproveUserAccountHandler<br/>BanUserAccountHandler<br/>DeactivateUserAccountHandler<br/>ResetAccountCredentialsHandler<br/>AssistAccountRecoveryHandler<br/>QueueForManualVerificationHandler<br/>ApprovePendingEmployerRegistrationHandler<br/>SuspendJobOfferingHandler<br/>RemoveJobOfferingHandler<br/>ChangeSystemSettingHandler<br/>RecordAdministrativeActionHandler<br/>Query handlers<br/>Ports: UserDirectoryPort, IdentitySupportPort, EmployerVerificationPort, JobPostingQueryPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["AdminAction<br/>ModerationDecision<br/>SystemSetting<br/>AdminAuditLog<br/>PendingEmployerRegistration (read model)<br/>JobOfferingOversight (read model)<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories (audit log hash-chained)<br/>Identity & Access, Job Seeker Profile, Employer Account, Employer Verification and Job Posting clients<br/>Settings cache publisher<br/>Outbox and inbox"]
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
| Aggregate | `AdminAction` | One administrative act: type (AddCoreEntity, ApproveAccount, DeactivateAccount, ResetCredentials, AssistRecovery), actor, target, reason, the data submitted (for entity creation), and status. |
| Aggregate | `ModerationDecision` | A decision that restricts something: BanUser, SuspendJobOffering, RemoveJobOffering, ApprovePendingEmployerRegistration. Holds a reason code tied to platform policy, a note, the decider, and an optional reversal (HS-23). |
| Aggregate | `SystemSetting` | Key, typed value, bilingual description, scope, version (FR-42). Examples: `requireVerifiedEmployerToPublish`, `defaultPostingExpiryDays`, `maxUploadSizeMegabytes`, `maintenanceNotice`. |
| Aggregate | `AdminAuditLog` | An append-only, hash-chained record of every administrative action (FR-41). |
| Read model | `PendingEmployerRegistration` | The MoL queue (FR-40): employer, failure reasons, evidence count, queued at. Fed by EV-049. |
| Read model | `JobOfferingOversight` | Active and inactive postings with their recent changes and source (FR-45). Fed by EV-072 and EV-085. |
| Value objects | `ReasonCode`, `TargetReference` (type and ID), `SettingValue`, `AuditHash` | |
| Domain events | EV-003, EV-050, EV-114 to EV-120, EV-122 | |
| Repository interfaces | `AdminActionRepository`, `ModerationDecisionRepository`, `SystemSettingRepository`, `AdminAuditLogRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `AddCoreEntityHandler` | Command | Add Job Seeker, Employer or Job Offering | US-042 | EV-114 Core Entity Added by Administrator |
| `ApproveUserAccountHandler` | Command | Approve User Account | US-043 | EV-115 User Account Approved |
| `BanUserAccountHandler` | Command | Ban User Account | US-043 | EV-116 User Account Banned |
| `DeactivateUserAccountHandler` | Command | Deactivate User Account | US-043 | EV-117 User Account Deactivated by Administrator |
| `ResetAccountCredentialsHandler` | Command | Reset Account Credentials | US-044, US-045 | EV-118 Account Credentials Reset by Administrator |
| `AssistAccountRecoveryHandler` | Command (resend the activation OTP, or unlock the account, through `IdentitySupportPort`; **Assumption**) | - | US-045 | none (audited by PO-44) |
| `QueueForManualVerificationHandler` | Command (from PO-21) | Queue for Manual Verification | US-046 | none (adds to the queue read model) |
| `ApprovePendingEmployerRegistrationHandler` | Command | Approve Pending Employer Registration | US-046 | EV-050 Pending Employer Registration Approved |
| `SuspendJobOfferingHandler` | Command | Suspend Job Offering | US-052 | EV-119 Job Offering Suspended |
| `RemoveJobOfferingHandler` | Command | Remove Job Offering | US-052 | EV-120 Job Offering Removed |
| `ChangeSystemSettingHandler` | Command | Change System Setting | US-048 | EV-003 System Setting Changed |
| `RecordAdministrativeActionHandler` | Command (from PO-44) | Record Administrative Action | US-047 | EV-122 Administrative Action Audited |
| `ListUsersQueryHandler` | Query (composes account status from Identity & Access with profile summaries) | - | US-041 | - |
| `ListJobOfferingsQueryHandler` | Query | - | US-051 | - |
| `ListPendingEmployerRegistrationsQueryHandler` | Query | - | US-046 | - |
| `SearchAuditLogQueryHandler` | Query | - | US-047 | - |
| `GetSettingsQueryHandler` | Query (also used by other contexts) | - | US-048 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `UserDirectoryPort` | Lists accounts with their status and role, plus profile summaries (FR-37, FR-39) | Identity & Access admin query, plus the Job Seeker Profile and Employer Account queries |
| `IdentitySupportPort` | Support actions that are not decisions: resend activation, unlock after lockout (FR-40) | Identity & Access admin API |
| `EmployerVerificationPort` | Shows the verification case, and forwards a MoL rejection | Employer Verification API |
| `JobPostingQueryPort` | Posting details and status history for oversight | Job Posting query API |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `administration`.
- **Tamper-evident audit.** Each audit entry stores the hash of the previous one (**Recommendation**), and entries are also shipped to the central log store (NFR-38, NFR-121).
- **Settings.** Settings are cached by other contexts and refreshed on change. EV-003 is not an integration event in the Event Storming; consumers poll the settings query with an ETag instead.

### Interface layer

- REST under `/api/v1/admin`.
- Event consumers for EV-049, EV-072 and EV-085.

## 3. Domain model

**Aggregates and invariants.**

- **Every action**
  - Every administrative command produces exactly one `AdminAuditLog` entry (PO-44). The entry records the actor, role, action, target, reason, source IP and time.
  - Restrictive decisions (ban, suspend, remove, deactivate) require a reason code (NFR-161).
  - An administrator cannot ban or deactivate their own account.
- **Employer approval**
  - Allowed only for an employer that is in the pending queue, by a `VerificationOfficer` (FR-16, FR-40).
- **`ModerationDecision`**
  - A decision is reversible only by a new, audited decision. **Assumption**, HS-23.
- **`SystemSetting`**
  - A value must match the setting's type and allowed range.
  - Every change keeps the previous version.
- **`AdminAuditLog`**
  - Never updated or deleted by the application.
  - Its retention is governed by policy (HS-19). **Assumption**: 7 years.

```mermaid
classDiagram
  class AdminAction {
    <<AggregateRoot>>
    +AdminActionId id
    +AdminActionType type
    +UserAccountId actor
    +TargetReference target
    +ReasonCode reason
    +String submittedData
    +ActionStatus status
  }
  class ModerationDecision {
    <<AggregateRoot>>
    +ModerationDecisionId id
    +ModerationKind kind
    +TargetReference target
    +ReasonCode reason
    +String note
    +UserAccountId decidedBy
    +Instant decidedAt
    +Instant reversedAt
    +reverse(UserAccountId by, String note)
  }
  class SystemSetting {
    <<AggregateRoot>>
    +String key
    +SettingValue value
    +SettingType type
    +LocalizedText description
    +int version
    +change(SettingValue newValue, UserAccountId by)
  }
  class AdminAuditLog {
    <<AggregateRoot>>
    +append(AuditEntry entry)
  }
  class AuditEntry {
    <<ValueObject>>
    +long sequence
    +UserAccountId actor
    +String role
    +String action
    +TargetReference target
    +String details
    +String sourceIp
    +Instant occurredAt
    +AuditHash previousHash
    +AuditHash hash
  }
  class PendingEmployerRegistration {
    <<ReadModel>>
    +VerificationRequestId verificationRequestId
    +EmployerId employerId
    +List~String~ failureReasons
    +Instant queuedAt
  }
  class JobOfferingOversight {
    <<ReadModel>>
    +JobPostingId jobPostingId
    +String status
    +Instant lastChangedAt
    +String source
  }
  AdminAuditLog *-- "0..*" AuditEntry
  AdminAction ..> AuditEntry : recorded as
  ModerationDecision ..> AuditEntry : recorded as
  SystemSetting ..> AuditEntry : recorded as
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-003 | System Setting Changed | Change System Setting | MoL/PEF Administrator | SystemSetting | N | FR-42 | N |
| EV-050 | Pending Employer Registration Approved | Approve Pending Employer Registration | MoL Verification Officer | ModerationDecision | Y: Employer Verification | FR-40, FR-16 | N |
| EV-114 | Core Entity Added by Administrator | Add Job Seeker, Employer or Job Offering | MoL/PEF Administrator | AdminAction | Y: Job Seeker Profile, Employer Account & Company Profile, Job Posting | FR-37, FR-38 | N |
| EV-115 | User Account Approved | Approve User Account | MoL/PEF Administrator | AdminAction | Y: Identity & Access | FR-39 | N |
| EV-116 | User Account Banned | Ban User Account | MoL/PEF Administrator | ModerationDecision | Y: Identity & Access | FR-39 | Y |
| EV-117 | User Account Deactivated by Administrator | Deactivate User Account | MoL/PEF Administrator | AdminAction | Y: Identity & Access | FR-39 | N |
| EV-118 | Account Credentials Reset by Administrator | Reset Account Credentials | MoL/PEF Administrator | AdminAction | Y: Identity & Access, Notification | FR-39, FR-40 | N |
| EV-119 | Job Offering Suspended | Suspend Job Offering | MoL/PEF Administrator | ModerationDecision | Y: Job Posting | FR-45 | Y |
| EV-120 | Job Offering Removed | Remove Job Offering | MoL/PEF Administrator | ModerationDecision | Y: Job Posting | FR-45 | N |
| EV-122 | Administrative Action Audited | Record Administrative Action | Policy PO-44 | AdminAuditLog | N | FR-41 | N |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-049 | Automatic Verification Failed | Employer Verification | PO-21: Whenever automatic verification fails, then place the employer in the MoL pending registrations queue for manual verification. |
| EV-072 | Job Status Change Recorded | Job Posting | Update the `JobOfferingOversight` read model: status, last change, change count (FR-45, US-051). |
| EV-085 | Partner Job Change Audited | Partner Job Integration | Add the partner change to the posting's oversight entry, so administrators see which partner created or changed it (FR-36). |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-21 | Whenever automatic verification fails, then place the employer in the MoL pending registrations queue for manual verification. | EV-049 Automatic Verification Failed | Queue for Manual Verification | EV-050 Pending Employer Registration Approved; EV-052 Employer Verification Rejected | SRS |
| PO-44 | Whenever an administrator takes an action, then record it in the admin audit log. | EV-003 System Setting Changed; EV-114 Core Entity Added by Administrator; EV-115 User Account Approved; EV-116 User Account Banned; EV-117 User Account Deactivated by Administrator; EV-118 Account Credentials Reset by Administrator; EV-119 Job Offering Suspended; EV-120 Job Offering Removed; EV-050 Pending Employer Registration Approved | Record Administrative Action | EV-122 Administrative Action Audited | SRS |

**End-to-end flows this context takes part in.**

- **FL-02 Employer registration and verification**: steps 11 (Pending Employer Registration Approved).
- **FL-08 Moderation of an inappropriate posting**: steps 1 (Job Offering Suspended), 2 (Administrative Action Audited).

## 5. API design

**REST endpoints.** Base path `/api/v1/admin`. Each endpoint below is a separate list item.

- **`GET /users`**
  - Request: `type` (JobSeeker, Employer, Administrator), `status`, `q`, `cursor`.
  - Response: `[{ userAccountId, type, displayName, status, createdAt, lastSignInAt }]` (masked contact data).
  - Role: `Administrator`.
  - Story: US-041.
- **`POST /job-seekers`**, **`POST /employers`**, **`POST /job-offerings`**
  - Request: the entity's data (as the owning context's form). For a job offering, also `employerId`.
  - Response: `202 { adminActionId }`. The owning context creates the entity on EV-114.
  - Role: `Administrator`.
  - Story: US-042.
- **`POST /users/{userAccountId}/approve`**
  - Request: `{ note? }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-043.
- **`POST /users/{userAccountId}/ban`**
  - Request: `{ reasonCode, note }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-043.
- **`POST /users/{userAccountId}/deactivate`**
  - Request: `{ reasonCode, note }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-043.
- **`POST /users/{userAccountId}/reset-credentials`**
  - Request: `{ kind: Password / MultiFactor }`.
  - Response: `200`. The user is notified and must set new credentials.
  - Role: `Administrator`.
  - Stories: US-044, US-045.
- **`POST /support/account-recovery`**
  - Request: `{ userAccountId, action: ResendActivation / Unlock }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-045.
- **`GET /pending-employer-registrations`**
  - Response: `[{ verificationRequestId, employerId, companyName, failureReasons[], evidenceCount, queuedAt }]`.
  - Role: `VerificationOfficer`.
  - Story: US-046.
- **`POST /pending-employer-registrations/{verificationRequestId}/approve`**
  - Request: `{ note? }`.
  - Response: `200`.
  - Role: `VerificationOfficer`.
  - Story: US-046.
- **`GET /job-offerings`**
  - Request: `status`, `changedSince`, `source`, `employerId`.
  - Response: the postings, with status and recent changes.
  - Role: `Administrator`.
  - Story: US-051.
- **`POST /job-offerings/{jobPostingId}/suspend`**
  - Request: `{ reasonCode, note }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-052.
- **`POST /job-offerings/{jobPostingId}/remove`**
  - Request: `{ reasonCode, note }`.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-052.
- **`GET /settings`**
  - Response: `[{ key, value, type, description }]`, with an `ETag`.
  - Role: `Administrator`; `System` (read).
  - Story: US-048.
- **`PUT /settings/{key}`**
  - Request: `{ value }` with `If-Match`.
  - Response: `200`, or `422` for a wrong type or range.
  - Role: `Administrator`.
  - Story: US-048.
- **`GET /audit-log`**
  - Request: `actor`, `action`, `targetType`, `targetId`, `from`, `to`, `cursor`.
  - Response: the audit entries, exportable as CSV.
  - Role: `Administrator` with the auditor permission.
  - Story: US-047.
- **`GET /admin-actions/{adminActionId}/submitted-data`**
  - Response: the entity data an administrator submitted.
  - Role: `System` (Job Seeker Profile, Employer Account & Company Profile, Job Posting).
  - Story: US-042.

Rejecting a pending employer is done from the same queue screen, through Employer Verification's `POST /requests/{id}/reject` (see that design).

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-050 Pending Employer Registration Approved | `administration.PendingEmployerRegistrationApproved.v1` | Employer Verification | `verificationRequestId`, `employerId`, `decidedBy`, `note?`, `decidedAt` |
| EV-114 Core Entity Added by Administrator | `administration.CoreEntityAddedByAdministrator.v1` | Job Seeker Profile, Employer Account & Company Profile, Job Posting | `adminActionId`, `entityType` (JobSeeker / Employer / JobOffering), `employerId?` (for a job offering), `requestedBy`, `requestedAt` (the entity data is read through `GET /admin-actions/{id}/submitted-data`) |
| EV-115 User Account Approved | `administration.UserAccountApproved.v1` | Identity & Access | `userAccountId`, `adminActionId`, `approvedBy`, `approvedAt` |
| EV-116 User Account Banned | `administration.UserAccountBanned.v1` | Identity & Access | `userAccountId`, `moderationDecisionId`, `reasonCode`, `bannedBy`, `bannedAt` |
| EV-117 User Account Deactivated by Administrator | `administration.UserAccountDeactivatedByAdministrator.v1` | Identity & Access | `userAccountId`, `adminActionId`, `reasonCode`, `deactivatedBy`, `deactivatedAt` |
| EV-118 Account Credentials Reset by Administrator | `administration.AccountCredentialsResetByAdministrator.v1` | Identity & Access, Notification | `userAccountId`, `adminActionId`, `resetKind` (Password / MultiFactor), `requestedBy`, `requestedAt` |
| EV-119 Job Offering Suspended | `administration.JobOfferingSuspended.v1` | Job Posting | `jobPostingId`, `moderationDecisionId`, `reasonCode`, `decidedBy`, `decidedAt` |
| EV-120 Job Offering Removed | `administration.JobOfferingRemoved.v1` | Job Posting | `jobPostingId`, `moderationDecisionId`, `reasonCode`, `decidedBy`, `decidedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-049 Automatic Verification Failed | `employer-verification.AutomaticVerificationFailed.v1` | Employer Verification | `verificationRequestId`, `employerId`, `companyName{ar,en}`, `failureReasons[]` (Mismatch / NotFound / Unavailable per field), `checkedAt` |
| EV-072 Job Status Change Recorded | `job-posting.JobStatusChangeRecorded.v1` | Job Posting | `jobPostingId`, `employerId?`, `partnerSiteId?`, `fromStatus`, `toStatus`, `changedByRole`, `reason`, `jobCategoryCode`, `industryCode`, `locationCode`, `contractType`, `changedAt` (codes let Labour Market Analytics compute trends by sector and region without reading postings) |
| EV-085 Partner Job Change Audited | `partner-job-integration.PartnerJobChangeAudited.v1` | Partner Job Integration | `auditEntryId`, `jobPostingId`, `partnerSiteId`, `action` (Created / Updated / Withdrawn), `changedFields[]`, `recordedAt` |

## 6. Data model

Schema `administration`.

| Table | Key fields | Notes |
|---|---|---|
| `admin_action` | `id`, `type`, `actor_user_account_id`, `target_type`, `target_id?`, `reason_code?`, `submitted_data` (encrypted json), `status`, `created_at` | `submitted_data` is purged once the owning context has created the entity. |
| `moderation_decision` | `id`, `kind`, `target_type`, `target_id`, `reason_code`, `note`, `decided_by`, `decided_at`, `reversed_by?`, `reversed_at?` | |
| `system_setting` | `key` (PK), `value` (json), `type`, `allowed_range` (json), `description` (json ar/en), `version`, `updated_by`, `updated_at` | |
| `system_setting_history` | `key`, `version`, `value`, `changed_by`, `changed_at` | |
| `admin_audit_entry` | `sequence` (PK), `actor_user_account_id`, `role`, `action`, `target_type`, `target_id`, `details` (json), `source_ip`, `occurred_at`, `previous_hash`, `hash` | Append-only. Insert-only database grant. |
| `pending_employer_registration` | `verification_request_id` (PK), `employer_id`, `company_name` (json), `failure_reasons[]`, `evidence_count`, `queued_at`, `status` | Read model. |
| `job_offering_oversight` | `job_posting_id` (PK), `status`, `last_changed_at`, `change_count`, `source`, `partner_site_id?`, `last_partner_change` (json) | Read model. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist on tokens. `Administrator` and `VerificationOfficer` roles. MFA is required for every administrator (NFR-22). `UserDirectoryPort` and `IdentitySupportPort` call Identity & Access's admin API for account listings and support actions. |
| Downstream (consumer) | Employer Verification | Domain events | Proposed in Event Storming section 6 | Events: EV-049 Automatic Verification Failed | Proposed flow. EV-049 Automatic Verification Failed triggers PO-21, which queues the employer for MoL review with the failure reasons. The verification case details are read through `EmployerVerificationPort` when an officer opens it. |
| Downstream (consumer) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-072 Job Status Change Recorded | Proposed flow. EV-072 Job Status Change Recorded feeds the oversight read model (FR-45). Details and full history are read through `JobPostingQueryPort` on demand. |
| Downstream (consumer) | Partner Job Integration | Domain events | Proposed in Event Storming section 6 | Events: EV-085 Partner Job Change Audited | Proposed flow. EV-085 Partner Job Change Audited feeds the oversight view with partner provenance (FR-36). |
| Upstream (supplier) | Job Posting | Customer / Supplier | Context Map #22 | Suspend or remove job offerings (FR-45). Events: EV-114 Core Entity Added by Administrator, EV-119 Job Offering Suspended, EV-120 Job Offering Removed | Customer / Supplier (Context Map #22). EV-119 and EV-120 are moderation decisions. Job Posting applies them through PO-46 and reports back through EV-121 and EV-072. |
| Upstream (supplier) | Employer Verification | Customer / Supplier | Context Map #23 | Manual MoL verification decisions (FR-16, FR-40). Events: EV-050 Pending Employer Registration Approved | Customer / Supplier (Context Map #23). EV-050 is the MoL approval. Employer Verification records it as manual verification (PO-22) and grants the badge (PO-23). |
| Upstream (supplier) | Employer Account & Company Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-114 Core Entity Added by Administrator | Proposed flow. EV-114 with `entityType` Employer. The employer is created from the submitted data. |
| Upstream (supplier) | Identity & Access | Domain events | Proposed in Event Storming section 6 | Events: EV-115 User Account Approved, EV-116 User Account Banned, EV-117 User Account Deactivated by Administrator, EV-118 Account Credentials Reset by Administrator | Proposed flow. EV-115, EV-116, EV-117 and EV-118 change the account: approve, disable sign-in (PO-45), or force a credential reset. Identity & Access owns the account state; this context owns the decision. |
| Upstream (supplier) | Job Seeker Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-114 Core Entity Added by Administrator | Proposed flow. EV-114 with `entityType` JobSeeker. The job seeker is created from the submitted data (HS-27). |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-118 Account Credentials Reset by Administrator | EV-118 triggers PO-16, which tells the user that their credentials were reset and how to set new ones. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Security | NFR-22, NFR-24, NFR-144 | MFA for all administrators. Role separation between `Administrator`, `VerificationOfficer` and the auditor permission. Restrictive actions require a reason. |
| Audit | FR-41, NFR-38, NFR-121 | A hash-chained, append-only log, shipped to the central log store, and searchable and exportable. |
| Privacy | NFR-31, NFR-39 | Contact data is masked in user lists. Submitted entity data is purged after creation. Reading a person's full profile is itself audited. |
| Configuration without code | NFR-103, NFR-153 | Typed settings with bilingual descriptions and version history. Other contexts read them through a cached query. |
| Moderation | NFR-147, NFR-161 | Suspend and remove postings, ban users, with reason codes tied to the platform's content policy. |
| Usability | NFR-143, NFR-145 | One admin console that composes all the admin screens. Bulk actions are out of scope for Phase 1. **Assumption.** |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The decisions and the audit are specific to MoL and PEF policy.

**Adopted:** an admin UI component library. The decisions are enforced by the adopted identity provider and by the owning contexts.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-02 | Are FR-40 'approve pending employer registrations' and FR-16 'MoL manual verification' one decision or two? | FR-16, FR-17, FR-40 | If they are two, an employer can be approved but unverified (or the reverse) and the badge rule (FR-17) needs a clearer trigger. Today the map assumes one MoL decision. |
| HS-10 | FR-68 lists statuses draft, active, paused, expired, archived, but FR-45 suspends or removes postings and FR-31 closes, deletes or deactivates them. Which status do those map to? | FR-31, FR-45, FR-68, FR-69 | The JobPosting state machine is incomplete; moderation and partner withdrawal need a defined status and history entry (FR-69). |
| HS-15 | Can a partner update or reopen a posting that MoL suspended (FR-31 vs FR-45)? | FR-31, FR-45 | Partner sync and moderation write to the same JobPosting; precedence must be explicit. |
| HS-19 | What survives account deletion (FR-10) given activity retention (FR-118), the admin audit log (FR-41) and the government data-exchange audit (FR-108)? | FR-10, FR-41, FR-108, FR-118 | Deletion and retention pull in opposite directions; each context must know what to erase and what to anonymise. |
| HS-20 | Does a deactivation or deletion request take effect immediately, or does an administrator approve it? | FR-10, FR-39 | Decides whether 'Requested' is followed by a separate 'Deactivated' event and who issues it. |
| HS-23 | What are the semantics of ban, deactivate and suspend (FR-39, FR-45)? Are they reversible, and what does the user see? | FR-39, FR-45 | Three admin actions with unclear differences; each needs its own event and recovery path. |
| HS-27 | When an administrator adds a job seeker or employer (FR-38), how is the account activated and how is consent captured? | FR-38, FR-02, FR-14 | Admin-created accounts bypass self-registration and the OTP activation events. |

**New questions from this design.**

1. **Reason codes.** What are the platform's content and conduct policies, and their reason codes, for bans and job removals (NFR-161)? Who writes them?
2. **Approving user accounts.** Is approval needed for all user accounts or only some (FR-39 "approve")? Today only employers have an approval step (FR-40).
3. **Admin roles.** Which administrator roles exist: MoL versus PEF, read-only auditor, content editor? Can a PEF administrator moderate MoL data?
