# Technical Design: Employer Account & Company Profile

| Field | Value |
|---|---|
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification (Supporting) |
| SRS | section 3.1.2; FR-13, FR-18 to FR-21 |
| Key aggregates / entities (Context Map) | Employer / Company (root), CompanyProfile, CompanyDocument, EmployerDashboard |
| User stories | 7 (7 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 4 (2 integration events) |
| Events consumed from other contexts | 8 |
| Module / message prefix | `employer-account` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Employer Account & Company Profile/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** This context owns the employer as an organisation on the platform:

- stepwise registration (FR-13);
- the public company profile page with openings and background (FR-18);
- logo, images and company documents (FR-19, FR-21);
- the employer dashboard for postings, matched job seekers, shortlists and key metrics (FR-20).

**Domain and type.** It belongs to Employer Management & Verification, a **Supporting** domain, built in-house.

- Verification is a separate context (Employer Verification) because it has its own process, actors and rules.
- This context only shows the verification result.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-015](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-015%20Employer%20Registration%20Level%201%20Company%20Identity.md) | Employer Registration Level 1 Company Identity | Employer | Must | FR-13 |
| [US-017](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md) | Employer Registration Level 2 Company Details | Employer | Must | FR-13 |
| [US-021](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-021%20Company%20Profile%20Page.md) | Company Profile Page | Job Seeker | Must | FR-18 |
| [US-022](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-022%20Upload%20Company%20Logo%20and%20Images.md) | Upload Company Logo and Images | Employer | Must | FR-19 |
| [US-023](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-023%20Manage%20Company%20Documents.md) | Manage Company Documents | Employer | Must | FR-19, FR-21 |
| [US-024](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-024%20Employer%20Dashboard%20for%20Postings%20and%20Metrics.md) | Employer Dashboard for Postings and Metrics | Employer | Must | FR-20 |
| [US-025](../../02_User_Stories/Employer%20Account%20%26%20Company%20Profile/US-025%20View%20Matched%20Job%20Seekers%20and%20Build%20Shortlists.md) | View Matched Job Seekers and Build Shortlists | Employer | Must | FR-20 |

