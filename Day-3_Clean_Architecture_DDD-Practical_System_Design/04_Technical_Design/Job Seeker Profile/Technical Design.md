# Technical Design: Job Seeker Profile

| Field | Value |
|---|---|
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile (Supporting) |
| SRS | section 3.1.1; FR-01, FR-03, FR-04, FR-06 to FR-12 |
| Key aggregates / entities (Context Map) | JobSeeker (root), Education, WorkExperience, Skill, Training, Certificate, Resume, JobPreference, PrivacySetting, PublicProfile |
| User stories | 12 (12 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 14 (12 integration events) |
| Events consumed from other contexts | 10 |
| Module / message prefix | `job-seeker-profile` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Job Seeker Profile/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Job Seeker Profile owns the job seeker as a person the platform can help:

- self-registration (FR-01) and the three-level onboarding (FR-03);
- CV upload (FR-04) and the stepwise profile form (FR-06);
- editing at any time (FR-07) and completion prompts (FR-08);
- job preferences (FR-09);
- privacy and visibility, and deactivation or deletion requests (FR-10);
- the public profile URL and QR code (FR-11);
- supplementary documents (FR-12).

It is the job seeker side of the matching supply chain.

**Domain and type.** Job Seeker Profile is a **Supporting** domain, built in-house with a straightforward model.

- The platform's target users are youth aged 15 to 29, including people with disabilities and young women, often on poor connections (SRS 2.3).
- That makes onboarding usability and privacy the hard parts, not the domain logic.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-001](../../02_User_Stories/Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md) | Job Seeker Self-Registration | Job Seeker | Must | FR-01, FR-03 |
| [US-003](../../02_User_Stories/Job%20Seeker%20Profile/US-003%20Job%20Seeker%20Onboarding%20Level%202%20Professional%20Details.md) | Job Seeker Onboarding Level 2 Professional Details | Job Seeker | Must | FR-03 |
| [US-004](../../02_User_Stories/Job%20Seeker%20Profile/US-004%20Job%20Seeker%20Onboarding%20Level%203%20Social%20Links%20and%20Bio.md) | Job Seeker Onboarding Level 3 Social Links and Bio | Job Seeker | Must | FR-03 |
| [US-005](../../02_User_Stories/Job%20Seeker%20Profile/US-005%20Upload%20CV.md) | Upload CV | Job Seeker | Must | FR-04 |
| [US-007](../../02_User_Stories/Job%20Seeker%20Profile/US-007%20Build%20Profile%20with%20Stepwise%20Form.md) | Build Profile with Stepwise Form | Job Seeker | Must | FR-06 |
| [US-008](../../02_User_Stories/Job%20Seeker%20Profile/US-008%20Edit%20Profile%20at%20Any%20Time.md) | Edit Profile at Any Time | Job Seeker | Must | FR-07 |
| [US-009](../../02_User_Stories/Job%20Seeker%20Profile/US-009%20Profile%20Completion%20Recommendation.md) | Profile Completion Recommendation | Job Seeker | Must | FR-08 |
| [US-010](../../02_User_Stories/Job%20Seeker%20Profile/US-010%20Set%20Job%20Preferences.md) | Set Job Preferences | Job Seeker | Must | FR-09 |
| [US-011](../../02_User_Stories/Job%20Seeker%20Profile/US-011%20Set%20Profile%20Visibility.md) | Set Profile Visibility | Job Seeker | Must | FR-10 |
| [US-012](../../02_User_Stories/Job%20Seeker%20Profile/US-012%20Request%20Account%20Deactivation%20or%20Deletion.md) | Request Account Deactivation or Deletion | Job Seeker | Must | FR-10 |
| [US-013](../../02_User_Stories/Job%20Seeker%20Profile/US-013%20Share%20Public%20Profile%20URL%20and%20QR%20Code.md) | Share Public Profile URL and QR Code | Job Seeker | Must | FR-11 |
| [US-014](../../02_User_Stories/Job%20Seeker%20Profile/US-014%20Upload%20Job%20Seeker%20Supplementary%20Documents.md) | Upload Job Seeker Supplementary Documents | Job Seeker | Must | FR-12 |

