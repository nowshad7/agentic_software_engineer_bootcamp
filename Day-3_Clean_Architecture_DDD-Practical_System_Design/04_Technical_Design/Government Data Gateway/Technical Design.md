# Technical Design: Government Data Gateway

| Field | Value |
|---|---|
| Bounded Context | Government Data Gateway |
| Domain | Government Data Integration (Supporting) |
| SRS | section 3.4.2; FR-104 to FR-109 |
| Key aggregates / entities (Context Map) | ExternalSystemAdapter, VerificationQuery, VerificationResult, DataExchangeAuditRecord |
| User stories | 5 (0 Must = SRS SHALL, Phase 1; 5 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 5 (4 integration events) |
| Events consumed from other contexts | 3 |
| Module / message prefix | `government-data-gateway` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Government Data Gateway/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Government Data Gateway is the platform's single, audited door to government systems: MoL and PEF systems, government ID, company and VAT registries, and educational institution databases.

- **Verification and enrichment.** Data verification and enrichment (FR-104), integration with MoL and PEF systems (FR-105), educational credential verification (FR-106) and identity verification (FR-107).
- **Audit and privacy.** An audit trail of every exchange (FR-108), with privacy rules applied (FR-109).
- **Employer checks.** It also runs the employer registry check for Employer Verification (FR-15).

**Domain and type.** It belongs to Government Data Integration, a **Supporting** domain, built in-house.

- It is an **Anti-Corruption Layer** by design: government formats, protocols and codes stop here.
- Other contexts receive only clean domain results.
- Every FR here is SHOULD, so this is **Phase 2** (SRS 1.2). Phase 1 still ships the event contracts, so that adapters can be added without changing the consumers.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-112](../../02_User_Stories/Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md) | Connect to MoL, PEF and Government Databases | MoL / PEF Administrator | Should | FR-104, FR-105 |
| [US-113](../../02_User_Stories/Government%20Data%20Gateway/US-113%20Verify%20Educational%20Credentials.md) | Verify Educational Credentials | Job Seeker | Should | FR-106 |
| [US-114](../../02_User_Stories/Government%20Data%20Gateway/US-114%20Verify%20Identity%20through%20Government%20ID.md) | Verify Identity through Government ID | Job Seeker | Should | FR-107 |
| [US-115](../../02_User_Stories/Government%20Data%20Gateway/US-115%20Audit%20Trail%20of%20Government%20Data%20Exchanges.md) | Audit Trail of Government Data Exchanges | MoL / PEF Administrator | Should | FR-108 |
| [US-116](../../02_User_Stories/Government%20Data%20Gateway/US-116%20Privacy-Compliant%20Use%20of%20Government%20Data.md) | Privacy-Compliant Use of Government Data | Job Seeker | Should | FR-109 |

