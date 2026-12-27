# Technical Design: Document Intelligence (CV & Job Ad Analysis)

| Field | Value |
|---|---|
| Bounded Context | Document Intelligence (CV & Job Ad Analysis) |
| Domain | AI Job Matching & Recommendation (Core) |
| SRS | section 3.3.1 (and 3.1.1 FR-05); FR-05, FR-73, FR-74, FR-79 to FR-84 |
| Key aggregates / entities (Context Map) | ParsedResume, ExtractedField (with confidence score), JobDescriptionAnalysis, StandardisedSkill |
| User stories | 6 (6 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 5 (4 integration events) |
| Events consumed from other contexts | 6 |
| Module / message prefix | `document-intelligence` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Document Intelligence (CV & Job Ad Analysis)/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Document Intelligence turns unstructured documents into structured, taxonomy-coded data.

- **CVs:** it parses Arabic and English CVs (FR-05, FR-79 to FR-81) and standardises their skills (FR-82). It gives each extracted field a confidence score and flags the ones that need manual verification (FR-83). It lets the job seeker review and correct the result (FR-84).
- **Job descriptions:** it analyses them for required skills, experience level and job category (FR-73, FR-74).

**Domain and type.** It belongs to AI Job Matching & Recommendation, a **Core** domain, and is built in-house.

- It is the AI front door of the matching pipeline.
- Without it, Matching has no comparable data.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-006](../../02_User_Stories/Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md) | Auto-Fill Profile from CV | Job Seeker | Must | FR-05, FR-79, FR-80 |
| [US-086](../../02_User_Stories/Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md) | Analyse Job Descriptions for Key Attributes | System | Must | FR-73, FR-74 |
| [US-091](../../02_User_Stories/Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-091%20Parse%20Arabic%20and%20English%20CVs.md) | Parse Arabic and English CVs | Job Seeker | Must | FR-81 |
| [US-092](../../02_User_Stories/Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md) | Standardise Skills from CVs | System | Must | FR-73, FR-82 |
| [US-093](../../02_User_Stories/Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-093%20Confidence%20Scores%20for%20Extracted%20CV%20Data.md) | Confidence Scores for Extracted CV Data | Job Seeker | Must | FR-83 |
| [US-094](../../02_User_Stories/Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-094%20Review%20and%20Correct%20Parsed%20CV%20Data.md) | Review and Correct Parsed CV Data | Job Seeker | Must | FR-84 |