**Out of scope.**
- *Credentials, OTP activation, sign-in and MFA.* That is Identity & Access. This context only asks it to create a pending account at registration.
- *Parsing the CV.* That is Document Intelligence. This context stores the file and applies the parsed result.
- *Government identity and credential checks.* Government Data Gateway runs them; this context requests them and shows the result.
- *Who sees the profile in candidate search and recommendations.* Recommendation enforces it, using the visibility this context publishes.
- *Notification delivery.* That is Notification.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["JobSeekerRegistrationController (REST)<br/>JobSeekerProfileController (REST)<br/>ResumeController (REST, upload and download)<br/>PublicProfileController (REST, guest read)<br/>ProfileEventConsumer<br/>ProfileCompletionScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["RegisterAsJobSeekerHandler<br/>SubmitLevelTwoDetailsHandler<br/>SubmitLevelThreeDetailsHandler<br/>UploadCvHandler<br/>ApplyParsedCvToProfileHandler<br/>UpdateProfileSectionHandler<br/>SetJobPreferencesHandler<br/>PromptProfileCompletionHandler<br/>UploadSupplementaryDocumentHandler<br/>ActivatePublicProfileLinkHandler<br/>ChangeProfileVisibilityHandler<br/>ViewJobSeekerProfileHandler<br/>RequestAccountDeactivationHandler<br/>RequestAccountDeletionHandler<br/>Query handlers<br/>Ports: IdentityAccountPort, FileStoragePort, ParsedResumePort, TaxonomyLookupPort, MalwareScanPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["JobSeeker<br/>Education<br/>WorkExperience<br/>Skill<br/>Training<br/>Certificate<br/>JobPreference<br/>PrivacySetting<br/>Resume<br/>SupplementaryDocument<br/>PublicProfile<br/>ProfileCompletionPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Object storage adapter (encrypted buckets)<br/>Malware scanner adapter<br/>Identity provider admin client<br/>Document Intelligence client<br/>Taxonomy cache<br/>QR code generator<br/>Outbox and inbox"]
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
| Aggregate root | `JobSeeker` | Holds the personal details (Level 1), onboarding level, address, recent salary (optional), social links, statement and bio (Level 3), profile sections, `JobPreference`, `PrivacySetting`, verification statuses and account status (Active, Deactivated, DeletionPending). |
| Entities inside `JobSeeker` | `Education`, `WorkExperience`, `Skill`, `Training`, `Certificate` | FR-03 Level 2 and FR-06 sections. A `Skill` holds a taxonomy `SkillCode`, primary or secondary, soft or hard, and its source (CV or Manual). |
| Entity inside `JobSeeker` | `JobPreference` | Job type, industry, location, salary expectation, work arrangement (FR-06, FR-09). The Event Storming names it as the aggregate of EV-030; it is kept inside `JobSeeker` so that one profile version covers it. |
| Entity inside `JobSeeker` | `PrivacySetting` | Visibility (Public / Private), public link on or off, consent records. The Event Storming aggregate of EV-034, EV-143 and EV-144. |
| Aggregate | `Resume` | Each uploaded CV file: object key, media type (PDF, DOCX or TXT), size, upload time, current flag (FR-04). Kept separate because files have their own lifecycle and are large. |
| Aggregate | `SupplementaryDocument` | Certificates and other documents (FR-12), optionally linked to a `Certificate` entry. |
| Aggregate | `PublicProfile` | Shareable token or URL and QR code, active only when the job seeker turns it on (FR-11). |
| Value objects | `PersonName`, `EmailAddress`, `MobileNumber`, `Gender`, `Address`, `OnboardingLevel`, `ProfileCompletion`, `SkillCode`, `EducationLevelCode`, `SalaryRange`, `Visibility`, `VerificationStatus`, `LocalizedText` | |
| Domain service | `ProfileCompletionPolicy` | Computes the completion percentage and the missing sections (FR-08). |
| Domain events | EV-013, EV-021, EV-022, EV-023, EV-027, EV-029, EV-030, EV-031, EV-032, EV-033, EV-034, EV-107, EV-143, EV-144 | |
| Repository interfaces | `JobSeekerRepository`, `ResumeRepository`, `SupplementaryDocumentRepository`, `PublicProfileRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `RegisterAsJobSeekerHandler` | Command | Register as Job Seeker (Level 1) | US-001 | EV-013 Job Seeker Registered |
| `SubmitLevelTwoDetailsHandler` | Command | Submit Level 2 Details | US-003, US-007 | EV-021 Onboarding Level 2 Completed |
| `SubmitLevelThreeDetailsHandler` | Command | Submit Level 3 Details | US-004 | EV-022 Onboarding Level 3 Completed |
| `UploadCvHandler` | Command | Upload CV | US-005 | EV-023 CV Uploaded |
| `ApplyParsedCvToProfileHandler` | Command (from PO-07) | Apply Parsed CV to Profile | US-005, US-007 | EV-027 Profile Prefilled From CV |
| `UpdateProfileSectionHandler` | Command (also from PO-08 and PO-54) | Update Profile Section | US-007, US-008 | EV-029 Job Seeker Profile Updated |
| `SetJobPreferencesHandler` | Command | Set Job Preferences | US-010 | EV-030 Job Preferences Set |
| `PromptProfileCompletionHandler` | Command (from PO-52) | Prompt Profile Completion | US-009 | EV-031 Profile Completion Prompted |
| `UploadSupplementaryDocumentHandler` | Command | Upload Supplementary Document | US-014 | EV-032 Supplementary Document Uploaded |
| `ActivatePublicProfileLinkHandler` | Command | Activate Public Profile Link | US-013 | EV-033 Public Profile Link Generated |
| `ChangeProfileVisibilityHandler` | Command | Change Profile Visibility | US-011 | EV-034 Profile Visibility Changed |
| `ViewJobSeekerProfileHandler` | Query that records an event (FR-116) | View Job Seeker Profile | US-011 (visibility enforced on view) | EV-107 Job Seeker Profile Viewed |
| `RequestAccountDeactivationHandler` | Command | Request Account Deactivation | US-012 | EV-143 Account Deactivation Requested |
| `RequestAccountDeletionHandler` | Command | Request Account Deletion | US-012 | EV-144 Account Deletion Requested |
| `CreateJobSeekerByAdministratorHandler` | Command (on EV-114) | - | US-001 (administrator path, HS-27) | EV-013 (with channel `Administrator`) |
| `GetMyProfileQueryHandler`, `GetMatchingProfileQueryHandler`, `GetCandidateCardQueryHandler`, `GetPublicProfileQueryHandler`, `ExportMyDataQueryHandler` | Queries | - | US-008, US-013 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `IdentityAccountPort` | Creates the pending user account with the credentials at registration (README 2.3) | Identity provider admin API (Identity & Access) |
| `FileStoragePort` | Stores CVs and documents encrypted | Object storage |
| `MalwareScanPort` | Scans every upload before acceptance | Open-source antivirus daemon |
| `ParsedResumePort` | Reads the parsed CV for prefill and corrections (PO-07, PO-08) | Document Intelligence query API |
| `TaxonomyLookupPort` | Validates skill, education and training codes and labels | Taxonomy cache |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `job_seeker_profile`. The personal columns are encrypted (NFR-29, NFR-34).
- **Files.** The object storage bucket `job-seeker-files` is private. Downloads go only through this context, which checks ownership and role.
- **QR codes** are generated server-side from the public URL.

### Interface layer

- REST controllers under `/api/v1/job-seekers`, plus a guest-readable `/public/profiles/{token}`.
- Event consumers.
- A daily `ProfileCompletionScheduler` for incomplete profiles (PO-52). **Assumption**: at most one prompt a week.

## 3. Domain model

**Aggregates and invariants.**

- **`JobSeeker` (onboarding)**
  - Level 1 needs first and last name, email, mobile, gender and a password. The password goes only to Identity & Access.
  - Level 2 needs education, work experience, skills, training, certificates and addresses; recent salary is optional (FR-03).
  - Level 3 is optional.
  - The onboarding level only moves forward. Editing a section later does not lower it (FR-07).
- **`JobSeeker` (codes and status)**
  - Skills, education levels and training programmes must be valid taxonomy codes. Free text is kept as `rawText` next to the code.
  - A deactivated or deletion-pending profile cannot be edited and is never visible.
  - Deletion pending is terminal: after the grace period the data is erased. **Assumption**: 30 days, HS-19 and HS-20.
- **`PrivacySetting`**
  - A private profile is never shown to employers (FR-10, FR-94).
  - The public profile link can be active only while visibility is Public. **Assumption**, HS-18.
- **`Resume`**
  - Only PDF, DOCX or TXT (FR-04), up to 10 MB (**Assumption**), and malware-free.
  - Exactly one resume is current per job seeker.
- **`PublicProfile`**
  - The token is random and unguessable.
  - Deactivating the link invalidates the token and its QR code immediately.

```mermaid
classDiagram
  class JobSeeker {
    <<AggregateRoot>>
    +JobSeekerId id
    +UserAccountId userAccountId
    +PersonName name
    +EmailAddress email
    +MobileNumber mobile
    +Gender gender
    +OnboardingLevel onboardingLevel
    +ProfileCompletion completion
    +AccountStatus status
    +register()
    +submitLevelTwo(LevelTwoDetails details)
    +submitLevelThree(LevelThreeDetails details)
    +updateSection(ProfileSection section)
    +applyParsedCv(ParsedCvSnapshot snapshot)
    +setJobPreferences(JobPreference preference)
    +changeVisibility(Visibility visibility)
    +requestDeactivation()
    +requestDeletion()
  }
  class Education {
    <<Entity>>
    +EducationLevelCode level
    +String degree
    +String institution
    +VerificationStatus verification
  }
  class WorkExperience {
    <<Entity>>
    +String company
    +String role
    +DateRange duration
  }
  class Skill {
    <<Entity>>
    +SkillCode code
    +String rawText
    +bool primary
    +SkillKind kind
    +SkillSource source
  }
  class Training {
    <<Entity>>
    +TrainingProgramCode programme
    +String provider
  }
  class Certificate {
    <<Entity>>
    +String title
    +SupplementaryDocumentId documentId
    +VerificationStatus verification
  }
  class JobPreference {
    <<Entity>>
    +List~String~ jobTypes
    +List~IndustryCode~ industries
    +List~LocationCode~ locations
    +SalaryRange salaryExpectation
    +List~WorkArrangement~ workArrangements
  }
  class PrivacySetting {
    <<Entity>>
    +Visibility visibility
    +bool publicLinkActive
    +List~ConsentRecord~ consents
  }
  class Resume {
    <<AggregateRoot>>
    +ResumeId id
    +JobSeekerId jobSeekerId
    +String objectKey
    +MediaType mediaType
    +bool current
  }
  class SupplementaryDocument {
    <<AggregateRoot>>
    +SupplementaryDocumentId id
    +JobSeekerId jobSeekerId
    +DocumentType type
    +String objectKey
  }
  class PublicProfile {
    <<AggregateRoot>>
    +JobSeekerId jobSeekerId
    +String token
    +bool active
    +activate()
    +deactivate()
  }
  JobSeeker *-- "0..*" Education
  JobSeeker *-- "0..*" WorkExperience
  JobSeeker *-- "0..*" Skill
  JobSeeker *-- "0..*" Training
  JobSeeker *-- "0..*" Certificate
  JobSeeker *-- "1" JobPreference
  JobSeeker *-- "1" PrivacySetting
  Resume --> JobSeeker : jobSeekerId
  SupplementaryDocument --> JobSeeker : jobSeekerId
  PublicProfile --> JobSeeker : jobSeekerId
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-013 | Job Seeker Registered | Register as Job Seeker (Level 1) | Job Seeker | JobSeeker | Y: Activity Tracking, Identity & Access | FR-01, FR-03 | Y |
| EV-021 | Onboarding Level 2 Completed | Submit Level 2 Details | Job Seeker | JobSeeker (Education, WorkExperience, Skill, Training, Certificate) | Y: Matching, Government Data Gateway | FR-03, FR-06 | N |
| EV-022 | Onboarding Level 3 Completed | Submit Level 3 Details | Job Seeker | JobSeeker | N | FR-03 | N |
| EV-023 | CV Uploaded | Upload CV | Job Seeker | Resume | Y: Document Intelligence (CV & Job Ad Analysis) | FR-04, FR-05 | Y |
| EV-027 | Profile Prefilled From CV | Apply Parsed CV to Profile | Policy PO-07 | JobSeeker | Y: Matching | FR-05 | N |
| EV-029 | Job Seeker Profile Updated | Update Profile Section | Job Seeker | JobSeeker | Y: Matching, Activity Tracking | FR-06, FR-07 | N |
| EV-030 | Job Preferences Set | Set Job Preferences | Job Seeker | JobPreference | Y: Matching, Recommendation | FR-06, FR-09, FR-89 | N |
| EV-031 | Profile Completion Prompted | Prompt Profile Completion | Policy PO-52 | JobSeeker | Y: Notification | FR-08 | N |
| EV-032 | Supplementary Document Uploaded | Upload Supplementary Document | Job Seeker | Certificate / supplementary document | Y: Government Data Gateway | FR-12 | N |
| EV-033 | Public Profile Link Generated | Activate Public Profile Link | Job Seeker | PublicProfile | N | FR-11 | N |
| EV-034 | Profile Visibility Changed | Change Profile Visibility | Job Seeker | PrivacySetting | Y: Matching, Recommendation | FR-10, FR-94 | N |
| EV-107 | Job Seeker Profile Viewed | View Job Seeker Profile | Employer | None (query, no state change) | Y: Activity Tracking | FR-116 | N |
| EV-143 | Account Deactivation Requested | Request Account Deactivation | Job Seeker | JobSeeker (PrivacySetting) | Y: Matching, Recommendation, Identity & Access | FR-10 | N |
| EV-144 | Account Deletion Requested | Request Account Deletion | Job Seeker | JobSeeker (PrivacySetting) | Y: Matching, Recommendation, Activity Tracking, Identity & Access | FR-10 | Y |

Basis noted in the Event Storming for these events:

- EV-031 Profile Completion Prompted: SRS + assumption: prompted when the profile is incomplete after activation or a level is saved.

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-001 | Taxonomy Entry Updated | Skills & Occupation Taxonomy | Refresh the taxonomy cache. A skill or training code that was retired or merged is re-mapped to its replacement on the next profile save, and the job seeker sees a hint. Bulk re-standardisation is owned by Document Intelligence (PO-49, HS-29). |
| EV-002 | Reference Dataset Updated | Skills & Occupation Taxonomy | As for EV-001, for reference datasets such as education levels and locations. |
| EV-017 | Job Seeker Account Activated | Identity & Access | PO-52: Whenever a job seeker's profile is still incomplete after activation or a saved level, then prompt completion and suggest broader opportunities. |
| EV-025 | CV Skills Standardised | Document Intelligence (CV & Job Ad Analysis) | PO-07: Whenever a CV's skills are standardised, then prefill the job seeker profile with the extracted information. |
| EV-026 | Low-Confidence Fields Flagged | Document Intelligence (CV & Job Ad Analysis) | Mark the corresponding prefilled fields as "please check" on the profile review screen (FR-83). |
| EV-028 | Parsed CV Corrected | Document Intelligence (CV & Job Ad Analysis) | PO-08: Whenever parsed CV information is corrected, then update the profile with the corrected values. |
| EV-035 | Educational Credential Verified | Government Data Gateway | PO-54: Whenever a government verification or enrichment result arrives, then update the job seeker's profile and its verification status. |
| EV-036 | Job Seeker Identity Verified | Government Data Gateway | PO-54: Whenever a government verification or enrichment result arrives, then update the job seeker's profile and its verification status. |
| EV-037 | Profile Enriched From Government Data | Government Data Gateway | PO-54: Whenever a government verification or enrichment result arrives, then update the job seeker's profile and its verification status. |
| EV-114 | Core Entity Added by Administrator | Administration & Moderation | When an administrator adds a job seeker (FR-38), run `CreateJobSeekerByAdministratorHandler`. Activation and consent follow HS-27. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-07 | Whenever a CV's skills are standardised, then prefill the job seeker profile with the extracted information. | EV-025 CV Skills Standardised | Apply Parsed CV to Profile | EV-027 Profile Prefilled From CV | SRS |
| PO-08 | Whenever parsed CV information is corrected, then update the profile with the corrected values. | EV-028 Parsed CV Corrected | Update Profile Section | EV-029 Job Seeker Profile Updated | Assumption: corrections flow back into the profile. |
| PO-52 | Whenever a job seeker's profile is still incomplete after activation or a saved level, then prompt completion and suggest broader opportunities. | EV-017 Job Seeker Account Activated; EV-021 Onboarding Level 2 Completed | Prompt Profile Completion | EV-031 Profile Completion Prompted | Assumption: trigger inferred. |
| PO-54 | Whenever a government verification or enrichment result arrives, then update the job seeker's profile and its verification status. | EV-035 Educational Credential Verified; EV-036 Job Seeker Identity Verified; EV-037 Profile Enriched From Government Data | Update Profile Section | (no new event; updates a read model or state) | Assumption: the SRS does not say how results show on the profile. |

**End-to-end flows this context takes part in.**

- **FL-01 Job seeker onboarding to first match**: steps 1 (Job Seeker Registered), 5 (Onboarding Level 2 Completed), 6 (CV Uploaded), 10 (Profile Prefilled From CV), 12 (Job Seeker Profile Updated), 13 (Job Preferences Set).
- **FL-03 Employer job posting to shortlist**: steps 11 (Job Seeker Profile Viewed).
- **FL-11 Job seeker leaves the platform**: steps 1 (Profile Visibility Changed), 2 (Account Deletion Requested).

## 5. API design

**REST endpoints.** Base path `/api/v1/job-seekers`, unless shown otherwise. Each endpoint below is a separate list item.

- **`POST /registrations`**
  - Request: `{ firstName, lastName, email, mobile, password, gender, preferredLanguage, consents{ privacyNotice, terms } }`.
  - Response: `201 { jobSeekerId, activationRequired: true }`, or `409` for a duplicate email or mobile.
  - Role: `Guest`.
  - Story: US-001.
- **`PUT /{jobSeekerId}/onboarding/level-2`**
  - Request: `{ education[], workExperience[], skills[], training[], certificates[], recentSalary?, currentAddress, permanentAddress }`.
  - Response: `200` with the profile and completion.
  - Role: `JobSeeker` (self).
  - Stories: US-003, US-007.
- **`PUT /{jobSeekerId}/onboarding/level-3`**
  - Request: `{ socialLinks[], personalStatement, bio }`.
  - Response: `200`.
  - Role: `JobSeeker` (self).
  - Story: US-004.
- **`GET /{jobSeekerId}`**
  - Response: the full own profile, with completion and missing sections.
  - Role: `JobSeeker` (self); `Administrator`.
  - Stories: US-008, US-009.
- **`PATCH /{jobSeekerId}/sections/{section}`**
  - The section is one of: education, experience, skills, training, certificates, personal, addresses, links.
  - Request: the section content, with `If-Match`.
  - Response: `200`.
  - Role: `JobSeeker` (self).
  - Stories: US-007, US-008.
- **`PUT /{jobSeekerId}/preferences`**
  - Request: `{ jobTypes[], industryCodes[], locationCodes[], salaryExpectation{min,max,currency}, workArrangements[] }`.
  - Response: `200`.
  - Role: `JobSeeker` (self).
  - Story: US-010.
- **`POST /{jobSeekerId}/resumes`**
  - Request: multipart file (PDF, DOCX or TXT).
  - Response: `201 { resumeId, parsing: "pending" }`, or `415` or `413`.
  - Role: `JobSeeker` (self).
  - Story: US-005.
- **`GET /{jobSeekerId}/resumes/{resumeId}/content`**
  - Response: the file stream.
  - Role: `JobSeeker` (self); `System` (Document Intelligence); `Employer` only when the profile is visible and shared through a recommendation (**Assumption**).
  - Story: US-005.
- **`POST /{jobSeekerId}/documents`**
  - Request: multipart file plus `{ type, certificateId? }`.
  - Response: `201`.
  - Role: `JobSeeker` (self).
  - Story: US-014.
- **`PUT /{jobSeekerId}/privacy/visibility`**
  - Request: `{ visibility: Public / Private }`.
  - Response: `200`.
  - Role: `JobSeeker` (self).
  - Story: US-011.
- **`POST /{jobSeekerId}/public-profile/activate`** and **`POST /{jobSeekerId}/public-profile/deactivate`**
  - Response: `200 { url, qrCodeImageUrl }`.
  - Role: `JobSeeker` (self).
  - Story: US-013.
- **`GET /public/profiles/{token}`** (outside `/api/v1/job-seekers`)
  - Response: the public subset of the profile, or `404` if inactive.
  - Role: `Guest`.
  - Story: US-013.
- **`GET /{jobSeekerId}/candidate-card`**
  - Response: a privacy-filtered summary.
  - Role: `Employer` (only if the profile is visible); `System` (Recommendation).
  - Story: US-011.
  - **Records EV-107** when the caller is an employer.
- **`GET /{jobSeekerId}/matching-profile`**
  - Response: codes and ranges for Matching (the contract in Matching section 7).
  - Role: `System`.
  - Story: US-008.
- **`POST /{jobSeekerId}/deactivate`**
  - Request: `{ reason? }`.
  - Response: `202`.
  - Role: `JobSeeker` (self).
  - Story: US-012.
- **`POST /{jobSeekerId}/delete`**
  - Request: `{ confirmation }`.
  - Response: `202 { effectiveAt }`.
  - Role: `JobSeeker` (self).
  - Story: US-012.
- **`GET /{jobSeekerId}/data-export`**
  - Response: a JSON archive of the person's own data (NFR-37).
  - Role: `JobSeeker` (self).
  - Story: US-012.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-013 Job Seeker Registered | `job-seeker-profile.JobSeekerRegistered.v1` | Activity Tracking, Identity & Access | `jobSeekerId`, `userAccountId`, `preferredLanguage`, `registrationChannel` (Self / Administrator), `registeredAt` |
| EV-021 Onboarding Level 2 Completed | `job-seeker-profile.OnboardingLevel2Completed.v1` | Matching, Government Data Gateway | `jobSeekerId`, `profileVersion`, `educationEntryIds[]`, `certificateIds[]`, `completionPercentage` |
| EV-023 CV Uploaded | `job-seeker-profile.CVUploaded.v1` | Document Intelligence (CV & Job Ad Analysis) | `resumeId`, `jobSeekerId`, `mediaType`, `sizeBytes`, `uploadedAt` |
| EV-027 Profile Prefilled From CV | `job-seeker-profile.ProfilePrefilledFromCV.v1` | Matching | `jobSeekerId`, `profileVersion`, `resumeId`, `sectionsPrefilled[]` |
| EV-029 Job Seeker Profile Updated | `job-seeker-profile.JobSeekerProfileUpdated.v1` | Matching, Activity Tracking | `jobSeekerId`, `profileVersion`, `sectionsChanged[]`, `completionPercentage` |
| EV-030 Job Preferences Set | `job-seeker-profile.JobPreferencesSet.v1` | Matching, Recommendation | `jobSeekerId`, `profileVersion`, `changedFields[]` (values are read through the matching-profile query) |
| EV-031 Profile Completion Prompted | `job-seeker-profile.ProfileCompletionPrompted.v1` | Notification | `jobSeekerId`, `completionPercentage`, `missingSections[]`, `suggestedAreas[]` (FR-08 broader opportunities) |
| EV-032 Supplementary Document Uploaded | `job-seeker-profile.SupplementaryDocumentUploaded.v1` | Government Data Gateway | `documentId`, `jobSeekerId`, `documentType`, `certificateId?`, `uploadedAt` |
| EV-034 Profile Visibility Changed | `job-seeker-profile.ProfileVisibilityChanged.v1` | Matching, Recommendation | `jobSeekerId`, `visibility` (Public / Private), `publicLinkActive`, `changedAt` |
| EV-107 Job Seeker Profile Viewed | `job-seeker-profile.JobSeekerProfileViewed.v1` | Activity Tracking | `jobSeekerId`, `viewerEmployerId`, `viewSource` (Recommendation / CandidateSearch / Shortlist / PublicLink), `viewedAt` |
| EV-143 Account Deactivation Requested | `job-seeker-profile.AccountDeactivationRequested.v1` | Matching, Recommendation, Identity & Access | `jobSeekerId`, `userAccountId`, `requestedAt` |
| EV-144 Account Deletion Requested | `job-seeker-profile.AccountDeletionRequested.v1` | Matching, Recommendation, Activity Tracking, Identity & Access | `jobSeekerId`, `userAccountId`, `requestedAt`, `erasureDueAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-001 Taxonomy Entry Updated | `taxonomy.TaxonomyEntryUpdated.v1` | Skills & Occupation Taxonomy | `taxonomyVersion`, `kind`, `changes[]` (`code`, `changeType`: Added / Updated / Deprecated / Merged, `replacementCode?`), `changedAt` |
| EV-002 Reference Dataset Updated | `taxonomy.ReferenceDatasetUpdated.v1` | Skills & Occupation Taxonomy | `dataset`, `datasetVersion`, `taxonomyVersion`, `changes[]` (`code`, `changeType`, `replacementCode?`), `appliedAt` |
| EV-017 Job Seeker Account Activated | `identity-access.JobSeekerAccountActivated.v1` | Identity & Access | `userAccountId`, `jobSeekerId`, `activatedAt` |
| EV-025 CV Skills Standardised | `document-intelligence.CVSkillsStandardised.v1` | Document Intelligence (CV & Job Ad Analysis) | `resumeId`, `jobSeekerId`, `parsedResumeVersion`, `skills[]` (`skillCode`, `confidence`, `primary`), `unmappedCount`, `taxonomyVersion` |
| EV-026 Low-Confidence Fields Flagged | `document-intelligence.LowConfidenceFieldsFlagged.v1` | Document Intelligence (CV & Job Ad Analysis) | `resumeId`, `jobSeekerId`, `flaggedFields[]` (`path`, `confidence`), `reviewThreshold` |
| EV-028 Parsed CV Corrected | `document-intelligence.ParsedCVCorrected.v1` | Document Intelligence (CV & Job Ad Analysis) | `resumeId`, `jobSeekerId`, `parsedResumeVersion`, `correctedPaths[]` (values are read through `GET /parsed-resumes/{resumeId}`, so personal data stays out of the event) |
| EV-035 Educational Credential Verified | `government-data-gateway.EducationalCredentialVerified.v1` | Government Data Gateway | `verificationQueryId`, `jobSeekerId`, `educationEntryId?`, `certificateId?`, `outcome` (Verified / NotVerified / Unavailable), `completedAt` |
| EV-036 Job Seeker Identity Verified | `government-data-gateway.JobSeekerIdentityVerified.v1` | Government Data Gateway | `verificationQueryId`, `jobSeekerId`, `outcome` (Verified / NotVerified / Unavailable), `completedAt` (no national ID number in the event) |
| EV-037 Profile Enriched From Government Data | `government-data-gateway.ProfileEnrichedFromGovernmentData.v1` | Government Data Gateway | `verificationQueryId`, `jobSeekerId`, `fieldsAvailable[]` (values are read through `GET /enrichments/{id}/suggestions`), `completedAt` |
| EV-114 Core Entity Added by Administrator | `administration.CoreEntityAddedByAdministrator.v1` | Administration & Moderation | `adminActionId`, `entityType` (JobSeeker / Employer / JobOffering), `employerId?` (for a job offering), `requestedBy`, `requestedAt` (the entity data is read through `GET /admin-actions/{id}/submitted-data`) |

## 6. Data model

Schema `job_seeker_profile`. This context is the single owner of job seeker personal data. Other contexts hold only the ID and derived codes.

| Table | Key fields | Notes |
|---|---|---|
| `job_seeker` | `id`, `user_account_id`, `first_name`, `last_name`, `email`*, `mobile`*, `gender`, `onboarding_level`, `completion_percentage`, `current_address`*, `permanent_address`*, `recent_salary`*, `personal_statement`, `bio`, `preferred_language`, `identity_verification_status`, `status`, `erasure_due_at?`, `version` | `*` = encrypted column. |
| `education` | `id`, `job_seeker_id`, `education_level_code`, `degree`, `institution`, `start_date`, `end_date`, `verification_status` | |
| `work_experience` | `id`, `job_seeker_id`, `company`, `role`, `start_date`, `end_date` | |
| `job_seeker_skill` | `job_seeker_id`, `skill_code`, `raw_text`, `primary`, `kind` (soft / hard), `source` (CV / Manual) | PK (`job_seeker_id`, `skill_code`). |
| `training`, `certificate` | `id`, `job_seeker_id`, `programme_code` or `title`, `provider`, `document_id?`, `verification_status` | |
| `social_link` | `job_seeker_id`, `kind`, `url` | Level 3. |
| `job_preference` | `job_seeker_id` (PK), `job_types[]`, `industry_codes[]`, `location_codes[]`, `salary_min`, `salary_max`, `currency`, `work_arrangements[]` | |
| `privacy_setting` | `job_seeker_id` (PK), `visibility`, `public_link_active` | |
| `consent_record` | `job_seeker_id`, `purpose`, `granted`, `recorded_at`, `notice_version` | NFR-40. |
| `resume` | `id`, `job_seeker_id`, `object_key`, `media_type`, `size_bytes`, `current`, `uploaded_at` | |
| `supplementary_document` | `id`, `job_seeker_id`, `type`, `object_key`, `certificate_id?`, `uploaded_at` | |
| `public_profile` | `job_seeker_id` (PK), `token` (unique), `active`, `activated_at` | |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Skills & Occupation Taxonomy | Published Language | Context Map #3 | Skills, education levels and training programmes. Events: EV-001 Taxonomy Entry Updated, EV-002 Reference Dataset Updated | Conformist to the Published Language. Skill, education-level, training and location pickers use taxonomy codes with Arabic and English labels from a cached client. Free text is kept beside the code, never instead of it. |
| Downstream (consumer) | Document Intelligence (CV & Job Ad Analysis) | Customer / Supplier | Context Map #4 | Parsed CV fields with confidence scores for review and correction (FR-05, FR-84). Events: EV-025 CV Skills Standardised, EV-026 Low-Confidence Fields Flagged, EV-028 Parsed CV Corrected | Customer / Supplier, with Job Seeker Profile as the customer. On EV-025, PO-07 reads the parsed CV through `GET /parsed-resumes/{resumeId}` and prefills empty sections only; it never overwrites what the job seeker typed. On EV-028, PO-08 applies the corrected fields. EV-026 marks fields for review. |
| Downstream (consumer) | Government Data Gateway | Anti-Corruption Layer | Context Map #15 | Identity and educational credential verification (FR-106, FR-107). Events: EV-035 Educational Credential Verified, EV-036 Job Seeker Identity Verified, EV-037 Profile Enriched From Government Data | Anti-Corruption Layer on the gateway side. Job Seeker Profile receives only domain results (EV-035, EV-036, EV-037) as verification statuses and enrichment suggestions. PO-54 applies them, and an enrichment is shown to the job seeker to accept, never applied silently (**Assumption**, HS-21). |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions. Events: EV-017 Job Seeker Account Activated | Open Host Service. Registration calls `IdentityAccountPort` synchronously to create a pending account with the credentials, then publishes EV-013. EV-017 Job Seeker Account Activated (from Identity) turns the profile active and starts PO-52. |
| Downstream (consumer) | Administration & Moderation | Domain events | Proposed in Event Storming section 6 | Events: EV-114 Core Entity Added by Administrator | Proposed flow. EV-114 Core Entity Added by Administrator creates the job seeker with channel `Administrator` (HS-27). |
| Upstream (supplier) | Matching | Customer / Supplier | Context Map #5 | Job seeker profile and preferences (job seeker vector). Events: EV-021 Onboarding Level 2 Completed, EV-027 Profile Prefilled From CV, EV-029 Job Seeker Profile Updated, EV-030 Job Preferences Set, EV-034 Profile Visibility Changed, EV-143 Account Deactivation Requested, EV-144 Account Deletion Requested | Customer / Supplier, with Job Seeker Profile as the supplier. The profile events signal changes, and `GET /{jobSeekerId}/matching-profile` is the agreed contract: codes, ranges, preferences and `matchable`. Changing that contract needs Matching's agreement. |
| Upstream (supplier) | Activity Tracking | Domain events | Context Map #17 | Profile views and updates. Events: EV-013 Job Seeker Registered, EV-029 Job Seeker Profile Updated, EV-107 Job Seeker Profile Viewed, EV-144 Account Deletion Requested | Domain events. EV-013, EV-029, EV-107 and EV-144 are recorded as activity (FR-116). EV-144 also starts the purge of the person's activity. |
| Upstream (supplier) | Document Intelligence (CV & Job Ad Analysis) | Domain events | Proposed in Event Storming section 6 | Events: EV-023 CV Uploaded | Proposed flow. EV-023 CV Uploaded starts parsing (PO-05). Document Intelligence pulls the file through `GET /{jobSeekerId}/resumes/{resumeId}/content` with the `System` role. |
| Upstream (supplier) | Government Data Gateway | Domain events | Proposed in Event Storming section 6 | Events: EV-021 Onboarding Level 2 Completed, EV-032 Supplementary Document Uploaded | Proposed flow. EV-021 and EV-032 start credential verification (PO-55). The gateway reads the education entry through the profile's query API. Identity verification is started only with the job seeker's consent (FR-107 says "options"). |
| Upstream (supplier) | Identity & Access | Domain events | Proposed in Event Storming section 6 | Events: EV-013 Job Seeker Registered, EV-143 Account Deactivation Requested, EV-144 Account Deletion Requested | Proposed flow. EV-013 makes Identity issue the activation OTP (PO-01). EV-143 and EV-144 disable sign-in (PO-45). |
| Upstream (supplier) | Recommendation | Domain events | Proposed in Event Storming section 6 | Events: EV-030 Job Preferences Set, EV-034 Profile Visibility Changed, EV-143 Account Deactivation Requested, EV-144 Account Deletion Requested | Proposed flow. EV-030, EV-034, EV-143 and EV-144 keep recommendations and candidate search in line with preferences and privacy. `GET /{jobSeekerId}/candidate-card` is the privacy-filtered read Recommendation uses. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-031 Profile Completion Prompted | EV-031 Profile Completion Prompted is turned into a reminder (PO-16) on the job seeker's preferred channels. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Privacy and consent | NFR-36, NFR-37, NFR-39, NFR-40, FR-10 | <ul><li>Consent is recorded per purpose.</li><li>Visibility defaults to Public only after explicit consent. **Assumption**: the default is Private until the job seeker confirms.</li><li>Data export endpoint.</li><li>Deletion with a grace period, then erasure in every context through EV-144.</li></ul> |
| Data protection | NFR-29, NFR-31, NFR-33, NFR-34 | Personal columns and files encrypted. Mobile and email masked in admin screens. Erasure removes the stored files. |
| Usability and poor connectivity | SRS 2.3, 2.5, NFR-76, NFR-93, NFR-94 | <ul><li>Each onboarding step saves on its own, so a dropped connection loses at most one step.</li><li>Progressive disclosure: Level 3 is optional.</li><li>CV prefill saves typing.</li><li>Uploads can be resumed.</li></ul> |
| Accessibility | NFR-78 to NFR-83 | Every form field labelled, errors announced to screen readers, no time limits on onboarding forms. |
| Arabic and English | NFR-85, NFR-90 | Profile text in either language. Labels come from the taxonomy in both. Names stored as entered, with Arabic script supported. |
| Gender sensitivity | NFR-158 | The gender field (FR-03) uses respectful wording. It is never used for ranking (see Matching). |
| Throughput | NFR-10 (1,000 registrations a day), NFR-18 (100,000 job seekers) | Simple, indexed relational model. Profile reads are cached for the public profile path. |
| Security | NFR-45, NFR-70 | Malware scan and media-type sniffing on every upload. Unguessable public tokens. Rate limits on registration (NFR-48). |
| Audit | NFR-38 | Every read of a profile by an employer is recorded (EV-107), and administrator access is logged. |

## 9. Build, buy or adopt

**Build in-house** (Supporting domain). The model is simple, but it is specific to the SRS onboarding levels and privacy rules.

**Adopted:**

- the object storage service;
- an open-source antivirus daemon for uploads;
- a QR code library;
- the identity provider, through Identity & Access.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-05 | Which channel activates a job seeker: mobile OTP (FR-02), email or mobile (FR-03), or email verification (FR-49)? Are both required? | FR-02, FR-03, FR-49 | Defines the pivotal 'Account Activated' event and when onboarding Level 2 unlocks. |
| HS-06 | Who owns corrected CV data: Document Intelligence (FR-84) or Job Seeker Profile (FR-07)? Do corrections feed back to improve parsing? | FR-05, FR-07, FR-84 | Two contexts editing the same facts risks conflicting truths. Ownership decides which context publishes the event Matching listens to. |
| HS-18 | Does a 'private' profile (FR-10) take the job seeker out of matching and candidate recommendations, or only out of public view? How does it combine with the public URL (FR-11)? | FR-10, FR-11, FR-94 | FR-94 requires recommendations to respect privacy but does not define what private means for employers. |
| HS-19 | What survives account deletion (FR-10) given activity retention (FR-118), the admin audit log (FR-41) and the government data-exchange audit (FR-108)? | FR-10, FR-41, FR-108, FR-118 | Deletion and retention pull in opposite directions; each context must know what to erase and what to anonymise. |
| HS-20 | Does a deactivation or deletion request take effect immediately, or does an administrator approve it? | FR-10, FR-39 | Decides whether 'Requested' is followed by a separate 'Deactivated' event and who issues it. |
| HS-21 | When are government identity and credential checks run (FR-104 to FR-107 are SHOULD), are they mandatory, and what happens when the government systems are unavailable? | FR-104, FR-105, FR-106, FR-107 | The SRS lists MoL/PEF data availability as a dependency. The verification flows need a fallback and a defined trigger. |

**New questions from this design.**

1. **Default visibility.** Is a new profile Public or Private by default? The design assumes Private until the job seeker consents.
2. **Age.** Date of birth is not in the FR-03 fields, yet the platform targets youth aged 15 to 29 (SRS 2.3). Is age needed for eligibility or for labour market statistics? Minors (15 to 17) may also need guardian consent.
3. **Employer access to CVs.** May an employer download a candidate's CV file, or only see the structured profile?
4. **Deletion grace period.** How long is the grace period before erasure (HS-20)? The design assumes 30 days.