**Out of scope.**
- *Account credentials and OTP activation (FR-14).* That is Identity & Access.
- *Automatic and manual verification and the badge decision (FR-15 to FR-17).* That is Employer Verification.
- *Job posting management.* That is Job Posting; the dashboard links to it.
- *Matched job seekers, candidate recommendations, shortlists and talent pools.* Those are Matching and Recommendation. The dashboard reads them; it does not own them (HS-09).

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["EmployerRegistrationController (REST)<br/>CompanyProfileController (REST)<br/>CompanyDocumentController (REST)<br/>EmployerDashboardController (REST)<br/>PublicCompanyPageController (REST, guest read)<br/>EmployerEventConsumer"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["RegisterEmployerHandler<br/>SubmitLevelTwoCompanyDetailsHandler<br/>UploadLogoAndImagesHandler<br/>UploadCompanyDocumentHandler<br/>RemoveCompanyDocumentHandler<br/>ActivateEmployerHandler<br/>ApplyVerificationOutcomeHandler<br/>CreateEmployerByAdministratorHandler<br/>Dashboard projection handlers<br/>Query handlers<br/>Ports: IdentityAccountPort, FileStoragePort, MalwareScanPort, JobPostingQueryPort, CandidateQueryPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["Employer<br/>Company<br/>CompanyProfile<br/>CompanyDocument<br/>EmployerDashboard (read model)<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Object storage adapter (public bucket for logos and images, private bucket for documents)<br/>Malware scanner<br/>Identity provider admin client<br/>Job Posting, Matching and Recommendation query clients<br/>Outbox and inbox"]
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
| Aggregate root | `Employer` / `Company` | The organisation. The Context Map's "Employer / Company" is one aggregate, named `Employer` in code with `Company` as its identity data: company name, email, mobile, company ID, registration number, onboarding level, account status, verification status and `verified` flag (projection). |
| Entity | `CompanyProfile` | Level 2 details (FR-13) and the public page content (FR-18): website, industry, company size, address, description, logo and images (FR-19). The Event Storming names it as the aggregate of EV-043 and EV-044; it is kept inside `Employer`, so that the profile and the registration data change in one transaction. |
| Aggregate | `CompanyDocument` | An uploaded registration certificate or other supplementary document (FR-19, FR-21). Its own aggregate, because files have their own lifecycle. |
| Read model | `EmployerDashboard` | Per employer and posting: status, matched count, shortlist size, new candidate recommendations, talent-pool saves (FR-20). Built from events and queries, never edited directly. |
| Value objects | `CompanyName` (bilingual), `RegistrationNumber`, `CompanyIdentifier`, `IndustryCode`, `CompanySize`, `Address`, `EmailAddress`, `MobileNumber`, `VerificationStatus`, `DocumentType` | |
| Domain events | EV-040, EV-043, EV-044, EV-045 | |
| Repository interfaces | `EmployerRepository`, `CompanyDocumentRepository`, `EmployerDashboardRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `RegisterEmployerHandler` | Command | Register Employer (Level 1) | US-015 | EV-040 Employer Registered |
| `SubmitLevelTwoCompanyDetailsHandler` | Command | Submit Level 2 Company Details | US-017 | EV-043 Company Profile Completed |
| `UploadLogoAndImagesHandler` | Command | Upload Logo and Images | US-022 | EV-044 Company Logo and Images Uploaded |
| `UploadCompanyDocumentHandler` | Command | Upload Company Document | US-023 | EV-045 Company Document Uploaded |
| `RemoveCompanyDocumentHandler` | Command (**Assumption**: "manage uploaded documents", FR-19) | - | US-023 | none |
| `ActivateEmployerHandler` | Event reaction (EV-042) | - | US-015 | none |
| `ApplyVerificationOutcomeHandler` | Event reaction (EV-052, EV-053) | - | US-017 (badge shown on the profile) | none |
| `CreateEmployerByAdministratorHandler` | Event reaction (EV-114) | - | US-015 (administrator path) | EV-040 (channel `Administrator`) |
| `ProjectDashboardHandler` | Event projection (EV-089, EV-090, EV-093, EV-096) | - | US-024, US-025 | none |
| `GetPublicCompanyPageQueryHandler` | Query | - | US-021 | - |
| `GetEmployerDashboardQueryHandler` | Query (composes own data, the Job Posting query and the dashboard read model) | - | US-024 | - |
| `GetMatchedJobSeekersQueryHandler` | Query (delegates to Matching and Recommendation; shortlist edits go to Recommendation's `TalentPool` API) | - | US-025 | - |
| `GetVerificationDetailsQueryHandler` | Query (for Employer Verification) | - | US-015 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `IdentityAccountPort` | Creates the pending employer user account with the credentials (README 2.3) | Identity provider admin API |
| `FileStoragePort`, `MalwareScanPort` | Logos, images and documents | Object storage, antivirus |
| `JobPostingQueryPort` | The employer's postings with status, for the dashboard and the public page openings (FR-18) | Job Posting query API |
| `CandidateQueryPort` | Matched job seekers, shortlists, recommendations and talent pools | Matching and Recommendation query APIs |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `employer_account`.
- **Files.** Logos and images go in a public, CDN-cacheable bucket, because the company page is public and SEO-optimised (SRS 4.1). Documents go in a private, encrypted bucket.

### Interface layer

- REST controllers under `/api/v1/employers`, plus a public `/public/companies/{slug}` page API.
- Event consumers.

## 3. Domain model

**Aggregates and invariants.**

- **`Employer` (registration)**
  - Level 1 needs company name, email, mobile and company ID. The registration number is optional, "if registered" (FR-13).
  - Email and mobile are unique among employers.
  - An employer cannot be activated twice.
- **`Employer` (verification)**
  - The verification fields (`verificationStatus`, `verified`) change only in reaction to Employer Verification events. No API of this context sets them.
  - The Verified Employer badge appears only while `verified` is true (FR-17).
- **`Employer` (profile and dashboard)**
  - The public company page shows only active employers, and only their public, active postings.
  - The dashboard is visible only to the employer's own users and to administrators.
- **`CompanyDocument`**
  - Belongs to one employer.
  - PDF or image only, up to 10 MB (**Assumption**), and malware-free.
  - Documents in use as evidence by a pending verification cannot be deleted (**Assumption**, see Employer Verification).

```mermaid
classDiagram
  class Employer {
    <<AggregateRoot>>
    +EmployerId id
    +UserAccountId primaryUserAccountId
    +CompanyName companyName
    +CompanyIdentifier companyId
    +RegistrationNumber registrationNumber
    +EmailAddress email
    +MobileNumber mobile
    +OnboardingLevel onboardingLevel
    +AccountStatus status
    +VerificationStatus verificationStatus
    +bool verified
    +register()
    +activate()
    +completeProfile(CompanyProfile profile)
    +applyVerificationOutcome(VerificationStatus status)
  }
  class CompanyProfile {
    <<Entity>>
    +Url website
    +IndustryCode industry
    +CompanySize size
    +Address address
    +LocalizedText description
    +String logoObjectKey
    +List~String~ imageObjectKeys
  }
  class CompanyDocument {
    <<AggregateRoot>>
    +CompanyDocumentId id
    +EmployerId employerId
    +DocumentType type
    +String objectKey
    +Instant uploadedAt
  }
  class EmployerDashboard {
    <<ReadModel>>
    +EmployerId employerId
    +List~PostingSummary~ postings
  }
  class PostingSummary {
    <<ValueObject>>
    +JobPostingId jobPostingId
    +String status
    +int matchedCount
    +int shortlistSize
    +int newRecommendations
    +int talentPoolSaves
  }
  Employer *-- "1" CompanyProfile
  CompanyDocument --> Employer : employerId
  EmployerDashboard *-- "0..*" PostingSummary
  EmployerDashboard --> Employer : employerId
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-040 | Employer Registered | Register Employer (Level 1) | Employer | Employer (Company) | Y: Activity Tracking, Identity & Access | FR-13 | Y |
| EV-043 | Company Profile Completed | Submit Level 2 Company Details | Employer | CompanyProfile | N | FR-13, FR-18 | N |
| EV-044 | Company Logo and Images Uploaded | Upload Logo and Images | Employer | CompanyProfile | N | FR-19 | N |
| EV-045 | Company Document Uploaded | Upload Company Document | Employer | CompanyDocument | Y: Employer Verification | FR-19, FR-21 | N |

Basis noted in the Event Storming for these events:

- EV-045 Company Document Uploaded: SRS + assumption: MoL uses uploaded registration documents as evidence for manual verification (FR-16).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-042 | Employer Account Activated | Identity & Access | `ActivateEmployerHandler` sets the employer to Active, which shows the company page and enables the dashboard. |
| EV-052 | Employer Verification Rejected | Employer Verification | `ApplyVerificationOutcomeHandler` sets the verification status to Rejected and shows the reason on the dashboard. The employer may upload new documents (HS-04). |
| EV-053 | Verified Employer Badge Granted | Employer Verification | `ApplyVerificationOutcomeHandler` sets `verified` = true. The Verified Employer badge appears on the company page and the dashboard (FR-17). |
| EV-089 | Candidates Ranked for Job Posting | Matching | Dashboard projection: matched job seeker count per posting (FR-20). |
| EV-090 | Candidate Shortlist Generated | Matching | Dashboard projection: shortlist ready, with its size. |
| EV-093 | Candidate Recommendations Generated | Recommendation | Dashboard projection: new candidate recommendations count. |
| EV-096 | Candidate Saved to Talent Pool | Recommendation | Dashboard projection: talent-pool and shortlist saves. |
| EV-114 | Core Entity Added by Administrator | Administration & Moderation | When an administrator adds an employer (FR-38), run `CreateEmployerByAdministratorHandler`. Activation follows HS-27. |

**Policies owned by this context.**

The Event Storming assigns no policy to this context.

**End-to-end flows this context takes part in.**

- **FL-02 Employer registration and verification**: steps 1 (Employer Registered), 5 (Company Profile Completed), 6 (Company Document Uploaded).

## 5. API design

**REST endpoints.** Base path `/api/v1/employers`, unless shown otherwise. Each endpoint below is a separate list item.

- **`POST /registrations`**
  - Request: `{ companyName{ar,en}, email, mobile, companyId, registrationNumber?, password, preferredLanguage, consents{} }`.
  - Response: `201 { employerId, activationRequired: true }`, or `409` for a duplicate.
  - Role: `Guest`.
  - Story: US-015.
- **`PUT /{employerId}/company-profile`**
  - Request: `{ website, industryCode, companySize, address, description{ar,en} }`.
  - Response: `200`.
  - Role: `Employer` (own).
  - Story: US-017.
- **`POST /{employerId}/logo`** and **`POST /{employerId}/images`**
  - Request: multipart image.
  - Response: `201 { url }`.
  - Role: `Employer` (own).
  - Story: US-022.
- **`GET /{employerId}/documents`**
  - Response: `[{ documentId, type, uploadedAt, inUseForVerification }]`.
  - Role: `Employer` (own); `Administrator`; `VerificationOfficer`.
  - Story: US-023.
- **`POST /{employerId}/documents`**
  - Request: multipart file plus `{ type }`.
  - Response: `201`.
  - Role: `Employer` (own).
  - Story: US-023.
- **`DELETE /{employerId}/documents/{documentId}`**
  - Response: `204`, or `409` if in use by a pending verification.
  - Role: `Employer` (own).
  - Story: US-023.
- **`GET /{employerId}/documents/{documentId}/content`**
  - Response: the file stream.
  - Role: `Employer` (own); `VerificationOfficer`.
  - Story: US-023.
- **`GET /public/companies/{employerSlug}`** (outside `/api/v1/employers`)
  - Response: `{ companyName, verified, logoUrl, images[], industry, size, description, openings[] }`.
  - Role: `Guest`, any role.
  - Story: US-021.
- **`GET /{employerId}/dashboard`**
  - Response: `{ postings: [{ jobPostingId, title, status, matchedCount, shortlistSize, newRecommendations, talentPoolSaves }], verification }`.
  - Role: `Employer` (own); `Administrator`.
  - Story: US-024.
- **`GET /{employerId}/dashboard/job-postings/{jobPostingId}/matched-job-seekers`**
  - Response: a privacy-filtered list from Recommendation, with shortlist membership.
  - Role: `Employer` (own).
  - Story: US-025.
- **`GET /{employerId}/verification-details`**
  - Response: `{ registrationNumber, companyId, mobile, documentIds[] }`.
  - Role: `System` (Employer Verification).
  - Story: US-015.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-040 Employer Registered | `employer-account.EmployerRegistered.v1` | Activity Tracking, Identity & Access | `employerId`, `userAccountId`, `hasRegistrationNumber`, `preferredLanguage`, `registrationChannel` (Self / Administrator), `registeredAt` |
| EV-045 Company Document Uploaded | `employer-account.CompanyDocumentUploaded.v1` | Employer Verification | `documentId`, `employerId`, `documentType` (RegistrationCertificate / Other), `uploadedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-042 Employer Account Activated | `identity-access.EmployerAccountActivated.v1` | Identity & Access | `userAccountId`, `employerId`, `activatedAt` |
| EV-052 Employer Verification Rejected | `employer-verification.EmployerVerificationRejected.v1` | Employer Verification | `verificationRequestId`, `employerId`, `reasonCode`, `decidedBy`, `decidedAt` |
| EV-053 Verified Employer Badge Granted | `employer-verification.VerifiedEmployerBadgeGranted.v1` | Employer Verification | `employerId`, `verificationRequestId`, `method` (Automatic / Manual), `grantedAt` |
| EV-089 Candidates Ranked for Job Posting | `matching.CandidatesRankedForJobPosting.v1` | Matching | `jobPostingId`, `employerId?` (absent for partner jobs without a platform employer), `rankingVersion`, `entries[]` (`jobSeekerId`, `matchPercentage`, `rank`, `factorScores{}`, `missingSkillCodes[]`; top 500) |
| EV-090 Candidate Shortlist Generated | `matching.CandidateShortlistGenerated.v1` | Matching | `jobPostingId`, `employerId?`, `shortlistSize`, `entries[]` (`jobSeekerId`, `matchPercentage`, `rank`), `generatedAt` |
| EV-093 Candidate Recommendations Generated | `recommendation.CandidateRecommendationsGenerated.v1` | Recommendation | `jobPostingId`, `employerId`, `recommendationVersion`, `candidateCount`, `newCandidateCount`, `jobTitle{ar, en}` |
| EV-096 Candidate Saved to Talent Pool | `recommendation.CandidateSavedToTalentPool.v1` | Recommendation | `talentPoolId`, `poolKind`, `employerId`, `jobPostingId?`, `jobSeekerId`, `savedAt` |
| EV-114 Core Entity Added by Administrator | `administration.CoreEntityAddedByAdministrator.v1` | Administration & Moderation | `adminActionId`, `entityType` (JobSeeker / Employer / JobOffering), `employerId?` (for a job offering), `requestedBy`, `requestedAt` (the entity data is read through `GET /admin-actions/{id}/submitted-data`) |

## 6. Data model

Schema `employer_account`.

| Table | Key fields | Notes |
|---|---|---|
| `employer` | `id`, `primary_user_account_id`, `company_name` (json ar/en), `slug`, `email`*, `mobile`*, `company_id`, `registration_number`, `onboarding_level`, `status`, `verification_status`, `verified`, `version` | `*` = encrypted. |
| `company_profile` | `employer_id` (PK), `website`, `industry_code`, `company_size`, `address`, `description` (json ar/en), `logo_object_key` | |
| `company_image` | `id`, `employer_id`, `object_key`, `position` | |
| `company_document` | `id`, `employer_id`, `type`, `object_key`, `uploaded_at`, `in_use_for_verification` | |
| `dashboard_posting_summary` | `employer_id`, `job_posting_id`, `matched_count`, `shortlist_size`, `new_recommendations`, `talent_pool_saves`, `updated_at` | Read model, rebuildable from events. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Recommendation | Customer / Supplier | Context Map #11 | Matched job seekers and shortlists on the employer dashboard (FR-20). Events: EV-093 Candidate Recommendations Generated, EV-096 Candidate Saved to Talent Pool | Customer / Supplier, with this context as the customer. The dashboard reads candidate recommendations, shortlists and talent pools through Recommendation's queries, and keeps only counters from EV-093 and EV-096. Shortlist edits made on the dashboard call Recommendation's `TalentPool` API. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions. Events: EV-042 Employer Account Activated | Registration calls `IdentityAccountPort` synchronously, then publishes EV-040. EV-042 Employer Account Activated activates the employer. Tokens carry the `Employer` role and the employer ID claim for ownership checks. |
| Downstream (consumer) | Administration & Moderation | Domain events | Proposed in Event Storming section 6 | Events: EV-114 Core Entity Added by Administrator | Proposed flow. EV-114 creates an employer on behalf of an administrator (FR-38). |
| Downstream (consumer) | Employer Verification | Domain events | Proposed in Event Storming section 6 | Events: EV-052 Employer Verification Rejected, EV-053 Verified Employer Badge Granted | Proposed flow. EV-052 and EV-053 set the verification status and the badge. This context is a pure conformist: it never decides verification. |
| Downstream (consumer) | Matching | Domain events | Proposed in Event Storming section 6 | Events: EV-089 Candidates Ranked for Job Posting, EV-090 Candidate Shortlist Generated | Proposed flow. EV-089 and EV-090 update the dashboard's matched count and shortlist size. The lists themselves are read on demand. |
| Upstream (supplier) | Employer Verification | Domain events | Proposed in Event Storming section 6 | Events: EV-045 Company Document Uploaded | Proposed flow. EV-045 Company Document Uploaded tells Employer Verification that new evidence exists (FR-16). It reads the registration details through `GET /{employerId}/verification-details`. |
| Upstream (supplier) | Identity & Access | Domain events | Proposed in Event Storming section 6 | Events: EV-040 Employer Registered | Proposed flow. EV-040 makes Identity issue the employer activation OTP (PO-17). |
| Upstream (supplier) | Activity Tracking | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-040 Employer Registered | EV-040 Employer Registered is recorded as employer activity and feeds registration statistics (FR-46, FR-117). |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Public page performance and SEO | NFR-01, SRS 4.1 | The company page is server-rendered with structured data (Schema.org Organization). Logos and images are served from a CDN-cacheable bucket. |
| Trust | FR-17, NFR-161 | The badge comes only from Employer Verification events. Uploaded images can be moderated by administrators (NFR-147). |
| Data protection | NFR-29, NFR-31 | Contact details are encrypted and masked. Documents are private and visible only to the owner and verification officers. |
| Arabic and English | NFR-85, NFR-90 | Company name and description are stored in both languages. Industry labels come from the taxonomy. |
| Scale | NFR-19 (10,000 employers) | A small relational model. Dashboard counters are precomputed. |
| Accessibility | NFR-82 | Logos and images need alternative text, entered by the employer and required on upload. |
| Audit | NFR-38 | Document access by verification officers is logged. |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The model is small and specific.

**Adopted:** object storage, CDN caching for public media, antivirus scanning, and the identity provider through Identity & Access.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-09 | 'Shortlist' means three things: the system top-100 (FR-72), the employer's own shortlist (FR-20) and the talent pool 'add to shortlist' (FR-96). | FR-20, FR-72, FR-96 | A ubiquitous-language conflict across Matching, Employer Account and Recommendation. Each needs its own name or one owner. |

**New questions from this design.**

1. **VAT number.** FR-15 verifies the VAT number, but FR-13 does not collect it. Should it be a Level 1 or Level 2 field?
2. **Several users per employer.** Can one employer have several user accounts (for example recruiters), with roles of their own? The SRS assumes a single account.
3. **Dashboard metrics.** Which "key metrics" belong on the dashboard (FR-20): views per posting, matches, shortlists? Views need a query from Activity Tracking, which is not in the Context Map.
4. **Unregistered employers.** May an employer without a registration number ("if registered", FR-13) publish jobs before manual verification (HS-03)?