**Out of scope.**
- *Storing the CV file and the profile.* Job Seeker Profile owns the `Resume` file (FR-04) and decides what goes on the profile (PO-07, PO-08).
- *Storing the job posting.* Job Posting owns it; this context only analyses its text.
- *Owning the vocabulary.* Skills & Occupation Taxonomy owns the skills, occupations and categories; this context codes against them.
- *Scoring matches.* That is Matching.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["ParsedResumeController (REST)<br/>JobDescriptionAnalysisController (REST)<br/>SkillStandardisationController (internal REST)<br/>DocumentEventConsumer (CV uploaded, job posting drafted, edited or imported, taxonomy changed)"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["ParseCvHandler<br/>StandardiseExtractedSkillsHandler<br/>ScoreExtractionConfidenceHandler<br/>CorrectParsedInformationHandler<br/>AnalyseJobDescriptionHandler<br/>RestandardiseAfterTaxonomyChangeHandler<br/>Query handlers<br/>Ports: ResumeContentPort, JobPostingTextPort, TextExtractionPort, InformationExtractionPort, TaxonomyLookupPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["ParsedResume<br/>ExtractedField<br/>ConfidenceScore<br/>StandardisedSkill<br/>JobDescriptionAnalysis<br/>SkillStandardisationService<br/>ConfidencePolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Text extraction sandbox (Apache Tika, OCR)<br/>Arabic and English NLP models (NER, language detection, embeddings)<br/>Taxonomy cache<br/>Job Seeker Profile and Job Posting clients<br/>Outbox and inbox"]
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
| Aggregate | `ParsedResume` | One per uploaded CV (`resumeId` from Job Seeker Profile). Status: Received, Parsed, Failed, Reviewed. Holds the extracted fields, the detected language(s), the model version and the corrections. |
| Entity | `ExtractedField` | A field path (for example `education[0].institution`), the extracted value, a `ConfidenceScore`, `needsReview`, and an optional corrected value with the time it was corrected. FR-80 categories: personal details, contact information, education history, work experience, skills, certifications, achievements. |
| Aggregate | `StandardisedSkill` | The mapping of one raw skill mention (from a CV or a job description) to a taxonomy `SkillCode`, with a match confidence and the taxonomy version used. Grouped by source document. |
| Aggregate | `JobDescriptionAnalysis` | One per job posting version: required skills, experience level and range, job category and occupation, education level, languages, and a confidence per attribute (FR-74). |
| Value objects | `ConfidenceScore` (0 to 1), `FieldPath`, `DocumentLanguage` (ar, en, mixed), `SkillCode`, `TaxonomyVersion`, `ModelVersion` | |
| Domain services | `SkillStandardisationService` (exact and alias match in both languages, then semantic nearest neighbour, with a minimum similarity), `ConfidencePolicy` (review threshold; **Assumption**: 0.70, configurable) | |
| Domain events | EV-024, EV-025, EV-026, EV-028, EV-063 | |
| Repository interfaces | `ParsedResumeRepository`, `StandardisedSkillRepository`, `JobDescriptionAnalysisRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `ParseCvHandler` | Command (from PO-05) | Parse CV | US-006, US-091 | EV-024 CV Parsed |
| `StandardiseExtractedSkillsHandler` | Command (from PO-06; from PO-49 on taxonomy change) | Standardise Extracted Skills | US-092 | EV-025 CV Skills Standardised |
| `ScoreExtractionConfidenceHandler` | Command (from PO-06) | Score Extraction Confidence | US-093 | EV-026 Low-Confidence Fields Flagged |
| `CorrectParsedInformationHandler` | Command | Correct Parsed Information | US-094 | EV-028 Parsed CV Corrected |
| `AnalyseJobDescriptionHandler` | Command (from PO-25) | Analyse Job Description | US-086 | EV-063 Job Description Analysed |
| `RestandardiseAfterTaxonomyChangeHandler` | Command (from PO-49) | Standardise Extracted Skills (re-run on affected documents) | US-092 | EV-025 and EV-063 for the affected documents |
| `GetParsedResumeQueryHandler` | Query (review screen; also read by Job Seeker Profile for PO-07 and PO-08) | - | US-006, US-093, US-094 | - |
| `GetJobDescriptionAnalysisQueryHandler` | Query | - | US-086 | - |
| `StandardiseSkillTextsQueryHandler` | Query (internal, for manual entry and partner mapping; **Assumption**) | - | US-092 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `ResumeContentPort` | Fetches the uploaded CV file by `resumeId` | Job Seeker Profile file endpoint (`System` role), streamed from object storage |
| `JobPostingTextPort` | Fetches a posting's title, summary, description and stated skills | Job Posting query API |
| `TextExtractionPort` | PDF, DOCX or TXT to text (FR-04), with OCR for scanned PDFs | Apache Tika plus Tesseract (Arabic and English) in a sandboxed container |
| `InformationExtractionPort` | Language detection, section segmentation, named-entity and field extraction with probabilities | Local multilingual NLP models (AI services) |
| `TaxonomyLookupPort` | Skill, occupation, category and education codes with Arabic and English labels and aliases | Cached client of Skills & Occupation Taxonomy, refreshed on EV-001 and EV-002 |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `document_intelligence`. Raw extracted text is kept only while parsing and review are in progress. **Assumption**: purged after 30 days. The structured fields remain.
- **Sandboxing.** File parsing is an attack surface. Extraction therefore runs in an isolated container with no network access, CPU and memory limits, and a timeout.
- **Model serving.** The NLP and embedding models run inside the AI services deployable. The model version is recorded on every result, for audit and re-processing.

### Interface layer

- REST controllers under `/api/v1/document-intelligence`.
- Event consumers for EV-023, EV-062, EV-065, EV-078, EV-001 and EV-002.

## 3. Domain model

**Aggregates and invariants.**

- **`ParsedResume`**
  - Belongs to exactly one job seeker and one uploaded CV. A new upload creates a new `ParsedResume`; it never overwrites one.
  - Only the owning job seeker may correct it.
  - A correction keeps the original extracted value and confidence: the correction log is never lost (HS-06).
  - A field is `needsReview` when its confidence is below the `ConfidencePolicy` threshold (FR-83).
  - Status moves Received → Parsed or Failed → Reviewed. A Failed resume may be re-parsed.
- **`StandardisedSkill`**
  - Each mapping references an existing taxonomy code and the taxonomy version.
  - A raw mention below the minimum similarity stays unmapped and is flagged for review. It is never forced onto a code.
- **`JobDescriptionAnalysis`**
  - Tied to a posting version. A newer version supersedes it, so analysing an older version is ignored (idempotency).
  - The job category and occupation must be taxonomy codes (FR-56).

```mermaid
classDiagram
  class ParsedResume {
    <<AggregateRoot>>
    +ResumeId resumeId
    +JobSeekerId jobSeekerId
    +ParseStatus status
    +DocumentLanguage language
    +ModelVersion modelVersion
    +List~ExtractedField~ fields
    +recordExtraction(List~ExtractedField~ fields)
    +flagLowConfidence(ConfidencePolicy policy)
    +correct(FieldPath path, String value, JobSeekerId by)
  }
  class ExtractedField {
    <<Entity>>
    +FieldPath path
    +String extractedValue
    +ConfidenceScore confidence
    +bool needsReview
    +String correctedValue
    +Instant correctedAt
  }
  class ConfidenceScore {
    <<ValueObject>>
    +decimal value
    +isBelow(decimal threshold) bool
  }
  class StandardisedSkill {
    <<AggregateRoot>>
    +SourceDocument source
    +String rawText
    +SkillCode skillCode
    +ConfidenceScore matchConfidence
    +TaxonomyVersion taxonomyVersion
  }
  class JobDescriptionAnalysis {
    <<AggregateRoot>>
    +JobPostingId jobPostingId
    +int postingVersion
    +List~StandardisedSkill~ requiredSkills
    +ExperienceRange experienceRange
    +JobCategoryCode jobCategory
    +OccupationCode occupation
    +EducationLevelCode educationLevel
    +supersedes(JobDescriptionAnalysis other) bool
  }
  class SkillStandardisationService {
    <<DomainService>>
    +standardise(String rawText, DocumentLanguage language) StandardisedSkill
  }
  class ConfidencePolicy {
    <<DomainService>>
    +decimal reviewThreshold
    +needsReview(ConfidenceScore score) bool
  }
  ParsedResume *-- "0..*" ExtractedField
  ExtractedField *-- ConfidenceScore
  ParsedResume ..> StandardisedSkill : skills mapped by
  JobDescriptionAnalysis *-- "0..*" StandardisedSkill
  SkillStandardisationService ..> StandardisedSkill : creates
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-024 | CV Parsed | Parse CV | Policy PO-05 | ParsedResume | N | FR-05, FR-73, FR-79, FR-80, FR-81 | Y |
| EV-025 | CV Skills Standardised | Standardise Extracted Skills | Policy PO-06 | StandardisedSkill | Y: Matching, Job Seeker Profile | FR-82 | N |
| EV-026 | Low-Confidence Fields Flagged | Score Extraction Confidence | Policy PO-06 | ExtractedField (confidence score) | Y: Job Seeker Profile | FR-83 | N |
| EV-028 | Parsed CV Corrected | Correct Parsed Information | Job Seeker | ParsedResume / ExtractedField | Y: Job Seeker Profile | FR-84 | N |
| EV-063 | Job Description Analysed | Analyse Job Description | Policy PO-25 | JobDescriptionAnalysis | Y: Matching, Job Posting | FR-73, FR-74 | N |

Basis noted in the Event Storming for these events:

- EV-024 CV Parsed: SRS. The AI engine does the extraction.
- EV-028 Parsed CV Corrected: SRS. Owner follows Bounded Contexts.xlsx (FR-84 is in Document Intelligence); see hotspot on ownership.

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-001 | Taxonomy Entry Updated | Skills & Occupation Taxonomy | PO-49: Whenever the taxonomy or reference data changes, then re-standardise affected skills and job categories in profiles and postings. |
| EV-002 | Reference Dataset Updated | Skills & Occupation Taxonomy | PO-49: Whenever the taxonomy or reference data changes, then re-standardise affected skills and job categories in profiles and postings. |
| EV-023 | CV Uploaded | Job Seeker Profile | PO-05: Whenever a CV is uploaded, then send it to the AI engine for parsing. |
| EV-062 | Job Posting Drafted | Job Posting | PO-25: Whenever a job posting is drafted or edited, then analyse its description for required skills, experience level and category. |
| EV-065 | Job Posting Edited | Job Posting | PO-25: Whenever a job posting is drafted or edited, then analyse its description for required skills, experience level and category. |
| EV-078 | Imported Job Posting Published | Job Posting | PO-25: Whenever a job posting is drafted or edited, then analyse its description for required skills, experience level and category. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-05 | Whenever a CV is uploaded, then send it to the AI engine for parsing. | EV-023 CV Uploaded | Parse CV | EV-024 CV Parsed | SRS |
| PO-06 | Whenever a CV is parsed, then standardise its skills against the taxonomy and score the confidence of each extracted field. | EV-024 CV Parsed | Standardise Extracted Skills; Score Extraction Confidence | EV-025 CV Skills Standardised; EV-026 Low-Confidence Fields Flagged | SRS |
| PO-25 | Whenever a job posting is drafted or edited, then analyse its description for required skills, experience level and category. | EV-062 Job Posting Drafted; EV-065 Job Posting Edited; EV-078 Imported Job Posting Published | Analyse Job Description | EV-063 Job Description Analysed | SRS |
| PO-49 | Whenever the taxonomy or reference data changes, then re-standardise affected skills and job categories in profiles and postings. | EV-001 Taxonomy Entry Updated; EV-002 Reference Dataset Updated | Standardise Extracted Skills | (no new event; updates a read model or state) | Assumption: the SRS does not say how taxonomy changes reach existing data (hotspot). |

**End-to-end flows this context takes part in.**

- **FL-01 Job seeker onboarding to first match**: steps 7 (CV Parsed), 8 (CV Skills Standardised), 9 (Low-Confidence Fields Flagged), 11 (Parsed CV Corrected).
- **FL-03 Employer job posting to shortlist**: steps 2 (Job Description Analysed).
- **FL-04 Partner onboarding and job push**: steps 12 (Job Description Analysed).

## 5. API design

**REST endpoints.** Base path `/api/v1/document-intelligence`. Each endpoint below is a separate list item.

- **`GET /parsed-resumes/{resumeId}`**
  - Response: `{ status, language, fields: [{ path, value, confidence, needsReview, correctedValue? }], skills: [{ rawText, skillCode, label{ar,en}, confidence }] }`.
  - Role: `JobSeeker` (owner); `System` (Job Seeker Profile, for PO-07 and PO-08).
  - Stories: US-006, US-093, US-094.
- **`POST /parsed-resumes/{resumeId}/corrections`**
  - Request: `{ corrections: [{ path, correctedValue }] }` with `If-Match`.
  - Response: `200` with the updated resume, or `422` if a path is unknown.
  - Role: `JobSeeker` (owner).
  - Story: US-094.
- **`POST /parsed-resumes/{resumeId}/reparse`**
  - Response: `202`.
  - Role: `JobSeeker` (owner); `Administrator`.
  - Stories: US-006, US-091. **Assumption**: retry after a failure or a model upgrade.
- **`GET /job-description-analyses/{jobPostingId}`**
  - Response: `{ postingVersion, requiredSkills[], experienceRange, jobCategory, occupation, educationLevel, confidences }`.
  - Role: `Employer` (owner of the posting); `System`.
  - Story: US-086.
- **`POST /skill-standardisations`**
  - Request: `{ language, texts[] }`.
  - Response: `[{ text, skillCode?, label{ar,en}, confidence }]`.
  - Role: `System`.
  - Story: US-092.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-025 CV Skills Standardised | `document-intelligence.CVSkillsStandardised.v1` | Matching, Job Seeker Profile | `resumeId`, `jobSeekerId`, `parsedResumeVersion`, `skills[]` (`skillCode`, `confidence`, `primary`), `unmappedCount`, `taxonomyVersion` |
| EV-026 Low-Confidence Fields Flagged | `document-intelligence.LowConfidenceFieldsFlagged.v1` | Job Seeker Profile | `resumeId`, `jobSeekerId`, `flaggedFields[]` (`path`, `confidence`), `reviewThreshold` |
| EV-028 Parsed CV Corrected | `document-intelligence.ParsedCVCorrected.v1` | Job Seeker Profile | `resumeId`, `jobSeekerId`, `parsedResumeVersion`, `correctedPaths[]` (values are read through `GET /parsed-resumes/{resumeId}`, so personal data stays out of the event) |
| EV-063 Job Description Analysed | `document-intelligence.JobDescriptionAnalysed.v1` | Matching, Job Posting | `jobPostingId`, `postingVersion`, `requiredSkills[]` (`skillCode`, `confidence`), `experienceRange` (`minMonths`, `maxMonths`), `experienceLevel`, `jobCategoryCode`, `occupationCode`, `educationLevelCode`, `languageCodes[]`, `taxonomyVersion`, `modelVersion` |

EV-024 CV Parsed is not an integration event: only this context's PO-06 reacts to it. It is still recorded in the outbox under `document-intelligence.CVParsed.v1`, so that monitoring can count parse outcomes.

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-001 Taxonomy Entry Updated | `taxonomy.TaxonomyEntryUpdated.v1` | Skills & Occupation Taxonomy | `taxonomyVersion`, `kind`, `changes[]` (`code`, `changeType`: Added / Updated / Deprecated / Merged, `replacementCode?`), `changedAt` |
| EV-002 Reference Dataset Updated | `taxonomy.ReferenceDatasetUpdated.v1` | Skills & Occupation Taxonomy | `dataset`, `datasetVersion`, `taxonomyVersion`, `changes[]` (`code`, `changeType`, `replacementCode?`), `appliedAt` |
| EV-023 CV Uploaded | `job-seeker-profile.CVUploaded.v1` | Job Seeker Profile | `resumeId`, `jobSeekerId`, `mediaType`, `sizeBytes`, `uploadedAt` |
| EV-062 Job Posting Drafted | `job-posting.JobPostingDrafted.v1` | Job Posting | `jobPostingId`, `employerId?`, `version`, `source` (Employer / Administrator), `createdAt` |
| EV-065 Job Posting Edited | `job-posting.JobPostingEdited.v1` | Job Posting | `jobPostingId`, `version`, `changedFields[]`, `editedBy` (Employer / Partner / Administrator) |
| EV-078 Imported Job Posting Published | `job-posting.ImportedJobPostingPublished.v1` | Job Posting | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `publishedAt` |

## 6. Data model

Schema `document_intelligence`. The CV file itself is not stored here: Job Seeker Profile owns it.

| Table | Key fields | Notes |
|---|---|---|
| `parsed_resume` | `resume_id` (PK), `job_seeker_id`, `status`, `language`, `model_version`, `version`, `parsed_at`, `failure_reason?` | |
| `extracted_field` | `resume_id`, `path`, `extracted_value` (encrypted), `confidence`, `needs_review`, `corrected_value` (encrypted), `corrected_at` | PK (`resume_id`, `path`). |
| `extraction_text` | `resume_id`, `text` (encrypted), `expires_at` | Short-lived; purged by a scheduled job. |
| `standardised_skill` | `id`, `source_type` (CV / JobPosting), `source_id`, `raw_text`, `skill_code?`, `match_confidence`, `primary`, `taxonomy_version` | Index on (`skill_code`, `taxonomy_version`), so PO-49 can find the affected documents. |
| `job_description_analysis` | `job_posting_id`, `posting_version`, `experience_min_months`, `experience_max_months`, `experience_level`, `job_category_code`, `occupation_code`, `education_level_code`, `language_codes[]`, `confidences` (json), `model_version`, `analysed_at` | PK (`job_posting_id`, `posting_version`). |
| `confidence_policy` | `review_threshold`, `minimum_skill_similarity`, `version` | Configuration. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Skills & Occupation Taxonomy | Published Language (shared kernel of terms) | Context Map #1 | Standard skills, occupations and education levels to code extracted data. Events: EV-001 Taxonomy Entry Updated, EV-002 Reference Dataset Updated | **Conformist to its Published Language.** Every code this context emits is a taxonomy code. A local cache of the taxonomy (labels and aliases in both languages) is refreshed on EV-001 and EV-002. PO-49 then re-standardises the affected documents and republishes EV-025 or EV-063. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. The REST API validates the tokens, and the job seeker may only see and correct their own parsed CV. |
| Downstream (consumer) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-062 Job Posting Drafted, EV-065 Job Posting Edited, EV-078 Imported Job Posting Published | Proposed flow. EV-062, EV-065 and EV-078 carry `jobPostingId` and the version. The text is pulled through `JobPostingTextPort`. Imported partner jobs are analysed the same way as employer jobs. |
| Downstream (consumer) | Job Seeker Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-023 CV Uploaded | Proposed flow. EV-023 CV Uploaded carries `resumeId`, `jobSeekerId`, the media type and the size. The file is pulled through `ResumeContentPort` (`System` role), never sent on the bus. |
| Upstream (supplier) | Job Seeker Profile | Customer / Supplier | Context Map #4 | Parsed CV fields with confidence scores for review and correction (FR-05, FR-84). Events: EV-025 CV Skills Standardised, EV-026 Low-Confidence Fields Flagged, EV-028 Parsed CV Corrected | Customer / Supplier. EV-025, EV-026 and EV-028 tell Job Seeker Profile what changed. It reads the full result through `GET /parsed-resumes/{resumeId}` and applies it to the profile (PO-07, PO-08). The parsed-resume response shape is the contract both teams agree on. |
| Upstream (supplier) | Matching | Customer / Supplier | Context Map #7 | Standardised skills and job description attributes. Events: EV-025 CV Skills Standardised, EV-063 Job Description Analysed | Customer / Supplier. EV-025 (standardised skill codes) and EV-063 (job attributes) go straight into Matching's vectors. Both use taxonomy codes, so Matching needs no translation. |
| Upstream (supplier) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-063 Job Description Analysed | Proposed flow. EV-063 lets the posting form suggest required skills and a category to the employer (FR-56). The employer confirms; Job Posting remains the owner of the posting's data. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Arabic and English | FR-81, NFR-85, SRS 4.1, SRS 6.2 (3) | <ul><li>Language detection per section, because mixed-language CVs are common.</li><li>Arabic normalisation and morphology.</li><li>Names, places and institutions recognised in both scripts.</li><li>Hijri and Gregorian dates parsed.</li><li>Dialect variants handled through taxonomy aliases.</li></ul> |
| Latency | NFR-04 | Parsing is asynchronous. **Assumption**: target under 30 s per CV, so the review screen is ready while the job seeker is still onboarding. Job description analysis runs within 10 s of a draft being saved. |
| Throughput | NFR-10 (1,000 registrations a day) | About 1,000 CVs a day is small. Two workers with a queue absorb peaks. |
| Privacy | NFR-29, NFR-36, NFR-39, NFR-42, FR-109 | <ul><li>Local models only: no CV leaves the hosting boundary.</li><li>Extracted personal fields encrypted at rest.</li><li>Raw text is short-lived.</li><li>Events carry IDs and codes, not values.</li><li>CV profiling is high-risk processing: it needs a DPIA (NFR-42).</li></ul> |
| Security | NFR-45, NFR-70 | Sandboxed parsing of untrusted files. Size and page limits. Malformed files fail gracefully with status Failed, never crash the worker. |
| Transparency | FR-83, NFR-75 | Every field shows its confidence. Low-confidence fields are highlighted for review. |
| Maintainability | NFR-103, NFR-104 | The confidence threshold and similarity floor are configuration. Model versions are recorded. A labelled Arabic and English test set gates every model upgrade. |

## 9. Build, buy or adopt

**Build in-house** (Core domain): the pipeline, the field model, confidence handling, the correction workflow and the skill standardisation.

**Adopt open-source components:**

- Apache Tika for text extraction.
- Tesseract with Arabic and English language data for scanned CVs.
- CAMeL Tools for Arabic morphology.
- Multilingual transformer models for entity extraction and embeddings.

A commercial CV-parsing API is **not** recommended. Most have weak Arabic support. They would send personal data to a third party (NFR-36, FR-109). And they hide the confidence model that FR-83 needs.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-06 | Who owns corrected CV data: Document Intelligence (FR-84) or Job Seeker Profile (FR-07)? Do corrections feed back to improve parsing? | FR-05, FR-07, FR-84 | Two contexts editing the same facts risks conflicting truths. Ownership decides which context publishes the event Matching listens to. |
| HS-29 | How do taxonomy changes (FR-43, FR-44) reach skills already standardised in profiles and postings? | FR-43, FR-44, FR-82 | Every context codes against the taxonomy; without versioning, old and new codes mix and matching quality drops. |

**New questions from this design.**

1. **Training data.** There is no labelled Arabic CV dataset. Who provides and annotates one (SRS Appendix B (4): "training data requirements and sources")?
2. **Corrections as training data.** May job seekers' corrections be used to retrain the models? That needs consent (NFR-40) and links to HS-06.
3. **Scanned and image CVs.** Is OCR of scanned and image-only CVs in scope for Phase 1? FR-04 names PDF, DOCX and TXT only.
4. **Review threshold.** What confidence threshold should flag a field for review (FR-83)? The design assumes 0.70.
5. **Extracted text retention.** How long may the raw text and the parsed personal fields be kept after the job seeker has reviewed them (NFR-41)?