**Out of scope.**
- *Deciding what a result means for the business.* Employer Verification decides on the badge; Job Seeker Profile decides how verification shows on the profile.
- *Bulk data migration from MoL and PEF (SRS 6.1).* That is a one-off migration job feeding each context's import use cases (README section 7).
- *Employment outcome data for analytics (EV-128).* Labour Market Analytics owns it. Whether it flows through this gateway is an open question below.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["GovernmentDataController (REST: consented identity checks, enrichment, adapter administration, audit)<br/>GatewayEventConsumer (verification requested, level 2 completed, document uploaded)<br/>RetryScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["CheckRegistrationVatAndMobileNumberHandler<br/>VerifyEducationalCredentialHandler<br/>VerifyIdentityHandler<br/>EnrichProfileFromMolPefRecordsHandler<br/>RecordDataExchangeHandler<br/>ConfigureExternalSystemHandler<br/>Query handlers<br/>Ports: CompanyRegistryPort, VatRegistryPort, CivilRegistryPort, EducationRecordsPort, MolPefRecordsPort, ProfileDataPort, ConsentPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["ExternalSystemAdapter<br/>VerificationQuery<br/>VerificationResult<br/>DataExchangeAuditRecord<br/>PrivacyRulePolicy<br/>ResultTranslation<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Government system adapters (REST, SOAP, XML<br/>via a government service bus if one is mandated)<br/>Secrets vault for credentials and certificates<br/>Circuit breakers and retry queue<br/>PostgreSQL repositories<br/>Job Seeker Profile and Employer Verification clients<br/>Outbox and inbox"]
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
| Aggregate | `ExternalSystemAdapter` | The registered configuration and health of one government system: kind (CompanyRegistry, VatRegistry, CivilRegistry, EducationRecords, MolRecords, PefRecords), enabled flag, protocol, purposes allowed, health. The technical client is in Infrastructure; this aggregate holds the rules about the system. |
| Aggregate root | `VerificationQuery` | One request for verification or enrichment: kind, requesting context, subject (employer or job seeker ID), purpose, consent reference, attempts, status (Pending, Completed, Unavailable). |
| Entity | `VerificationResult` | The translated outcome: per-field results (Matched, Mismatched, NotFound, Unavailable) or enrichment suggestions. It never holds the raw government response. |
| Aggregate | `DataExchangeAuditRecord` | Immutable record of one exchange (FR-108): system, purpose, legal basis or consent, requesting context and actor, pseudonymised subject, data categories, outcome, time. |
| Value objects | `Purpose` (EmployerVerification, CredentialVerification, IdentityVerification, ProfileEnrichment), `ConsentReference`, `FieldOutcome`, `SubjectReference` (pseudonymised) | |
| Domain services | `PrivacyRulePolicy` (FR-109: is this purpose allowed for this system; is consent present when required; which fields may be requested and returned), `ResultTranslation` (government codes to domain outcomes) | |
| Domain events | EV-035, EV-036, EV-037, EV-047, EV-054 | |
| Repository interfaces | `ExternalSystemAdapterRepository`, `VerificationQueryRepository`, `DataExchangeAuditRecordRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `CheckRegistrationVatAndMobileNumberHandler` | Command (from PO-19) | Check Registration, VAT and Mobile Number | US-112 | EV-047 Employer Registry Record Checked |
| `VerifyEducationalCredentialHandler` | Command (from PO-55; or a manual retry) | Verify Educational Credential | US-113 | EV-035 Educational Credential Verified |
| `VerifyIdentityHandler` | Command (job seeker opt-in, FR-107 "options") | Verify Identity | US-114, US-116 | EV-036 Job Seeker Identity Verified |
| `EnrichProfileFromMolPefRecordsHandler` | Command (job seeker consent; **Assumption**: offered after identity is verified) | Enrich Profile From MoL/PEF Records | US-112, US-116 | EV-037 Profile Enriched From Government Data |
| `RecordDataExchangeHandler` | Command (from PO-24) | Record Data Exchange | US-115 | EV-054 Government Data Exchange Audited |
| `ConfigureExternalSystemHandler` | Command | - (**Assumption**: administration of adapters) | US-112 | none |
| `GetAuditTrailQueryHandler` | Query | - | US-115 | - |
| `GetMyGovernmentExchangesQueryHandler` | Query (transparency for the data subject) | - | US-116 | - |
| `GetEnrichmentSuggestionsQueryHandler` | Query (read by Job Seeker Profile) | - | US-112 | - |
| `GetExternalSystemStatusQueryHandler` | Query | - | US-112 | - |

**Ports (driven).** One port per kind of government system, so the domain never sees a protocol.

| Port | Purpose | Adapter |
|---|---|---|
| `CompanyRegistryPort`, `VatRegistryPort` | Registration number, VAT number and registered mobile checks (FR-15) | Adapters for the company registry and tax systems (protocol to be confirmed) |
| `CivilRegistryPort` | Identity verification (FR-107) | Government ID system adapter |
| `EducationRecordsPort` | Credential verification (FR-106) | Ministry of Higher Education or institution adapters |
| `MolPefRecordsPort` | Enrichment and verification against MoL and PEF systems (FR-105) | MoL and PEF adapters |
| `ProfileDataPort` | Reads the education entry or certificate to verify | Job Seeker Profile query API |
| `ConsentPort` | Confirms that the job seeker's consent exists for the purpose | Job Seeker Profile consent records |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Adapters** speak each system's protocol: REST/JSON, SOAP/XML for legacy systems (SRS 4.4), or a government service bus if MoL mandates one (**Assumption**).
- **Credentials and client certificates** live in a secrets vault, never in configuration files (NFR-32).
- **Resilience.** Every adapter has a circuit breaker, a timeout and a retry queue (NFR-59, NFR-69). After the retry limit, the query completes with outcome Unavailable, so the requesting context can fall back, for example to manual verification (HS-21).
- **Persistence.** PostgreSQL schema `government_data_gateway`. Raw responses are not stored. **Assumption**: only the translated outcome and the audit record.

### Interface layer

- REST controller under `/api/v1/government-data`.
- Event consumers for EV-046, EV-021 and EV-032.
- The retry scheduler.

## 3. Domain model

**Aggregates and invariants.**

- **Every exchange**
  - Has exactly one `DataExchangeAuditRecord`, written in the same transaction as the result (PO-24, FR-108). No exchange happens without a stated purpose.
  - Passes `PrivacyRulePolicy` first (FR-109). Identity verification and profile enrichment require the job seeker's recorded consent. Employer checks are covered by the employer's registration terms (**Assumption**).
- **`VerificationQuery`**
  - Returns domain outcomes only. Government identifiers beyond those the requester already holds are never returned.
  - Is idempotent per (kind, subject, related item): a duplicate request while one is pending returns the pending query.
- **`ExternalSystemAdapter`**
  - A disabled adapter makes every query for it complete at once as Unavailable, with a clear reason.

```mermaid
classDiagram
  class ExternalSystemAdapter {
    <<AggregateRoot>>
    +ExternalSystemId id
    +SystemKind kind
    +bool enabled
    +Set~Purpose~ allowedPurposes
    +HealthStatus health
    +allows(Purpose purpose) bool
  }
  class VerificationQuery {
    <<AggregateRoot>>
    +VerificationQueryId id
    +QueryKind kind
    +String requestingContext
    +SubjectReference subject
    +Purpose purpose
    +ConsentReference consent
    +QueryStatus status
    +int attempts
    +VerificationResult result
    +complete(VerificationResult result)
    +markUnavailable(String reason)
  }
  class VerificationResult {
    <<Entity>>
    +List~FieldOutcome~ fieldOutcomes
    +List~EnrichmentSuggestion~ suggestions
    +Instant receivedAt
  }
  class FieldOutcome {
    <<ValueObject>>
    +String field
    +Outcome outcome
  }
  class DataExchangeAuditRecord {
    <<AggregateRoot>>
    +AuditRecordId id
    +ExternalSystemId system
    +VerificationQueryId queryId
    +Purpose purpose
    +String legalBasis
    +SubjectReference subject
    +List~String~ dataCategories
    +Outcome outcome
    +Instant exchangedAt
  }
  class PrivacyRulePolicy {
    <<DomainService>>
    +check(VerificationQuery query, ExternalSystemAdapter system) Decision
  }
  VerificationQuery *-- "0..1" VerificationResult
  VerificationResult *-- "0..*" FieldOutcome
  VerificationQuery --> ExternalSystemAdapter : targets
  DataExchangeAuditRecord --> VerificationQuery : records
  PrivacyRulePolicy ..> VerificationQuery
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-035 | Educational Credential Verified | Verify Educational Credential | Educational Institution Databases | VerificationResult | Y: Job Seeker Profile | FR-104, FR-106 | N |
| EV-036 | Job Seeker Identity Verified | Verify Identity | Government ID System | VerificationResult | Y: Job Seeker Profile | FR-104, FR-107 | N |
| EV-037 | Profile Enriched From Government Data | Enrich Profile From MoL/PEF Records | Government Databases (MoL, PEF, company registry, VAT) | VerificationResult | Y: Job Seeker Profile | FR-104, FR-105 | N |
| EV-047 | Employer Registry Record Checked | Check Registration, VAT and Mobile Number | Government Databases (MoL, PEF, company registry, VAT) | VerificationQuery | Y: Employer Verification | FR-15, FR-104, FR-105 | N |
| EV-054 | Government Data Exchange Audited | Record Data Exchange | Policy PO-24 | DataExchangeAuditRecord | N | FR-108, FR-109 | N |

Basis noted in the Event Storming for these events:

- EV-035 Educational Credential Verified: SRS (SHOULD). Assumption: requested when education or a certificate is added; the SRS does not name the trigger.
- EV-036 Job Seeker Identity Verified: SRS (SHOULD). Trigger not stated: optional per FR-107.
- EV-037 Profile Enriched From Government Data: SRS (SHOULD). What data is enriched is not stated (hotspot).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-021 | Onboarding Level 2 Completed | Job Seeker Profile | PO-55: Whenever a job seeker adds education or a certificate, then request credential verification from the educational institution. |
| EV-032 | Supplementary Document Uploaded | Job Seeker Profile | PO-55: Whenever a job seeker adds education or a certificate, then request credential verification from the educational institution. |
| EV-046 | Employer Verification Requested | Employer Verification | PO-19: Whenever employer verification is requested, then check registration number, VAT number and registered mobile against government databases. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-19 | Whenever employer verification is requested, then check registration number, VAT number and registered mobile against government databases. | EV-046 Employer Verification Requested | Check Registration, VAT and Mobile Number | EV-047 Employer Registry Record Checked | SRS |
| PO-24 | Whenever any data is exchanged with a government system, then write a data-exchange audit record and apply privacy rules. | EV-047 Employer Registry Record Checked; EV-035 Educational Credential Verified; EV-036 Job Seeker Identity Verified; EV-037 Profile Enriched From Government Data | Record Data Exchange | EV-054 Government Data Exchange Audited | SRS |
| PO-55 | Whenever a job seeker adds education or a certificate, then request credential verification from the educational institution. | EV-021 Onboarding Level 2 Completed; EV-032 Supplementary Document Uploaded | Verify Educational Credential | EV-035 Educational Credential Verified | Assumption: trigger not stated in the SRS (FR-106 is a SHOULD). |

**End-to-end flows this context takes part in.**

- **FL-02 Employer registration and verification**: steps 8 (Employer Registry Record Checked), 9 (Government Data Exchange Audited).

## 5. API design

**REST endpoints.** Base path `/api/v1/government-data`. Each endpoint below is a separate list item.

- **`POST /identity-verifications`**
  - Request: `{ jobSeekerId, nationalIdNumber, consent: true }`.
  - Response: `202 { verificationQueryId }`, or `422` if there is no consent.
  - Role: `JobSeeker` (self).
  - Stories: US-114, US-116.
- **`POST /credential-verifications`**
  - Request: `{ jobSeekerId, educationEntryId / certificateId }`.
  - Response: `202 { verificationQueryId }`.
  - Role: `JobSeeker` (self, retry); `System` (PO-55).
  - Story: US-113.
- **`POST /enrichments`**
  - Request: `{ jobSeekerId, consent: true }`.
  - Response: `202 { verificationQueryId }`.
  - Role: `JobSeeker` (self).
  - Stories: US-112, US-116.
- **`GET /queries/{verificationQueryId}`**
  - Response: `{ kind, status, outcome?, completedAt? }`.
  - Role: `JobSeeker` (own); `Administrator`; `System`.
  - Stories: US-113, US-114.
- **`GET /enrichments/{verificationQueryId}/suggestions`**
  - Response: `[{ field, suggestedValue }]` (for the job seeker to accept).
  - Role: `JobSeeker` (own); `System` (Job Seeker Profile).
  - Story: US-112.
- **`GET /external-systems`**
  - Response: `[{ id, kind, enabled, health, lastSuccessAt }]`.
  - Role: `Administrator`.
  - Story: US-112.
- **`PUT /external-systems/{externalSystemId}`**
  - Request: `{ enabled, endpointReference, allowedPurposes[] }`. Credentials go through the vault, never in this body.
  - Response: `200`.
  - Role: `Administrator`.
  - Story: US-112.
- **`GET /audit-records?system=&purpose=&subject=&from=&to=`**
  - Response: the audit records, paginated and exportable as CSV.
  - Role: `Administrator` (auditor permission).
  - Story: US-115.
- **`GET /my-exchanges`**
  - Response: the exchanges about the caller (system, purpose, date, outcome).
  - Role: `JobSeeker`; `Employer`.
  - Story: US-116.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-035 Educational Credential Verified | `government-data-gateway.EducationalCredentialVerified.v1` | Job Seeker Profile | `verificationQueryId`, `jobSeekerId`, `educationEntryId?`, `certificateId?`, `outcome` (Verified / NotVerified / Unavailable), `completedAt` |
| EV-036 Job Seeker Identity Verified | `government-data-gateway.JobSeekerIdentityVerified.v1` | Job Seeker Profile | `verificationQueryId`, `jobSeekerId`, `outcome` (Verified / NotVerified / Unavailable), `completedAt` (no national ID number in the event) |
| EV-037 Profile Enriched From Government Data | `government-data-gateway.ProfileEnrichedFromGovernmentData.v1` | Job Seeker Profile | `verificationQueryId`, `jobSeekerId`, `fieldsAvailable[]` (values are read through `GET /enrichments/{id}/suggestions`), `completedAt` |
| EV-047 Employer Registry Record Checked | `government-data-gateway.EmployerRegistryRecordChecked.v1` | Employer Verification | `verificationRequestId`, `employerId`, `fieldOutcomes[]` (`field`: RegistrationNumber / VatNumber / Mobile, `outcome`: Matched / Mismatched / NotFound / Unavailable), `registryStatus` (Active / Inactive / Unknown), `checkedAt` |

EV-054 Government Data Exchange Audited is not an integration event. The audit trail is queried from this context. **Recommendation**: also ship the audit records to the central log store for tamper-evident retention.

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-021 Onboarding Level 2 Completed | `job-seeker-profile.OnboardingLevel2Completed.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `educationEntryIds[]`, `certificateIds[]`, `completionPercentage` |
| EV-032 Supplementary Document Uploaded | `job-seeker-profile.SupplementaryDocumentUploaded.v1` | Job Seeker Profile | `documentId`, `jobSeekerId`, `documentType`, `certificateId?`, `uploadedAt` |
| EV-046 Employer Verification Requested | `employer-verification.EmployerVerificationRequested.v1` | Employer Verification | `verificationRequestId`, `employerId`, `registrationNumber`, `vatNumber?`, `registeredMobile` (company identifiers needed by the government check; the topic is readable only by Government Data Gateway) |

## 6. Data model

Schema `government_data_gateway`.

| Table | Key fields | Notes |
|---|---|---|
| `external_system` | `id`, `kind`, `protocol`, `endpoint_reference`, `credentials_reference` (vault key), `allowed_purposes[]`, `enabled`, `health_status`, `last_success_at` | |
| `verification_query` | `id`, `kind`, `requesting_context`, `subject_type`, `subject_id`, `related_id?`, `purpose`, `consent_reference?`, `status`, `attempts`, `requested_at`, `completed_at?` | Unique pending query per (`kind`, `subject_id`, `related_id`). |
| `verification_result` | `verification_query_id` (PK), `field_outcomes` (json), `received_at` | |
| `enrichment_suggestion` | `verification_query_id`, `field`, `suggested_value` (encrypted), `expires_at` | Purged when accepted or rejected, or after 30 days. |
| `data_exchange_audit_record` | `id`, `external_system_id`, `verification_query_id`, `purpose`, `legal_basis`, `consent_reference?`, `subject_reference` (pseudonymised), `data_categories[]`, `direction`, `outcome`, `requested_by_context`, `requested_by_actor`, `exchanged_at` | Append-only. Retention per HS-19. **Assumption**: 7 years. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. Job seekers call the consented endpoints with their own token. Audit queries need an `Administrator` with the auditor permission. |
| Downstream (consumer) | Employer Verification | Domain events | Proposed in Event Storming section 6 | Events: EV-046 Employer Verification Requested | Proposed flow. EV-046 is the asynchronous request. It carries the identifiers to check, and the answer is EV-047. Employer Verification never calls this context synchronously. |
| Downstream (consumer) | Job Seeker Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-021 Onboarding Level 2 Completed, EV-032 Supplementary Document Uploaded | Proposed flow. EV-021 and EV-032 trigger credential verification (PO-55). The education entry or certificate is read through `ProfileDataPort`. Identity verification and enrichment start only from the job seeker's own consented request. |
| Upstream (supplier) | Employer Verification | Anti-Corruption Layer | Context Map #14 | Registration and VAT verification results (FR-15). Events: EV-047 Employer Registry Record Checked | **Anti-Corruption Layer.** EV-047 carries only per-field domain outcomes and the registry status, translated from the registry's own codes by `ResultTranslation`. |
| Upstream (supplier) | Job Seeker Profile | Anti-Corruption Layer | Context Map #15 | Identity and educational credential verification (FR-106, FR-107). Events: EV-035 Educational Credential Verified, EV-036 Job Seeker Identity Verified, EV-037 Profile Enriched From Government Data | **Anti-Corruption Layer.** EV-035, EV-036 and EV-037 carry verification outcomes and *which* fields can be enriched. Values are fetched through the suggestions query, and the job seeker decides whether to accept them (PO-54). |

**External government systems.** These are not bounded contexts: MoL, PEF, the government ID system, the company and VAT registries, and educational institutions. Each sits behind its own port and adapter, so a system that is late or missing (SRS 2.7 Dependencies 1) only disables one adapter.

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Privacy and compliance | FR-109, NFR-36, NFR-39, NFR-40, NFR-42 | Purpose limitation and consent checks in `PrivacyRulePolicy`. Yes/no checks are preferred over pulling records. Pseudonymised subjects in the audit. A DPIA is needed for identity and enrichment flows. |
| Audit | FR-108, NFR-38, NFR-121 | One immutable audit record per exchange, written in the same transaction as the result. Queryable and exportable for regulators. |
| Fault tolerance | NFR-55, NFR-59, NFR-69 | Circuit breakers per system. Asynchronous queries with a retry queue. A clear Unavailable outcome after the retry limit. |
| Security | NFR-30, NFR-32, NFR-45 | Mutual TLS or signed requests where the government systems support them. Credentials in a vault. A dedicated egress allow-list. |
| Availability | NFR-50, NFR-51 | Platform availability never depends on government uptime: every flow has a fallback (manual verification; profile without the verified mark). |
| Maintainability | NFR-103, NFR-117 | Adapters are configured, not hard-coded. A new government system is a new adapter behind an existing port kind. |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The value is the rules: purpose, consent, translation and audit. These are specific to MoL, PEF and Palestinian regulation.

**Adopted:** standard HTTP and SOAP client libraries, a resilience library (circuit breaker and retry), a secrets vault, and the government's own service bus or API catalogue if MoL mandates one.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-19 | What survives account deletion (FR-10) given activity retention (FR-118), the admin audit log (FR-41) and the government data-exchange audit (FR-108)? | FR-10, FR-41, FR-108, FR-118 | Deletion and retention pull in opposite directions; each context must know what to erase and what to anonymise. |
| HS-21 | When are government identity and credential checks run (FR-104 to FR-107 are SHOULD), are they mandatory, and what happens when the government systems are unavailable? | FR-104, FR-105, FR-106, FR-107 | The SRS lists MoL/PEF data availability as a dependency. The verification flows need a fallback and a defined trigger. |

**New questions from this design.**

1. **Which systems exist.** Which government systems actually expose APIs, and with what protocols and access agreements (SRS 2.7 Assumption 1, Dependency 1)? Is there a national government service bus that all exchanges must use?
2. **Legal basis for employer checks.** What is the legal basis for checking an employer's mobile number against government records (FR-15)?
3. **Audit retention.** How long must the audit records be kept, and may they survive the subject's account deletion (HS-19)?
4. **Employment outcomes.** Do employment outcomes (FR-126) come from MoL systems through this gateway? If so, add a *Employment Outcome Fetched* exchange for Labour Market Analytics.
