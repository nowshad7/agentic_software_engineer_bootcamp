# Technical Design: Employer Verification

| Field | Value |
|---|---|
| Bounded Context | Employer Verification |
| Domain | Employer Management & Verification (Supporting) |
| SRS | section 3.1.2; FR-15 to FR-17 |
| Key aggregates / entities (Context Map) | VerificationRequest (root), VerificationResult, VerifiedBadge |
| User stories | 3 (3 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 6 (4 integration events) |
| Events consumed from other contexts | 4 |
| Module / message prefix | `employer-verification` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Employer Verification/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Employer Verification decides whether an employer is who it claims to be, and grants the Verified Employer badge.

- **Automatic verification** first: the registration number, VAT number and registered mobile are checked against government records (FR-15).
- **Manual verification** by MoL when the automatic check fails (FR-16).
- **The badge** on verified companies (FR-17).

**Domain and type.** It belongs to Employer Management & Verification, a **Supporting** domain, built in-house.

- The process is small but trust-critical.
- Four of its six events are pivotal in the Event Storming (EV-048, EV-049, EV-051, EV-053).

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-018](../../02_User_Stories/Employer%20Verification/US-018%20Automatic%20Employer%20Verification.md) | Automatic Employer Verification | Employer | Must | FR-15 |
| [US-019](../../02_User_Stories/Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md) | Manual Employer Verification by MoL | MoL / PEF Administrator | Must | FR-16 |
| [US-020](../../02_User_Stories/Employer%20Verification/US-020%20Verified%20Employer%20Badge.md) | Verified Employer Badge | Job Seeker | Must | FR-17 |

