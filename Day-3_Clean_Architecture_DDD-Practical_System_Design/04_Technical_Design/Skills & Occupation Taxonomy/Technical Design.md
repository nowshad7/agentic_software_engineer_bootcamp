# Technical Design: Skills & Occupation Taxonomy

| Field | Value |
|---|---|
| Bounded Context | Skills & Occupation Taxonomy |
| Domain | Skills & Occupation Taxonomy (Supporting) |
| SRS | section 3.1.4 (and 3.2.1 FR-56); FR-43, FR-44, FR-56 |
| Key aggregates / entities (Context Map) | Skill, Occupation, TrainingProgram, JobCategory, EducationLevel, ReferenceValue |
| User stories | 3 (3 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 2 (2 integration events) |
| Events consumed from other contexts | 1 |
| Module / message prefix | `taxonomy` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Skills & Occupation Taxonomy/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** This context curates the shared vocabulary that every other context codes its data against: skills, occupations, training programmes, job categories, education levels and other reference values (locations, languages, industries, contract types, currencies), all in Arabic and English.

- **Taxonomies.** Administrators manage the taxonomies (FR-44) and the static reference files (FR-43).
- **Standard terms for employers.** Employers pick standard categories, skills and qualifications when they post jobs (FR-56).

**Domain and type.** It is a **Supporting** domain with a small model and a very large reach.

- It emits only 2 events, but it is upstream of nearly everything through its **Published Language** (Event Storming section 6).
- The design priority is stable codes, versioning and safe change propagation (HS-29).

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-049](../../02_User_Stories/Skills%20%26%20Occupation%20Taxonomy/US-049%20Manage%20Static%20Reference%20Files.md) | Manage Static Reference Files | MoL / PEF Administrator | Must | FR-43 |
| [US-050](../../02_User_Stories/Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md) | Manage Skills, Occupations and Training Taxonomies | MoL / PEF Administrator | Must | FR-44 |
| [US-067](../../02_User_Stories/Skills%20%26%20Occupation%20Taxonomy/US-067%20Use%20Standard%20Job%20Categories%2C%20Skills%20and%20Qualifications.md) | Use Standard Job Categories, Skills and Qualifications | Employer | Must | FR-56 |