**Out of scope.**
- *Talking to government systems.* Government Data Gateway is the Anti-Corruption Layer that does it. This context only sees the domain result, EV-047.
- *The MoL pending-registrations queue screen and the approval action (FR-40).* Administration & Moderation owns them; its EV-050 tells this context about an approval (HS-02).
- *Showing the badge.* Employer Account & Company Profile, Job Posting and Job Search & Discovery show it, from EV-053.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["EmployerVerificationController (REST)<br/>VerificationEventConsumer (account activated, document uploaded, registry checked, pending registration approved)<br/>VerificationTimeoutScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["RequestAutomaticVerificationHandler<br/>RecordAutomaticVerificationResultHandler<br/>VerifyEmployerManuallyHandler<br/>RejectEmployerVerificationHandler<br/>GrantVerifiedEmployerBadgeHandler<br/>AttachEvidenceHandler<br/>Query handlers<br/>Ports: EmployerDetailsPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["VerificationRequest<br/>VerificationResult<br/>VerifiedBadge<br/>VerificationMatchingRule<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Employer Account query client<br/>Outbox and inbox"]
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
| Aggregate root | `VerificationRequest` | One verification attempt for one employer. Status: Requested, AutomaticallyVerified, AutomaticCheckFailed (awaiting MoL), ManuallyVerified, Rejected. Holds the identifiers checked, the evidence document IDs and the decision. |
| Entity | `VerificationResult` | The outcome of one check: the government registry check or the MoL decision. Holds a per-field result (registration number, VAT number, mobile: Matched, Mismatched, NotFound, Unavailable), the source and the time. |
| Aggregate | `VerifiedBadge` | One per employer: granted or not, method (Automatic / Manual), granted at, source request. |
| Value objects | `RegistrationNumber`, `VatNumber`, `MobileNumber`, `FieldCheckResult`, `VerificationMethod`, `RejectionReason` | |
| Domain service | `VerificationMatchingRule` | Decides automatic success. **Assumption**: the registration number and VAT number must both match an active record, and the mobile must match the registered one. Anything else fails, and Unavailable after retries counts as a failure. |
| Domain events | EV-046, EV-048, EV-049, EV-051, EV-052, EV-053 | |
| Repository interfaces | `VerificationRequestRepository`, `VerifiedBadgeRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `RequestAutomaticVerificationHandler` | Command (from PO-18; or by the employer or an administrator to retry) | Request Automatic Verification | US-018 | EV-046 Employer Verification Requested |
| `RecordAutomaticVerificationResultHandler` | Command (from PO-20) | Record Automatic Verification Result | US-018 | EV-048 Employer Automatically Verified or EV-049 Automatic Verification Failed |
| `VerifyEmployerManuallyHandler` | Command (from PO-22) | Verify Employer Manually | US-019 | EV-051 Employer Manually Verified |
| `RejectEmployerVerificationHandler` | Command (MoL Verification Officer) | Reject Employer Verification | US-019 | EV-052 Employer Verification Rejected |
| `GrantVerifiedEmployerBadgeHandler` | Command (from PO-23) | Grant Verified Employer Badge | US-020 | EV-053 Verified Employer Badge Granted |
| `AttachEvidenceHandler` | Event reaction (EV-045) | - | US-019 | none |
| `GetVerificationStatusQueryHandler` | Query | - | US-018, US-020 | - |
| `GetVerificationCaseQueryHandler` | Query (evidence and check results for the MoL officer) | - | US-019 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `EmployerDetailsPort` | Registration number, company ID, VAT number and mobile at request time | Employer Account & Company Profile `GET /verification-details` |
| `EventPublisher` | Integration events | Outbox |

Government access is not a port of this context. The request is an event (EV-046), and Government Data Gateway answers with EV-047. This keeps the slow external call fully asynchronous (NFR-59).

### Infrastructure layer

- **Persistence.** PostgreSQL schema `employer_verification`.
- **Timeout.** `VerificationTimeoutScheduler` closes requests that got no EV-047 within the timeout. **Assumption**: 24 hours. It records an Unavailable result, so PO-20 sends the case to MoL instead of leaving it waiting forever (HS-21).

### Interface layer

- REST controller under `/api/v1/employer-verifications`.
- Event consumers.

## 3. Domain model

**Aggregates and invariants.**

- **`VerificationRequest` (one at a time)**
  - At most one open request per employer.
  - A new request can be opened only after the previous one is Rejected, or by an administrator.
- **`VerificationRequest` (allowed transitions)**
  - Requested → AutomaticallyVerified, or Requested → AutomaticCheckFailed.
  - AutomaticCheckFailed → ManuallyVerified, or AutomaticCheckFailed → Rejected.
  - No other transition is allowed. Manual verification is only possible after automatic verification has failed (FR-16: "if automatic verification fails").
- **`VerificationRequest` (decisions)**
  - A manual decision records the officer's user account ID and a reason, and is final for that request.
- **`VerifiedBadge`**
  - Granted only from a request in AutomaticallyVerified or ManuallyVerified (PO-23).
  - Granting is idempotent: a second grant is a no-op.

```mermaid
stateDiagram-v2
  [*] --> Requested : Request Automatic Verification
  Requested --> AutomaticallyVerified : registry records match
  Requested --> AutomaticCheckFailed : mismatch, not found or unavailable
  AutomaticCheckFailed --> ManuallyVerified : MoL approves (EV-050)
  AutomaticCheckFailed --> Rejected : MoL rejects
  AutomaticallyVerified --> [*]
  ManuallyVerified --> [*]
  Rejected --> [*]
```

```mermaid
classDiagram
  class VerificationRequest {
    <<AggregateRoot>>
    +VerificationRequestId id
    +EmployerId employerId
    +VerificationStatus status
    +RegistrationNumber registrationNumber
    +VatNumber vatNumber
    +MobileNumber registeredMobile
    +List~CompanyDocumentId~ evidence
    +List~VerificationResult~ results
    +recordAutomaticResult(VerificationResult result, VerificationMatchingRule rule)
    +verifyManually(UserAccountId officer)
    +reject(UserAccountId officer, RejectionReason reason)
    +attachEvidence(CompanyDocumentId documentId)
  }
  class VerificationResult {
    <<Entity>>
    +ResultSource source
    +List~FieldCheckResult~ fieldResults
    +Instant recordedAt
  }
  class FieldCheckResult {
    <<ValueObject>>
    +String field
    +CheckOutcome outcome
  }
  class VerifiedBadge {
    <<AggregateRoot>>
    +EmployerId employerId
    +bool granted
    +VerificationMethod method
    +Instant grantedAt
    +grant(VerificationRequest request)
  }
  class VerificationMatchingRule {
    <<DomainService>>
    +isVerified(List~FieldCheckResult~ results) bool
  }
  VerificationRequest *-- "0..*" VerificationResult
  VerificationResult *-- "1..*" FieldCheckResult
  VerifiedBadge ..> VerificationRequest : granted from
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-046 | Employer Verification Requested | Request Automatic Verification | Policy PO-18 | VerificationRequest | Y: Government Data Gateway | FR-15 | N |
| EV-048 | Employer Automatically Verified | Record Automatic Verification Result | Policy PO-20 | VerificationRequest | N | FR-15 | Y |
| EV-049 | Automatic Verification Failed | Record Automatic Verification Result | Policy PO-20 | VerificationRequest | Y: Administration & Moderation, Notification | FR-15, FR-16 | Y |
| EV-051 | Employer Manually Verified | Verify Employer Manually | Policy PO-22 | VerificationRequest | N | FR-16 | Y |
| EV-052 | Employer Verification Rejected | Reject Employer Verification | MoL Verification Officer | VerificationRequest | Y: Employer Account & Company Profile, Notification | FR-16 | N |
| EV-053 | Verified Employer Badge Granted | Grant Verified Employer Badge | Policy PO-23 | VerifiedBadge | Y: Employer Account & Company Profile, Job Posting, Job Search & Discovery, Notification | FR-17 | Y |

Basis noted in the Event Storming for these events:

- EV-046 Employer Verification Requested: SRS + assumption: requested automatically once the account is activated and a registration number is on file.
- EV-052 Employer Verification Rejected: Assumption: the SRS states only the positive outcome of manual verification; a rejection outcome is inferred (hotspot).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-042 | Employer Account Activated | Identity & Access | PO-18: Whenever an employer account is activated and a registration number is on file, then request automatic verification. |
| EV-045 | Company Document Uploaded | Employer Account & Company Profile | `AttachEvidenceHandler` adds the document to the employer's open `VerificationRequest` as evidence for the MoL officer (FR-16). If no request is open, it is kept for the next one. |
| EV-047 | Employer Registry Record Checked | Government Data Gateway | PO-20: Whenever the government check returns, then mark the employer automatically verified if the records match, otherwise record the failure. |
| EV-050 | Pending Employer Registration Approved | Administration & Moderation | PO-22: Whenever MoL approves a pending employer registration, then record the employer as manually verified. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-18 | Whenever an employer account is activated and a registration number is on file, then request automatic verification. | EV-042 Employer Account Activated | Request Automatic Verification | EV-046 Employer Verification Requested | Assumption: trigger timing not stated in the SRS. |
| PO-20 | Whenever the government check returns, then mark the employer automatically verified if the records match, otherwise record the failure. | EV-047 Employer Registry Record Checked | Record Automatic Verification Result | EV-048 Employer Automatically Verified; EV-049 Automatic Verification Failed | SRS |
| PO-22 | Whenever MoL approves a pending employer registration, then record the employer as manually verified. | EV-050 Pending Employer Registration Approved | Verify Employer Manually | EV-051 Employer Manually Verified | Assumption: FR-40 approval and FR-16 manual verification are one decision (hotspot). |
| PO-23 | Whenever an employer is verified, automatically or manually, then grant the Verified Employer badge. | EV-048 Employer Automatically Verified; EV-051 Employer Manually Verified | Grant Verified Employer Badge | EV-053 Verified Employer Badge Granted | SRS |

**End-to-end flows this context takes part in.**

- **FL-02 Employer registration and verification**: steps 7 (Employer Verification Requested), 10 (Automatic Verification Failed), 12 (Employer Manually Verified), 13 (Verified Employer Badge Granted).

## 5. API design

**REST endpoints.** Base path `/api/v1/employer-verifications`. Each endpoint below is a separate list item.

- **`GET /employers/{employerId}`**
  - Response: `{ status, method?, badge: { granted, grantedAt }, lastResult: { fieldResults[] } }`.
  - Role: `Employer` (own); `Administrator`; `VerificationOfficer`.
  - Stories: US-018, US-020.
- **`POST /employers/{employerId}/requests`**
  - Response: `202 { verificationRequestId }`, or `409` if a request is already open.
  - Role: `Employer` (own; after a rejection); `Administrator`.
  - Story: US-018.
- **`GET /requests/{verificationRequestId}`**
  - Response: `{ employerId, status, identifiers, evidence[], results[] }`.
  - Role: `VerificationOfficer`; `Administrator`.
  - Story: US-019.
- **`POST /requests/{verificationRequestId}/reject`**
  - Request: `{ reasonCode, comment{ar,en}? }` with `If-Match`.
  - Response: `200`, or `409` if the request is not awaiting MoL.
  - Role: `VerificationOfficer`.
  - Story: US-019.
- **`GET /badges/{employerId}`**
  - Response: `{ granted, method, grantedAt }`.
  - Role: `Guest`, any role.
  - Story: US-020.

Manual *approval* is made in Administration & Moderation's pending-registrations queue (FR-40), which publishes EV-050 (HS-02). Rejection is exposed here because the Event Storming gives EV-052 to this context. The admin queue screen calls this endpoint.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-046 Employer Verification Requested | `employer-verification.EmployerVerificationRequested.v1` | Government Data Gateway | `verificationRequestId`, `employerId`, `registrationNumber`, `vatNumber?`, `registeredMobile` (company identifiers needed by the government check; the topic is readable only by Government Data Gateway) |
| EV-049 Automatic Verification Failed | `employer-verification.AutomaticVerificationFailed.v1` | Administration & Moderation, Notification | `verificationRequestId`, `employerId`, `companyName{ar,en}`, `failureReasons[]` (Mismatch / NotFound / Unavailable per field), `checkedAt` |
| EV-052 Employer Verification Rejected | `employer-verification.EmployerVerificationRejected.v1` | Employer Account & Company Profile, Notification | `verificationRequestId`, `employerId`, `reasonCode`, `decidedBy`, `decidedAt` |
| EV-053 Verified Employer Badge Granted | `employer-verification.VerifiedEmployerBadgeGranted.v1` | Employer Account & Company Profile, Job Posting, Job Search & Discovery, Notification | `employerId`, `verificationRequestId`, `method` (Automatic / Manual), `grantedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-042 Employer Account Activated | `identity-access.EmployerAccountActivated.v1` | Identity & Access | `userAccountId`, `employerId`, `activatedAt` |
| EV-045 Company Document Uploaded | `employer-account.CompanyDocumentUploaded.v1` | Employer Account & Company Profile | `documentId`, `employerId`, `documentType` (RegistrationCertificate / Other), `uploadedAt` |
| EV-047 Employer Registry Record Checked | `government-data-gateway.EmployerRegistryRecordChecked.v1` | Government Data Gateway | `verificationRequestId`, `employerId`, `fieldOutcomes[]` (`field`: RegistrationNumber / VatNumber / Mobile, `outcome`: Matched / Mismatched / NotFound / Unavailable), `registryStatus` (Active / Inactive / Unknown), `checkedAt` |
| EV-050 Pending Employer Registration Approved | `administration.PendingEmployerRegistrationApproved.v1` | Administration & Moderation | `verificationRequestId`, `employerId`, `decidedBy`, `note?`, `decidedAt` |

## 6. Data model

Schema `employer_verification`.

| Table | Key fields | Notes |
|---|---|---|
| `verification_request` | `id`, `employer_id`, `status`, `method?`, `registration_number`, `vat_number`, `registered_mobile`*, `requested_at`, `decided_at?`, `decided_by?`, `rejection_reason?`, `version` | Partial unique index: one open request per employer. |
| `verification_result` | `id`, `verification_request_id`, `source` (GovernmentRegistry / MoLDecision / Timeout), `field_results` (json), `recorded_at` | |
| `verification_evidence` | `verification_request_id`, `company_document_id`, `attached_at` | |
| `verified_badge` | `employer_id` (PK), `granted`, `method`, `granted_at`, `verification_request_id` | |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Government Data Gateway | Anti-Corruption Layer | Context Map #14 | Registration and VAT verification results (FR-15). Events: EV-047 Employer Registry Record Checked | Anti-Corruption Layer on the gateway side. This context publishes EV-046 and receives EV-047 Employer Registry Record Checked as clean per-field results (Matched / Mismatched / NotFound / Unavailable). It never sees government formats, endpoints or credentials. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions. Events: EV-042 Employer Account Activated | EV-042 Employer Account Activated triggers PO-18. Tokens with the `VerificationOfficer` role gate the rejection endpoint. |
| Downstream (consumer) | Administration & Moderation | Customer / Supplier | Context Map #23 | Manual MoL verification decisions (FR-16, FR-40). Events: EV-050 Pending Employer Registration Approved | Customer / Supplier. The MoL approval in the pending queue is EV-050 Pending Employer Registration Approved, and PO-22 turns it into EV-051 (assuming one decision, HS-02). Rejections arrive as a direct command (`POST /requests/{id}/reject`) from the queue screen. |
| Downstream (consumer) | Employer Account & Company Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-045 Company Document Uploaded | Proposed flow. EV-045 adds evidence. Employer identifiers are read through `EmployerDetailsPort` when a request opens, so the request keeps a snapshot of what was checked. |
| Upstream (supplier) | Administration & Moderation | Domain events | Proposed in Event Storming section 6 | Events: EV-049 Automatic Verification Failed | Proposed flow. EV-049 Automatic Verification Failed puts the employer in the MoL pending queue (PO-21), with the failure reasons and the evidence count. |
| Upstream (supplier) | Employer Account & Company Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-052 Employer Verification Rejected, EV-053 Verified Employer Badge Granted | Proposed flow. EV-052 and EV-053 update the employer's verification status and badge. |
| Upstream (supplier) | Government Data Gateway | Domain events | Proposed in Event Storming section 6 | Events: EV-046 Employer Verification Requested | Proposed flow. EV-046 Employer Verification Requested is the asynchronous request to the gateway (PO-19). |
| Upstream (supplier) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-053 Verified Employer Badge Granted | Proposed flow. EV-053 sets `employerVerified` on the employer's postings, so the badge shows next to them (FR-17). It may also gate publishing (HS-03). |
| Upstream (supplier) | Job Search & Discovery | Domain events | Proposed in Event Storming section 6 | Events: EV-053 Verified Employer Badge Granted | Proposed flow. EV-053 updates the search index, so results show the badge and can be filtered by verified employers. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-049 Automatic Verification Failed, EV-052 Employer Verification Rejected, EV-053 Verified Employer Badge Granted | EV-049 (to the employer: manual review pending), EV-052 (rejection with reason) and EV-053 (badge granted) trigger PO-16. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Fault tolerance | NFR-55, NFR-59, NFR-69 | Fully asynchronous. Government slowness never blocks registration. The timeout scheduler hands stuck cases to MoL. |
| Trust and integrity | FR-17, NFR-38 | Every decision is recorded with the actor, time, reason and evidence. Badges only come from a verified request. |
| Privacy | FR-109, NFR-39 | Only the identifiers needed are sent. The mobile number is encrypted. Field results store outcomes, not government data. |
| Security | NFR-24 | Rejection requires the `VerificationOfficer` role, which is distinct from general administrators (FR-16 names MoL). |
| Arabic and English | NFR-85 | Rejection reasons are codes with bilingual text. An optional officer comment can be given in both languages. |
| Audit | FR-41 | The MoL officer's action is also written to the admin audit log by Administration & Moderation (PO-44 covers EV-050). |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). It is a small state machine with MoL-specific rules. There is nothing to buy. The government integration it depends on is isolated in Government Data Gateway.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-02 | Are FR-40 'approve pending employer registrations' and FR-16 'MoL manual verification' one decision or two? | FR-16, FR-17, FR-40 | If they are two, an employer can be approved but unverified (or the reverse) and the badge rule (FR-17) needs a clearer trigger. Today the map assumes one MoL decision. |
| HS-03 | What can an unverified employer do? Can it publish jobs, see matched candidates and shortlists before verification? | FR-15, FR-17, FR-20, FR-54 | Decides whether verification is a gate (pivotal) or only a trust badge, and shapes the employer onboarding flow and the risk of fake job postings. |
| HS-04 | What happens if MoL also cannot verify an employer? Is there a rejection, an appeal, a notification? | FR-16 | The SRS only describes success. A Verification Rejected event and its consequences (account limits, retries) are inferred. |

**New questions from this design.**

1. **Badge revocation.** Can the badge be revoked: an employer banned (EV-116), a registration expired, fraud found? The SRS has no event for it. Revocation would need a new event, *Verified Employer Badge Revoked*.
2. **Matching rule.** What exactly counts as a match? Must all three fields (registration number, VAT number and mobile) match, or is the registration number enough?
3. **Timeout.** How long may a government check take before the case goes to MoL? The design assumes 24 hours.
4. **Asymmetric decisions.** Approval is an Administration & Moderation event, but rejection is a command here. Should both decisions live in one context (HS-02)?