**Out of scope.**
- *Mapping free text to codes.* Document Intelligence does it for CVs and job ads. Partner Job Integration does it for partner data, through Document Intelligence.
- *Deciding which skills are in demand.* Labour Market Analytics does that; this context only receives its suggestions (EV-127).
- *Platform settings such as thresholds and timeouts.* Those are system settings in Administration & Moderation and Identity & Access, not taxonomy values.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["TaxonomyController (REST, public read and admin write)<br/>ReferenceDataController (REST, file upload)<br/>TaxonomyChangeFeedController (REST, for consumers)<br/>SkillGapConsumer"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["UpdateTaxonomyEntryHandler<br/>DeprecateTaxonomyEntryHandler<br/>UploadReferenceFileHandler<br/>ApplyReferenceFileHandler<br/>PublishTaxonomyVersionHandler<br/>RecordSkillSuggestionHandler<br/>Query handlers (lookup, autocomplete, change feed)<br/>Ports: ReferenceFileParserPort, FileStoragePort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["Skill<br/>Occupation<br/>TrainingProgram<br/>JobCategory<br/>EducationLevel<br/>ReferenceValue<br/>ReferenceDataset<br/>TaxonomyVersion<br/>SkillSuggestion<br/>TaxonomyChangePolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>CSV and Excel parser<br/>Object storage for uploaded files<br/>HTTP caching (ETag) and CDN for public reads<br/>Outbox and inbox"]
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
| Aggregate | `Skill` | Code, labels `{ar, en}`, aliases in both languages, kind (hard / soft), group, related occupations, status (Active / Deprecated / Merged, with a replacement code). |
| Aggregate | `Occupation` | Code, labels, aliases, parent group, mapping to an international classification code (**Recommendation**: ISCO-08), essential skills. |
| Aggregate | `TrainingProgram` | Code, labels, provider (where known), related skills. |
| Aggregate | `JobCategory` | Code, labels, mapping to Schema.org `occupationalCategory` (FR-56). |
| Aggregate | `EducationLevel` | Code, labels, **ordinal rank**, which Matching needs to compare levels, and a mapping to an international level (**Recommendation**: ISCED 2011). |
| Aggregate | `ReferenceValue` (within a `ReferenceDataset`) | Values of a static dataset (FR-43): governorates and localities, languages, industries and sectors, contract types, work formats, currencies. Code, labels, sort order, status. |
| Aggregate | `TaxonomyVersion` | A monotonically increasing version, published with each change set. Consumers cache by version. |
| Entity | `SkillSuggestion` | An emerging skill term proposed by Labour Market Analytics (EV-127), waiting for curation. |
| Value objects | `TaxonomyCode` (stable, never reused), `LocalizedLabel`, `AliasSet`, `EntryStatus` | |
| Domain service | `TaxonomyChangePolicy` | Codes are never deleted, only deprecated or merged with a replacement. Labels in both languages are required. No cycles in hierarchies. |
| Domain events | EV-001, EV-002 | |
| Repository interfaces | `TaxonomyEntryRepository` (one per kind), `ReferenceDatasetRepository`, `TaxonomyVersionRepository`, `SkillSuggestionRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `UpdateTaxonomyEntryHandler` | Command (create or update one or more entries; one change set = one version) | Update Taxonomy Entry | US-050 | EV-001 Taxonomy Entry Updated |
| `DeprecateTaxonomyEntryHandler` | Command (a deprecation or merge is an update with a replacement) | Update Taxonomy Entry | US-050 | EV-001 Taxonomy Entry Updated |
| `UploadReferenceFileHandler` | Command (validate and preview) | Upload Reference File | US-049 | none until applied |
| `ApplyReferenceFileHandler` | Command (apply a validated file) | Upload Reference File (confirmation step) | US-049 | EV-002 Reference Dataset Updated |
| `RecordSkillSuggestionHandler` | Event reaction (EV-127) | - | US-050 | none |
| `LookupTaxonomyQueryHandler`, `AutocompleteQueryHandler` | Queries (public) | - | US-067 | - |
| `GetChangeFeedQueryHandler` | Query (for consumers that missed events) | - | US-050 | - |
| `ListReferenceDatasetsQueryHandler` | Query | - | US-049 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `ReferenceFileParserPort` | Reads CSV and Excel reference files (NFR-116) | CSV and spreadsheet parser library |
| `FileStoragePort` | Keeps uploaded files for audit | Object storage |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `taxonomy`.
- **Public reads.** Public read endpoints are cacheable (ETag = taxonomy version), so consumers and the CDN serve almost every lookup from cache (NFR-15).

### Interface layer

- REST under `/api/v1/taxonomy` and `/api/v1/reference-data`.
- A change feed endpoint.
- A consumer for EV-127.

## 3. Domain model

**Aggregates and invariants (all kinds).**

- A `TaxonomyCode` is unique within its kind, immutable, and never reused.
- An entry is never physically deleted. Deprecated and Merged entries keep resolving, so old data stays readable, and they point to a replacement where one exists.
- Every active entry has an Arabic and an English label. Labels use neutral, culturally appropriate wording (NFR-156, NFR-159).
- Each change set produces exactly one new `TaxonomyVersion` and one EV-001 or EV-002.

**Kind-specific invariants.**

- `EducationLevel` ranks are unique and totally ordered.
- A reference file is applied only if every row validates. A partial file is rejected with row-level errors.
- Location reference values follow NFR-160 and NFR-162. They cover Gaza and the West Bank, including East Jerusalem, with politically neutral names, approved by MoL. **Assumption.**

```mermaid
classDiagram
  class TaxonomyEntry {
    <<Abstract>>
    +TaxonomyCode code
    +LocalizedLabel label
    +AliasSet aliases
    +EntryStatus status
    +TaxonomyCode replacementCode
    +int introducedInVersion
    +deprecate(TaxonomyCode replacement)
  }
  class Skill {
    <<AggregateRoot>>
    +SkillKind kind
    +TaxonomyCode skillGroup
  }
  class Occupation {
    <<AggregateRoot>>
    +String iscoCode
    +List~TaxonomyCode~ essentialSkills
  }
  class TrainingProgram {
    <<AggregateRoot>>
    +String provider
    +List~TaxonomyCode~ relatedSkills
  }
  class JobCategory {
    <<AggregateRoot>>
    +String schemaOrgCategory
  }
  class EducationLevel {
    <<AggregateRoot>>
    +int rank
    +String iscedLevel
  }
  class ReferenceDataset {
    <<AggregateRoot>>
    +String datasetCode
    +int version
    +List~ReferenceValue~ values
    +applyFile(ValidatedReferenceFile file)
  }
  class ReferenceValue {
    <<Entity>>
    +TaxonomyCode code
    +LocalizedLabel label
    +int sortOrder
    +EntryStatus status
  }
  class TaxonomyVersion {
    <<AggregateRoot>>
    +int number
    +Instant publishedAt
    +UserAccountId publishedBy
  }
  class SkillSuggestion {
    <<Entity>>
    +String term
    +int demandCount
    +SuggestionStatus status
  }
  TaxonomyEntry <|-- Skill
  TaxonomyEntry <|-- Occupation
  TaxonomyEntry <|-- TrainingProgram
  TaxonomyEntry <|-- JobCategory
  TaxonomyEntry <|-- EducationLevel
  ReferenceDataset *-- "1..*" ReferenceValue
  Occupation ..> Skill : essential skills
  SkillSuggestion ..> Skill : may become
```

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-001 | Taxonomy Entry Updated | Update Taxonomy Entry | MoL/PEF Administrator | Taxonomy (Skill, Occupation, TrainingProgram, JobCategory) | Y: Document Intelligence (CV & Job Ad Analysis), Job Seeker Profile, Job Posting | FR-44, FR-56 | N |
| EV-002 | Reference Dataset Updated | Upload Reference File | MoL/PEF Administrator | ReferenceValue | Y: Document Intelligence (CV & Job Ad Analysis), Job Seeker Profile, Job Posting | FR-43 | N |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-127 | Skill Gap Identified | Labour Market Analytics | `RecordSkillSuggestionHandler` adds the emerging skill terms to the curation queue as `SkillSuggestion` entries. An administrator decides whether to add them to the skills list (Update Taxonomy Entry). Nothing is added automatically. |

**Policies owned by this context.**

The Event Storming assigns no policy to this context.

PO-49 reacts to this context's events, but it belongs to Document Intelligence, which re-standardises the affected data. Consumers also use the change feed to catch up after downtime.

**End-to-end flows this context takes part in.**

This context takes no step in the twelve Event Storming flows.

## 5. API design

**REST endpoints.** Each endpoint below is a separate list item.

- **`GET /api/v1/taxonomy/{kind}`**
  - The kind is one of: skills, occupations, training-programmes, job-categories, education-levels.
  - Request: `q`, `status`, `parent`, `cursor`.
  - Response: `[{ code, label{ar,en}, aliases, status, replacementCode? }]`, with `ETag: <version>`.
  - Role: any, including `Guest`.
  - Story: US-067.
- **`GET /api/v1/taxonomy/{kind}/autocomplete?q=&lang=`**
  - Response: the top matches on labels and aliases, in both scripts.
  - Role: any.
  - Story: US-067.
- **`GET /api/v1/taxonomy/{kind}/{code}`**
  - Response: the entry, resolving to its replacement if deprecated.
  - Role: any.
  - Story: US-067.
- **`POST /api/v1/taxonomy/{kind}`**
  - Request: `{ entries: [{ code?, label{ar,en}, aliases, attributes }] }`.
  - Response: `201 { taxonomyVersion }`, or `422`.
  - Role: `Administrator`.
  - Story: US-050.
- **`PATCH /api/v1/taxonomy/{kind}/{code}`**
  - Request: label, alias and attribute changes, with `If-Match`.
  - Response: `200 { taxonomyVersion }`.
  - Role: `Administrator`.
  - Story: US-050.
- **`POST /api/v1/taxonomy/{kind}/{code}/deprecate`**
  - Request: `{ replacementCode? }`.
  - Response: `200 { taxonomyVersion }`.
  - Role: `Administrator`.
  - Story: US-050.
- **`GET /api/v1/taxonomy/changes?sinceVersion=`**
  - Response: `[{ version, kind, code, changeType, replacementCode? }]`.
  - Role: `System`.
  - Story: US-050.
- **`GET /api/v1/taxonomy/skill-suggestions`**
  - Response: emerging skills with their demand counts.
  - Role: `Administrator`.
  - Story: US-050.
- **`GET /api/v1/reference-data`**
  - Response: the datasets, with version and last upload.
  - Role: `Administrator`.
  - Story: US-049.
- **`GET /api/v1/reference-data/{dataset}`**
  - Response: the values, with `ETag`.
  - Role: any.
  - Story: US-049.
- **`POST /api/v1/reference-data/{dataset}/files`**
  - Request: a CSV or Excel file.
  - Response: `202 { uploadId, preview: { added, updated, deprecated }, errors[] }`.
  - Role: `Administrator`.
  - Story: US-049.
- **`POST /api/v1/reference-data/{dataset}/files/{uploadId}/apply`**
  - Response: `200 { datasetVersion }`, or `409` if it is no longer current.
  - Role: `Administrator`.
  - Story: US-049.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-001 Taxonomy Entry Updated | `taxonomy.TaxonomyEntryUpdated.v1` | Document Intelligence (CV & Job Ad Analysis), Job Seeker Profile, Job Posting | `taxonomyVersion`, `kind`, `changes[]` (`code`, `changeType`: Added / Updated / Deprecated / Merged, `replacementCode?`), `changedAt` |
| EV-002 Reference Dataset Updated | `taxonomy.ReferenceDatasetUpdated.v1` | Document Intelligence (CV & Job Ad Analysis), Job Seeker Profile, Job Posting | `dataset`, `datasetVersion`, `taxonomyVersion`, `changes[]` (`code`, `changeType`, `replacementCode?`), `appliedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-127 Skill Gap Identified | `labour-market-analytics.SkillGapIdentified.v1` | Labour Market Analytics | `period` (`start`, `end`), `gaps[]` (`skillCode`, `demand`, `supply`, `gapRatio`), `emergingTerms[]` (`term`, `language`, `demandCount`, `growthRate`), `methodVersion` |

## 6. Data model

Schema `taxonomy`.

| Table | Key fields | Notes |
|---|---|---|
| `taxonomy_entry` | (`kind`, `code`) PK, `label` (json ar/en), `aliases` (json), `status`, `replacement_code?`, `parent_code?`, `external_code?` (ISCO, ISCED or Schema.org), `attributes` (json, for example education rank and skill kind), `introduced_version`, `deprecated_version?` | |
| `skill_occupation` | `occupation_code`, `skill_code`, `essential` | |
| `taxonomy_version` | `number` (PK), `published_at`, `published_by`, `notes` | |
| `taxonomy_change` | `version`, `kind`, `code`, `change_type`, `replacement_code?` | The change feed. |
| `reference_dataset` | `code` (PK), `name` (json), `version` | |
| `reference_value` | (`dataset_code`, `code`) PK, `label` (json), `sort_order`, `status`, `attributes` (json) | |
| `reference_file_upload` | `id`, `dataset_code`, `object_key`, `status` (Validated / Rejected / Applied), `errors` (json), `uploaded_by`, `uploaded_at` | |
| `skill_suggestion` | `id`, `term`, `language`, `demand_count`, `status`, `first_seen_at` | |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. Writes need `Administrator`; reads are public. |
| Downstream (consumer) | Labour Market Analytics | Domain events | Proposed in Event Storming section 6 | Events: EV-127 Skill Gap Identified | Proposed flow. EV-127 Skill Gap Identified feeds the curation queue. Labour Market Analytics suggests; administrators decide. |
| Upstream (supplier) | Document Intelligence (CV & Job Ad Analysis) | Published Language (shared kernel of terms) | Context Map #1 | Standard skills, occupations and education levels to code extracted data. Events: EV-001 Taxonomy Entry Updated, EV-002 Reference Dataset Updated | **Published Language (shared kernel of terms).** Codes, labels and aliases are the vocabulary Document Intelligence standardises into. EV-001 and EV-002 trigger its PO-49 re-standardisation. The change feed lets it catch up. |
| Upstream (supplier) | Job Posting | Published Language | Context Map #2 | Job categories, required skills and qualifications (FR-56). Events: EV-001 Taxonomy Entry Updated, EV-002 Reference Dataset Updated | **Published Language.** Job Posting validates categories, skills, education levels and languages against the taxonomy (FR-56) and flags retired codes from EV-001 and EV-002. |
| Upstream (supplier) | Job Seeker Profile | Published Language | Context Map #3 | Skills, education levels and training programmes. Events: EV-001 Taxonomy Entry Updated, EV-002 Reference Dataset Updated | **Published Language.** Profile pickers use the taxonomy. Retired codes on a profile are re-mapped through `replacementCode`. |

**Consumers without events.** Matching, Recommendation, Job Search & Discovery, Partner Job Integration and Labour Market Analytics also read the taxonomy through its cached API, as conformists. They are not in the Context Map because they need no change notification beyond the cache version (ETag).

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Performance | NFR-14, NFR-15 | Read-mostly. Responses are cached by version through ETags, and consumers keep a local cache, so a lookup almost never reaches the database. |
| Availability | NFR-55 | Consumers work from their cache when this context is down. Writes are rare and can wait. |
| Arabic and English | NFR-85, NFR-89, SRS 6.2 (3) | Both labels are required. Aliases cover dialect variants and spellings, which helps parsing and search. |
| Culture and politics | NFR-156, NFR-159, NFR-160, NFR-162 | Neutral terminology. The location dataset covers all Palestinian territories, with names approved by MoL. |
| Change safety | HS-29, NFR-146 | No deletes. Deprecation with replacement. A versioned change feed. Reference files are previewed before they are applied. |
| Audit | FR-41 | Every change set records who published it. The administrator's action is also in the admin audit log (Administration & Moderation). |
| Interoperability | NFR-116, NFR-117 | CSV and Excel import. Mappings to international classifications make the labour statistics comparable. |

## 9. Build, buy or adopt

**Build a thin curation module in-house; adopt the content.**

- **Built:** the module itself is small (CRUD with versioning).
- **Adopted (Recommendation):** seed the vocabularies from open international standards, adapted with MoL and PEF:
  - ISCO-08 for occupations;
  - ISCED 2011 for education levels;
  - a multilingual skills classification such as ESCO for skills, with its Arabic coverage checked.

This avoids inventing thousands of terms, and makes the platform's statistics comparable with the national statistics office and the ILO.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-29 | How do taxonomy changes (FR-43, FR-44) reach skills already standardised in profiles and postings? | FR-43, FR-44, FR-82 | Every context codes against the taxonomy; without versioning, old and new codes mix and matching quality drops. |

**New questions from this design.**

1. **Base classifications.** Which national or international classifications must the taxonomy follow? Does the national statistics office already have an occupation classification that MoL uses?
2. **Curators.** Who curates the taxonomy day to day: MoL, PEF, or both? Is there an approval step before a change is published?
3. **Location list.** Which location granularity is needed: governorate, locality, or both? Who approves the location names (NFR-160)?
