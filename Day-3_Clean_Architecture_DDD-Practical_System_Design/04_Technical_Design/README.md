# Technical Design - AI-Driven Job Matching Platform for Palestine

Day 3 of the Agentic Software Engineering Bootcamp (Clean Architecture and DDD, practical system design).

This folder holds one technical design per Bounded Context, plus this overview of the architecture and the conventions every context shares.

**Sources.** Every design is built from the Day 3 artefacts and uses their names unchanged:

- `00_Case_Study/Copy of Annex-A-Detailed-Software-Requirements-Specification-SRS.pdf`: the SRS. Section 3 has the functional requirements (FR-01 to FR-174). Sections 4 to 6 have the interfaces, the non-functional requirements (NFR-01 to NFR-162) and the other requirements.
- `01_Context_Map/Bounded Contexts.md`: 20 Bounded Contexts in 15 Domains, with their aggregates, ubiquitous language and the 24-row Context Map.
- `03_Event_Storming/Event Storming.md` and `Event Storming.xlsx`: 144 domain events, 57 policies, 29 hotspots and 12 flows.
- `02_User_Stories/`: 174 user stories with acceptance criteria.

**What is fact and what is assumption.** A statement taken from the SRS or an artefact cites it (FR-, NFR-, EV-, PO-, HS-, US- numbers). Anything else is marked **Assumption** or **Recommendation**. The SRS is silent on technology, so the designs stay technology-neutral. Section 5 below gives one concrete recommended stack and the reasons for each choice.

## 1. How to read a context design

Each `<Bounded Context>/Technical Design.md` has the same ten sections:

| # | Section | What it holds |
|---|---|---|
| 1 | Purpose and scope | Responsibility, domain and type, the user stories it serves, and what it does not do. |
| 2 | Clean Architecture layers | Domain, Application, Infrastructure and Interface layers, with a Mermaid diagram of the dependency direction. Use cases are mapped to user story IDs. |
| 3 | Domain model | Aggregates, entities, value objects and invariants, with a Mermaid class diagram. |
| 4 | Commands, events and policies | Tables generated from the Event Storming workbook: events owned, events consumed, policies, and the flows the context takes part in. |
| 5 | API design | REST endpoints with auth roles, and the integration events published and consumed with their payload fields. |
| 6 | Data model | Tables the context owns. There is no shared database. |
| 7 | Integration | Every relationship from the Context Map and the Event Storming, and how each is implemented. |
| 8 | Non-functional concerns | The SRS non-functional requirements that shape this context. |
| 9 | Build, buy or adopt | For Generic contexts, what to adopt and the thin integration kept in-house. For Core and Supporting contexts, why they are built. |
| 10 | Open questions | Event Storming hotspots that affect the context, plus new questions found during design. |

Tables in sections 4 and 7, and the hotspot table in section 10, are generated from the workbook and the Context Map. They cannot drift from the source names.

## 2. Architecture overview

### 2.1 Style: modular monolith, plus AI services and adopted products

**Recommendation:**

- **One modular monolith** (the *Platform*) holds the 11 Supporting contexts and the thin in-house parts of the 6 Generic contexts. Each context is one module with its own Clean Architecture layers and its own database schema.
- **One AI services deployable** holds the 3 Core contexts: Matching, Recommendation, and Document Intelligence (CV & Job Ad Analysis). They are separate modules inside it, and each can scale on its own.
- **Adopted products** do the heavy lifting for the Generic domains: an identity provider, an API gateway, a notification service, a headless CMS, a BI tool and an observability stack.

**Why not microservices from day one:**

- The SRS asks for a modular architecture (NFR-99), phased delivery with basic functions first (Section 2.5, Business Constraints), and a system that MoL technical staff can maintain after training (Section 2.5).
- Twenty independently deployed services would multiply what that team has to run: deployment, monitoring, data consistency and on-call.
- The volumes are moderate: 100,000 job seekers (NFR-18), 10,000 employers (NFR-19), 50,000 active postings (NFR-20), 5,000 peak concurrent users (NFR-07).
- A well-partitioned monolith that scales horizontally (NFR-16) handles these volumes.

**Why the AI contexts are separate:**

- They have a different runtime profile: CPU or GPU-heavy NLP and vector work (Section 2.4 asks for "server infrastructure capable of supporting AI processing requirements").
- They need a different ecosystem (Python machine-learning libraries).
- They need their own latency budgets: NFR-03 is 5 seconds per match and NFR-04 is 2 minutes per batch.
- Keeping them apart stops a long scoring batch from slowing page loads (NFR-01, NFR-05).

**The module boundary is the future service boundary.**

- No module reads another module's tables.
- Modules talk only through published events and published APIs.
- So any module can be extracted into its own service later without redesign, for example Partner Job Integration when the five or more partner sites arrive (SRS 4.3).
- This also suits the SRS view of the platform as "the core component of a more comprehensive LMIS in the future" (Section 2.1).

```mermaid
flowchart TB
  subgraph Clients["Clients"]
    Web["Web front end<br/>(responsive, Arabic and English, RTL)"]
    Partners["Partner job sites<br/>(e.g. jobs.ps)"]
    PowerBI["Microsoft Power BI"]
  end
  subgraph Edge["Edge"]
    Gateway["API gateway<br/>(Partner API Access)"]
    IdP["Identity provider<br/>(Identity & Access)"]
  end
  subgraph Platform["Platform modular monolith"]
    Supporting["11 Supporting context modules<br/>Job Seeker Profile, Employer Account & Company Profile,<br/>Employer Verification, Job Posting, Job Search & Discovery,<br/>Partner Job Integration, Government Data Gateway,<br/>Skills & Occupation Taxonomy, Activity Tracking,<br/>Labour Market Analytics, Administration & Moderation"]
    Thin["Thin modules for Generic contexts<br/>Notification, Content & Help Center, Report Builder,<br/>System Performance Monitoring, Partner API Access"]
  end
  subgraph AI["AI services"]
    Core["Matching<br/>Recommendation<br/>Document Intelligence (CV & Job Ad Analysis)"]
  end
  subgraph Adopted["Adopted products"]
    NotifySvc["Notification service<br/>(email, SMS, in-app)"]
    CMS["Headless CMS"]
    Obs["Observability stack"]
  end
  subgraph Data["Data and messaging"]
    Broker["Message broker<br/>(integration events)"]
    DB["Relational database<br/>(one schema per context)"]
    Search["Search engine"]
    Files["Object storage<br/>(CVs, documents, media)"]
  end
  subgraph External["External systems"]
    Gov["MoL, PEF, government ID,<br/>company and VAT registries,<br/>educational institutions"]
    Telco["Email and SMS gateways"]
  end
  Web --> Gateway
  Partners --> Gateway
  Gateway --> Platform
  Gateway --> AI
  Web -.->|OIDC sign-in| IdP
  Gateway -.->|token validation| IdP
  Platform <--> Broker
  AI <--> Broker
  Platform --> DB
  AI --> DB
  Platform --> Search
  Platform --> Files
  AI --> Files
  Thin --> NotifySvc
  Thin --> CMS
  NotifySvc --> Telco
  Platform -->|Anti-Corruption Layer| Gov
  PowerBI -->|reads published datasets| Platform
  Platform -.-> Obs
  AI -.-> Obs
```

### 2.2 Context diagram

The Context Map's relationships are drawn as solid arrows (PL = Published Language, C/S = Customer / Supplier, ACL = Anti-Corruption Layer, OHS = Open Host Service). The 27 flows that the Event Storming found but the Context Map does not show (Event Storming section 6) are drawn dotted and labelled *proposed*. Two cross-cutting relationships are left out to keep the picture readable: Identity & Access serves every context (Context Map #16), and every domain context publishes to Notification (Context Map #21).

```mermaid
flowchart LR
  subgraph D1["AI Job Matching & Recommendation (Core)"]
    C1["Matching"]
    C2["Recommendation"]
    C3["Document Intelligence (CV & Job Ad Analysis)"]
  end
  subgraph D2["Job Seeker Profile (Supporting)"]
    C4["Job Seeker Profile"]
  end
  subgraph D3["Employer Management & Verification (Supporting)"]
    C5["Employer Account & Company Profile"]
    C6["Employer Verification"]
  end
  subgraph D4["Job Posting & Discovery (Supporting)"]
    C7["Job Posting"]
    C8["Job Search & Discovery"]
  end
  subgraph D5["External Job Source Integration (Supporting)"]
    C9["Partner Job Integration"]
  end
  subgraph D6["Government Data Integration (Supporting)"]
    C10["Government Data Gateway"]
  end
  subgraph D7["Skills & Occupation Taxonomy (Supporting)"]
    C11["Skills & Occupation Taxonomy"]
  end
  subgraph D8["Labour Market Intelligence (Supporting)"]
    C12["Activity Tracking"]
    C13["Labour Market Analytics"]
  end
  subgraph D9["Platform Administration (Supporting)"]
    C14["Administration & Moderation"]
  end
  subgraph D10["Identity & Access Management (Generic)"]
    C15["Identity & Access"]
  end
  subgraph D11["API Management (Generic)"]
    C16["Partner API Access"]
  end
  subgraph D12["Notification (Generic)"]
    C17["Notification"]
  end
  subgraph D13["Content Management (Generic)"]
    C18["Content & Help Center"]
  end
  subgraph D14["Reporting & BI Tooling (Generic)"]
    C19["Report Builder"]
  end
  subgraph D15["Platform Monitoring (Generic)"]
    C20["System Performance Monitoring"]
  end
  C11 -->|"PL"| C3
  C11 -->|"PL"| C7
  C11 -->|"PL"| C4
  C3 -->|"C/S"| C4
  C4 -->|"C/S"| C1
  C7 -->|"C/S"| C1
  C3 -->|"C/S"| C1
  C1 -->|"C/S"| C2
  C12 -->|"C/S"| C2
  C2 -->|"C/S"| C8
  C2 -->|"C/S"| C5
  C9 -->|"ACL"| C7
  C16 -->|"OHS"| C9
  C10 -->|"ACL"| C6
  C10 -->|"ACL"| C4
  C4 -->|"events"| C12
  C8 -->|"events"| C12
  C12 -->|"C/S"| C13
  C13 -->|"C/S"| C19
  C14 -->|"C/S"| C7
  C14 -->|"C/S"| C6
  C1 -->|"events"| C20
  C14 -.->|"events (proposed)"| C5
  C14 -.->|"events (proposed)"| C15
  C14 -.->|"events (proposed)"| C4
  C3 -.->|"events (proposed)"| C7
  C5 -.->|"events (proposed)"| C6
  C5 -.->|"events (proposed)"| C15
  C6 -.->|"events (proposed)"| C14
  C6 -.->|"events (proposed)"| C5
  C6 -.->|"events (proposed)"| C10
  C6 -.->|"events (proposed)"| C7
  C6 -.->|"events (proposed)"| C8
  C7 -.->|"events (proposed)"| C14
  C7 -.->|"events (proposed)"| C3
  C7 -.->|"events (proposed)"| C8
  C7 -.->|"events (proposed)"| C13
  C7 -.->|"events (proposed)"| C9
  C7 -.->|"events (proposed)"| C2
  C8 -.->|"events (proposed)"| C9
  C8 -.->|"events (proposed)"| C2
  C4 -.->|"events (proposed)"| C3
  C4 -.->|"events (proposed)"| C10
  C4 -.->|"events (proposed)"| C15
  C4 -.->|"events (proposed)"| C2
  C13 -.->|"events (proposed)"| C11
  C1 -.->|"events (proposed)"| C5
  C1 -.->|"events (proposed)"| C8
  C9 -.->|"events (proposed)"| C14
```

### 2.3 How contexts communicate

| Need | Mechanism | Rule |
|---|---|---|
| Tell other contexts that something happened | **Integration events** on the message broker, written through a transactional outbox | The default. The publisher does not know its consumers. Delivery is at least once, so every consumer is idempotent (inbox table keyed by event `id`). |
| Keep data from another context for local decisions | **Local read model** built from that context's events | Example: Matching keeps a job seeker vector and a job vector, built from Job Seeker Profile, Job Posting and Document Intelligence events. A context never queries another context's tables. |
| Read fresh data at request time (rare) | **Synchronous query API** of the owning module (in-process interface inside the monolith, REST between deployables) | Only for reads. A timeout and circuit breaker are required (NFR-59), and the caller degrades gracefully when the read fails (NFR-55). |
| Change state in another context | **Never directly.** Publish an event and let the owner react through its own policy, or call the owner's public command API | Example: moderation publishes EV-119 Job Offering Suspended, and Job Posting reacts with PO-46. Administration & Moderation never edits job posting rows. |
| Talk to external systems (government, partners, gateways) | **Anti-Corruption Layer adapters** in the owning context's Infrastructure layer | External models never leak into the domain. Government Data Gateway and Partner Job Integration exist for exactly this. |
| Partners and other external clients call the platform | **Open Host Service** behind the API gateway, with a **Published Language** (versioned OpenAPI schema; job data in Schema.org JobPosting form, FR-56) | Partner API Access owns keys, OAuth 2.0, limits and versions. Partner Job Integration owns the job intake. |

**One exception for credentials.** Registration needs a password, and a password must never travel on the message bus. So the registration use cases in Job Seeker Profile and Employer Account & Company Profile do two things:

- They call Identity & Access synchronously to create a *pending* user account with the credentials.
- They then publish EV-013 Job Seeker Registered or EV-040 Employer Registered without the password.

Identity & Access then reacts with PO-01 or PO-17 and issues the OTP. **Assumption**: this realises PO-01 and PO-17 without putting secrets in events.

### 2.4 Phasing

SRS 1.2 says that SHALL requirements are Phase 1 and SHOULD requirements are Phase 2. The user stories follow it (Must = SHALL, Should = SHOULD). So the build order per context is:

| Bounded Context | Must stories (Phase 1) | Should stories (Phase 2) |
|---|---|---|
| Matching | 6 | 0 |
| Recommendation | 12 | 0 |
| Document Intelligence (CV & Job Ad Analysis) | 6 | 0 |
| Job Seeker Profile | 12 | 0 |
| Employer Account & Company Profile | 7 | 0 |
| Employer Verification | 3 | 0 |
| Job Posting | 10 | 0 |
| Job Search & Discovery | 10 | 0 |
| Partner Job Integration | 4 | 16 |
| Government Data Gateway | 0 | 5 |
| Skills & Occupation Taxonomy | 3 | 0 |
| Activity Tracking | 3 | 1 |
| Labour Market Analytics | 2 | 7 |
| Administration & Moderation | 10 | 0 |
| Identity & Access | 10 | 0 |
| Partner API Access | 0 | 6 |
| Notification | 14 | 0 |
| Content & Help Center | 13 | 0 |
| Report Builder | 0 | 8 |
| System Performance Monitoring | 0 | 6 |

Partner API Access, Government Data Gateway, Labour Market Analytics (except FR-46), Report Builder and System Performance Monitoring are almost all Phase 2. Phase 1 still needs their seams: the event topics and the ports. Then Phase 2 adds adapters, not redesigns.

## 3. Shared conventions

### 3.1 Naming

- **Use the artefacts' names exactly.**
  - Context names, aggregate names, command names and event names come unchanged from `Bounded Contexts.md` and the Event Storming workbook.
  - Where the artefacts use British spelling (`LabourMarketMetric`, `FavouriteJob`, *Standardise*), code keeps it. The ubiquitous language wins over a general spelling rule, so one concept never has two spellings.
- **Code identifiers.**
  - Classes are nouns in PascalCase (`JobPosting`, `CandidateShortlist`).
  - Methods are verbs in camelCase (`publish()`, `extendDeadline()`).
  - Constants are UPPER_SNAKE_CASE (`MAX_SHORTLIST_SIZE`).
  - No abbreviations, except universally known forms such as `CV`, `ID`, `URL`, `OTP`, `API`, `VAT`.
- **Commands** are imperative and keep the Event Storming wording: *Publish Job Posting* becomes `PublishJobPosting`, handled by `PublishJobPostingHandler`.
- **Queries** are named for what they return: `GetRankedJobListQuery`, handled by `GetRankedJobListQueryHandler`.
- **Domain events** are past tense, in the Event Storming wording: *Job Posting Published* becomes `JobPostingPublished`.
- **Message type** on the broker: `<module>.<EventName>.v<major>`, for example `job-posting.JobPostingPublished.v1`.
  - The module prefix is the context's slug (table below).
  - Each module publishes to one topic exchange named after its slug, with routing key = message type.
- **REST resources** are plural kebab-case nouns under `/api/v1`: `/api/v1/job-postings/{jobPostingId}`.
  - A state change that is a domain command is a sub-resource named after the command's verb: `POST /api/v1/job-postings/{jobPostingId}/publish`.
  - This keeps the HTTP API task-based, in the same language as the Event Storming.
- **Database:** one schema per context, named after the slug in snake_case. Tables and columns are snake_case.

| Context | Module / message prefix | Database schema |
|---|---|---|
| Matching | `matching` | `matching` |
| Recommendation | `recommendation` | `recommendation` |
| Document Intelligence (CV & Job Ad Analysis) | `document-intelligence` | `document_intelligence` |
| Job Seeker Profile | `job-seeker-profile` | `job_seeker_profile` |
| Employer Account & Company Profile | `employer-account` | `employer_account` |
| Employer Verification | `employer-verification` | `employer_verification` |
| Job Posting | `job-posting` | `job_posting` |
| Job Search & Discovery | `job-search` | `job_search` |
| Partner Job Integration | `partner-job-integration` | `partner_job_integration` |
| Government Data Gateway | `government-data-gateway` | `government_data_gateway` |
| Skills & Occupation Taxonomy | `taxonomy` | `taxonomy` |
| Activity Tracking | `activity-tracking` | `activity_tracking` |
| Labour Market Analytics | `labour-market-analytics` | `labour_market_analytics` |
| Administration & Moderation | `administration` | `administration` |
| Identity & Access | `identity-access` | `identity_access` |
| Partner API Access | `partner-api-access` | `partner_api_access` |
| Notification | `notification` | `notification` |
| Content & Help Center | `content-help-center` | `content_help_center` |
| Report Builder | `report-builder` | `report_builder` |
| System Performance Monitoring | `performance-monitoring` | `performance_monitoring` |

### 3.2 Event envelope

Every integration event uses the CloudEvents 1.0 JSON structure, which is technology-neutral. The event's own fields go in `data`.

| Field | Example | Meaning |
|---|---|---|
| `specversion` | `1.0` | CloudEvents version. |
| `id` | `0193f1c2-7a4e-7cc1-9b1e-2f6d0c1a9e01` | Unique event ID (UUIDv7). Consumers deduplicate on it. |
| `source` | `/job-matching/job-posting` | Publishing context. |
| `type` | `job-posting.JobPostingPublished.v1` | Message type (see 3.1). |
| `subject` | `jobPosting/0193f1b0-...` | Aggregate type and ID. It is also the ordering key: events for one aggregate are delivered in order. |
| `time` | `2026-11-26T09:30:00Z` | When the fact became true (UTC). |
| `datacontenttype` | `application/json` | Always JSON (SRS 4.4). |
| `dataschema` | `https://<host>/schemas/job-posting/JobPostingPublished/v1.json` | JSON Schema of `data`, published with the API docs. |
| `correlationid` (extension) | `0193f1c2-...` | Ties every event in one end-to-end flow together (for example FL-01). |
| `causationid` (extension) | `0193f1c1-...` | ID of the command or event that caused this one. |
| `actorid`, `actorrole` (extensions) | `0193...`, `Employer` | Who issued the command; `System` for policies and `Time` for schedulers. |
| `aggregateversion` (extension) | `7` | Aggregate version after the change. Consumers use it to ignore stale events. |
| `data` | `{ "jobPostingId": "...", ... }` | Event payload. Its fields are listed in each design's section 5. |

**Rules for payloads.**

1. **Identifiers, not personal data** (NFR-39 data minimisation). An event carries the aggregate ID and the facts a consumer needs to decide. A consumer that needs more asks the owner's query API.
   - Events that Notification turns into messages also name the business party to notify: `jobSeekerId`, `employerId`, or a user account ID for administrators. Notification resolves the person's contact details and preferences itself.
   - These events also carry the non-personal display fields the message needs, such as a job title as `{ ar, en }`.
2. **No secrets ever.** No passwords, OTP codes or API keys. EV-014 Activation OTP Issued carries an OTP challenge ID; Notification fetches the code once through a protected port.
3. **Bilingual text** travels as `{ "ar": "...", "en": "..." }` (NFR-85, NFR-90).
4. **Versioning.** Adding an optional field keeps `v1`. A breaking change publishes `v2` alongside `v1` until every consumer has moved.
5. **Failure handling.** Consumers retry with exponential backoff (NFR-69). After the retry limit the message goes to a dead-letter queue that System Performance Monitoring alerts on (NFR-134).

### 3.3 API conventions

- **Style.** REST over HTTPS with JSON (FR-111, SRS 4.4). Each module publishes an OpenAPI 3.1 document, and partner-facing ones are published through Partner API Access (FR-34, FR-112). TLS 1.3 is used everywhere (NFR-30).
- **Versioning.**
  - The major version goes in the path: `/api/v1/...` for the platform's own front end, `/partner/v1/...` for partners (FR-114).
  - The two previous major versions stay available until a published sunset date. **Assumption.**
- **Language.** The `Accept-Language: ar | en` header picks the language of messages and labels (NFR-85, NFR-86). Bilingual data fields return both languages.
- **Errors.** RFC 9457 Problem Details: `type`, `title`, `status`, `detail` and `errors[]` per field. Messages are bilingual and never expose internals (NFR-66, NFR-68). Partners also get the specific codes required by FR-27 (success, failure, duplicate, validation error).
- **Concurrency.** Responses carry `ETag` = aggregate version. Updates send `If-Match`, and a stale version gets `412 Precondition Failed`.
- **Idempotency.** Every `POST` that runs a command accepts an `Idempotency-Key` header. Retries from flaky mobile connections (SRS 2.5: "limited internet connectivity") then do not create duplicates.
- **Lists.** Cursor pagination (`?cursor=&limit=`), filters as query parameters, `sort=field,-field`.
- **Rate limits.** Enforced at the gateway (NFR-48). Partner limits come from FR-23.

### 3.4 Authentication and authorization

- **Users.** Users sign in through the identity provider (Identity & Access) with OpenID Connect (NFR-28).
  - The front end gets a short-lived access token (JWT), and every module validates it locally.
  - Roles come from the token. Ownership rules (for example, "only the employer that owns a posting may edit it") are checked in the Application layer.
- **Partners.** Partners use OAuth 2.0 client credentials or an API key issued by Partner API Access (FR-23, FR-113). The gateway enforces IP allow-lists, quotas and expiry.
- **Modules and AI services.** Each uses its own service account (client credentials) with the `System` role.

| Role | Who (SRS 2.3 and the stories) |
|---|---|
| `Guest` | Unregistered visitor (no token) - SRS 4.1 (5) |
| `JobSeeker` | Registered job seeker |
| `Employer` | Registered employer user |
| `Administrator` | MoL/PEF Administrator |
| `VerificationOfficer` | MoL Verification Officer (FR-16, FR-40) - a narrower administrator role |
| `GovernmentOfficial` | Government Official / Analyst (FR-120 to FR-127, FR-140) |
| `Partner` | External job site (OAuth client) |
| `System` | Platform modules, AI services and schedulers |

Fine-grained permissions sit under these roles and are assigned through EV-005 Role Permissions Assigned (FR-51, FR-142).

### 3.5 Data

- **No shared database.** Each context owns its schema. Database users are per module and have no grants on other schemas. Cross-context references are IDs only, never foreign keys.
- **Standard columns.**
  - IDs are UUIDv7 (time-ordered, safe to generate in the domain).
  - Every aggregate table has `version` (optimistic locking), `created_at` and `updated_at` (UTC).
  - Bilingual text is stored as JSON `{ "ar": ..., "en": ... }`.
- **Per-module messaging tables.** Every schema has `outbox_message` (pending integration events) and `inbox_message` (processed event IDs).
- **Sensitive data.** Sensitive columns (national ID, mobile, salary, documents) are encrypted at rest with AES-256 (NFR-29, NFR-34), with keys in a key management service (NFR-32). They are masked in the UI (NFR-31).
- **Files.** CVs, documents and media live in object storage. Only a reference is kept in the owning schema.
- **Deletion.**
  - EV-144 Account Deletion Requested is the single signal. Every context that holds the person's data erases or anonymises it in its own store (NFR-33, NFR-37).
  - What must be kept for audit is still open (HS-19).

### 3.6 Localisation, accessibility and culture

- **Languages and dates.**
  - Full Arabic and English everywhere, with right-to-left layout for Arabic (NFR-85 to NFR-87).
  - Locale-aware dates and numbers, and Hijri dates where appropriate (NFR-88, NFR-157).
  - UI text is kept out of code (SRS 6.2).
- **Search and AI.**
  - The search and AI pipelines use Arabic-aware text analysis: normalisation of alef/hamza/ta marbuta, light stemming, dialect variation (SRS 6.2 (3)).
  - Embedding models must be multilingual (FR-81, SRS 4.1: "different AI functions and techniques for both Arab and English").
- **Accessibility.** WCAG 2.1 AA (NFR-78 to NFR-84): server-rendered, keyboard-navigable pages and labelled forms.
- **Neutral wording.** Gender-sensitive and politically neutral terminology and geography (NFR-155 to NFR-162). This applies to taxonomy values, location lists and notification templates.

### 3.7 Audit and logging

The SRS asks for several audit trails. Each is domain data owned by one context, not a shared table.

| Audit trail | Owner | SRS |
|---|---|---|
| Administrative actions | Administration & Moderation (`AdminAuditLog`) | FR-41 |
| Government data exchanges | Government Data Gateway (`DataExchangeAuditRecord`) | FR-108 |
| Partner changes per job | Partner Job Integration (job-level audit) | FR-36 |
| Job status history | Job Posting (`StatusHistory`) | FR-69 |
| Authentication and access | Identity & Access (`AccessLog`) | FR-53, NFR-25 |
| Email and SMS delivery | Notification (`DeliveryLog`) | FR-147, FR-159 |

**Cross-cutting logs.**

- Every module writes structured logs (JSON, with `correlationid`) through OpenTelemetry to the observability stack (NFR-132, NFR-137).
- Reads and changes of personal data are logged as audit records with the actor, the purpose and the record ID (NFR-38).
- Log retention follows legal requirements (NFR-135).

### 3.8 Time as an actor

The Event Storming has "Time (scheduler)" as an actor. Its triggers are deadline auto-close (PO-27), weekly recommendations (PO-15), pull imports (PO-35), retention purge (PO-39), reporting periods (PO-40 to PO-42), token expiry (EV-061) and metric collection.

- Each trigger is a scheduled job inside the owning module, guarded by a distributed lock so that only one instance runs it.
- The job sends the same command a human would. Time-triggered behaviour therefore goes through the same aggregate rules.

## 4. Cross-cutting non-functional requirements

| Concern | SRS | Architectural answer |
|---|---|---|
| Response time | NFR-01 < 3 s page, NFR-02 < 2 s search, NFR-03 < 5 s match, NFR-04 batch < 2 min | <ul><li>Search runs on a dedicated search engine.</li><li>Match scores are precomputed and read from Matching's read model; only an on-demand single match runs inline.</li><li>Batches run asynchronously on the AI services.</li><li>Caches for taxonomy and reference data (NFR-15).</li></ul> |
| Throughput and scale | NFR-06, NFR-07, NFR-16 to NFR-21 | <ul><li>Stateless platform and AI instances behind a load balancer, scaled horizontally (NFR-16, NFR-57).</li><li>Plan for 100% yearly growth for three years (NFR-21): about 800,000 job seekers by year 3.</li><li>Approximate-nearest-neighbour vector indexes keep matching sub-linear.</li></ul> |
| Availability | NFR-50 99.5% in working hours, NFR-51 99.0% otherwise, NFR-54 no single point of failure | <ul><li>At least two instances of every deployable.</li><li>Replicated database (NFR-56) and clustered broker.</li><li>Maintenance announced in advance (NFR-53) through Notification and Content & Help Center.</li></ul> |
| Fault tolerance | NFR-55, NFR-58, NFR-59, NFR-69 | <ul><li>Circuit breakers and retries on every external adapter (government, partners, gateways).</li><li>The outbox makes event publication survive broker outages.</li><li>Asynchronous intake: a slow government system does not block registration.</li></ul> |
| Disaster recovery | NFR-60 to NFR-65, NFR-138 to NFR-142 | <ul><li>Daily incremental and weekly full backups, stored off-site.</li><li>Point-in-time recovery for an RPO of 1 hour (continuous write-ahead log archiving).</li><li>RTO of 4 hours for critical functions, tested twice a year.</li></ul> |
| Security | NFR-22 to NFR-49 | <ul><li>Identity provider with MFA, lockout and password policy.</li><li>RBAC.</li><li>TLS 1.3 everywhere; AES-256 at rest.</li><li>Gateway rate limiting and a web application firewall (NFR-45, NFR-48).</li><li>Dependency and container scanning in CI (NFR-46, NFR-49).</li></ul> |
| Privacy | NFR-36 to NFR-42, SRS 2.5 Regulatory | <ul><li>Data minimisation in events.</li><li>Consent records for profile visibility, SMS and cookies (SRS 4.1 (5)).</li><li>Export and delete of a user's own data (NFR-37), fanned out by events.</li><li>DPIA support for AI profiling (NFR-42).</li></ul> |
| Maintainability and portability | NFR-99 to NFR-111 | <ul><li>Module boundaries checked by architecture tests.</li><li>80% test coverage (NFR-104).</li><li>Configuration not code (NFR-103), held in Administration & Moderation and Identity & Access.</li><li>Containers (NFR-107).</li><li>No cloud-proprietary services, because hosting is undecided (SRS 2.4, Appendix B (2), NFR-106).</li></ul> |
| Observability | NFR-43, NFR-44, NFR-132 to NFR-137, FR-128 to FR-134 | <ul><li>OpenTelemetry traces, metrics and logs into the observability stack, which System Performance Monitoring adopts.</li></ul> |

## 5. Recommended technology stack

The SRS asks only for "modern web technologies", "AI and machine learning frameworks", portable hosting and containers (SRS 2.4, NFR-106 to NFR-111). The choices below are one coherent, all open-source or SRS-named, self-hostable stack. Each choice can be swapped for an equivalent without changing the domain or application layers.

| Concern | Recommendation | Why |
|---|---|---|
| Platform modular monolith | **Java 21 + Spring Boot 3 + Spring Modulith** | <ul><li>Spring Modulith makes each context a verified module: its architecture tests fail the build when one module reaches into another's internals (NFR-99).</li><li>It ships a transactional event publication registry, which is the outbox of section 2.3.</li><li>It is a mature, long-term-supported ecosystem with a large local hiring pool, so MoL technical staff can maintain it (SRS 2.5).</li></ul> |
| AI services | **Python 3.12 + FastAPI**, multilingual sentence-embedding models served locally (for example the multilingual E5 family), **CAMeL Tools** for Arabic morphology, **Apache Tika** for PDF/DOCX/TXT text extraction (FR-04) | <ul><li>Python is where Arabic NLP and embedding tooling lives (FR-73, FR-81).</li><li>Local models keep CVs and personal data inside the hosting boundary (NFR-36, FR-109), with no third-party AI API.</li><li>The algorithm is still open (SRS Appendix B (4)): this gives a baseline to evaluate against.</li></ul> |
| Relational database | **PostgreSQL 16** with **pgvector**, one schema per context, streaming replication with automatic failover (for example Patroni) | <ul><li>One proven open-source engine for transactional data and the vector indexes Matching needs (FR-70 "vector-based").</li><li>Database portability through standard SQL (NFR-109).</li><li>Replication (NFR-56) and point-in-time recovery (NFR-140).</li></ul> |
| Search | **OpenSearch** with the Arabic analyzer and k-NN | <ul><li>Keyword, filtered and semantic search in one engine (FR-59 to FR-63).</li><li>Search results within 2 s (NFR-02).</li><li>Apache-2.0 licensed.</li></ul> |
| Messaging | **RabbitMQ** (quorum queues, topic exchanges), fed by the outbox | <ul><li>Simple to operate for a small team.</li><li>Per-aggregate ordering by routing key, dead-letter queues and retries built in.</li><li>Event volume here is thousands per minute, not millions, so a log-based platform is not needed.</li></ul> |
| Object storage | **MinIO** (S3-compatible) with server-side encryption | <ul><li>CVs, documents, logos and report exports.</li><li>The S3 API keeps it portable to any cloud later (NFR-106).</li></ul> |
| Identity & Access | **Keycloak** | <ul><li>OIDC/OAuth 2.0 (NFR-28), TOTP MFA (FR-49, NFR-22), configurable password policy (FR-50), brute-force lockout (NFR-26), session timeouts (FR-52), roles (FR-51), and event listeners for the access log (FR-53).</li><li>SMS OTP activation (FR-02, FR-14, FR-156) needs a small custom authenticator that calls Notification.</li></ul> |
| API gateway | **Apache APISIX** | <ul><li>All the plugins FR-23 needs are open source: key-auth, OpenID Connect/JWT, ip-restriction, limit-count and consumer management.</li><li>Versioned routing (FR-114).</li></ul> |
| API docs | **OpenAPI 3.1 + Swagger UI**, served by Partner API Access | FR-34 and FR-112 name Swagger. |
| Notification | **Novu** (self-hosted) with an SMTP provider and a licensed Palestinian SMS aggregator | <ul><li>Templates, per-user channel preferences, digests, an in-app inbox over WebSockets (SRS 4.4) and delivery logs: FR-143 to FR-160.</li><li>Self-hosting keeps message content in-country.</li><li>**Assumption**: confirm the community edition's feature set in a spike.</li></ul> |
| Content & Help Center | **Strapi** (self-hosted headless CMS) with the internationalisation plugin; a front-end tour library for guided tours | <ul><li>Articles, categories and tags, media and roles (FR-161 to FR-174) without building a CMS.</li><li>Arabic and English content entries.</li></ul> |
| Reporting & BI | **Microsoft Power BI** (Power BI Report Server if hosting is on-premises) over a read-only reporting database fed by Labour Market Analytics | <ul><li>FR-135 names Power BI.</li><li>It covers the report builder, charts, exports and subscriptions (FR-136 to FR-142).</li><li>The platform keeps only the dataset publishing and access rules.</li></ul> |
| Observability | **OpenTelemetry**, **Prometheus**, **Grafana**, **Loki**, **Tempo**, **Alertmanager** | <ul><li>Standard open-source metrics, logs, traces, dashboards and alerts.</li><li>Covers FR-128 to FR-134 and NFR-132 to NFR-137.</li></ul> |
| Front end | **Next.js (React)** with server-side rendering, an internationalisation library with RTL, and an accessible component library | <ul><li>Public pages must be SEO-optimised (SRS 4.1), so they need server rendering.</li><li>Responsive (NFR-72); WCAG 2.1 AA (NFR-78).</li><li>It can later back the native mobile apps (SRS 2.4) through the same APIs.</li></ul> |
| Runtime | **Docker containers on Kubernetes** (k3s or a managed service), GitOps deployments | <ul><li>Containers (NFR-107) and horizontal scaling (NFR-16).</li><li>The same manifests run on-premises, in the cloud or hybrid (NFR-106).</li><li>Automated deployment (NFR-111).</li></ul> |

## 6. Index of context designs

| # | Bounded Context | Domain | Type | Stories | Events owned | Design |
|---|---|---|---|---|---|---|
| 1 | Matching | AI Job Matching & Recommendation | Core | 6 | 6 | [Technical Design](Matching/Technical%20Design.md) |
| 2 | Recommendation | AI Job Matching & Recommendation | Core | 12 | 6 | [Technical Design](Recommendation/Technical%20Design.md) |
| 3 | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Core | 6 | 5 | [Technical Design](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/Technical%20Design.md) |
| 4 | Job Seeker Profile | Job Seeker Profile | Supporting | 12 | 14 | [Technical Design](Job%20Seeker%20Profile/Technical%20Design.md) |
| 5 | Employer Account & Company Profile | Employer Management & Verification | Supporting | 7 | 4 | [Technical Design](Employer%20Account%20%26%20Company%20Profile/Technical%20Design.md) |
| 6 | Employer Verification | Employer Management & Verification | Supporting | 3 | 6 | [Technical Design](Employer%20Verification/Technical%20Design.md) |
| 7 | Job Posting | Job Posting & Discovery | Supporting | 10 | 12 | [Technical Design](Job%20Posting/Technical%20Design.md) |
| 8 | Job Search & Discovery | Job Posting & Discovery | Supporting | 10 | 5 | [Technical Design](Job%20Search%20%26%20Discovery/Technical%20Design.md) |
| 9 | Partner Job Integration | External Job Source Integration | Supporting | 20 | 17 | [Technical Design](Partner%20Job%20Integration/Technical%20Design.md) |
| 10 | Government Data Gateway | Government Data Integration | Supporting | 5 | 5 | [Technical Design](Government%20Data%20Gateway/Technical%20Design.md) |
| 11 | Skills & Occupation Taxonomy | Skills & Occupation Taxonomy | Supporting | 3 | 2 | [Technical Design](Skills%20%26%20Occupation%20Taxonomy/Technical%20Design.md) |
| 12 | Activity Tracking | Labour Market Intelligence | Supporting | 4 | 2 | [Technical Design](Activity%20Tracking/Technical%20Design.md) |
| 13 | Labour Market Analytics | Labour Market Intelligence | Supporting | 9 | 5 | [Technical Design](Labour%20Market%20Analytics/Technical%20Design.md) |
| 14 | Administration & Moderation | Platform Administration | Supporting | 10 | 10 | [Technical Design](Administration%20%26%20Moderation/Technical%20Design.md) |
| 15 | Identity & Access | Identity & Access Management | Generic | 10 | 14 | [Technical Design](Identity%20%26%20Access/Technical%20Design.md) |
| 16 | Partner API Access | API Management | Generic | 6 | 4 | [Technical Design](Partner%20API%20Access/Technical%20Design.md) |
| 17 | Notification | Notification | Generic | 14 | 10 | [Technical Design](Notification/Technical%20Design.md) |
| 18 | Content & Help Center | Content Management | Generic | 13 | 5 | [Technical Design](Content%20%26%20Help%20Center/Technical%20Design.md) |
| 19 | Report Builder | Reporting & BI Tooling | Generic | 8 | 7 | [Technical Design](Report%20Builder/Technical%20Design.md) |
| 20 | System Performance Monitoring | Platform Monitoring | Generic | 6 | 5 | [Technical Design](System%20Performance%20Monitoring/Technical%20Design.md) |

## 7. Open questions that cut across contexts

These need answers from the MoL/PEF product owners before or during build. The context designs reference them where they bite.

1. **HS-01 Applications and hires.**
   - The SRS has no "apply for a job" requirement in Section 3. Yet SRS 4.1 lists an application interface and a dashboard for tracking applications, NFR-08 asks for "100 job applications per minute", and FR-121 and FR-126 measure application rates, hiring rates and outcomes.
   - **Recommendation**: add a Supporting context *Job Application* in the Job Posting & Discovery domain. It would own an `Application` aggregate and the events *Application Submitted*, *Application Withdrawn*, *Candidate Hired* and *Job Posting Filled*.
   - It is not designed here because no artefact defines it. Matching, Labour Market Analytics, Activity Tracking and System Performance Monitoring leave a port for it.
2. **HS-07 Matching trigger model.**
   - Event-driven recalculation (PO-09, PO-10, PO-48) is assumed. It sets the load on the AI services.
   - The Matching design caps the work with vector pre-filtering and a top-K limit.
3. **HS-09 and HS-10 Ubiquitous language gaps.**
   - "Shortlist" means three things.
   - Job statuses are incomplete: there is no *suspended* or *removed* status.
   - Both change aggregate boundaries. The designs pick names and mark them as assumptions.
4. **Hosting** (SRS Appendix B (2)). On-premises, cloud or hybrid is undecided, so the stack avoids proprietary cloud services.
5. **Data migration** (SRS 6.1).
   - Existing MoL and PEF data must be migrated.
   - **Recommendation**: each context exposes an idempotent bulk-import use case that applies its own invariants, and a one-off migration job feeds it.
   - It never writes to the database directly.
   - **New question**: which datasets exist and in what quality (Appendix B (3))?
6. **AI algorithm and training data** (SRS Appendix B (4)). There is no labelled data for match quality yet (HS-22). The Matching and Recommendation designs start with a transparent weighted score plus embeddings, and log outcomes to learn from later.

## 8. Assumptions made in this design set

- **Packaging.** Modular monolith plus separate AI services, as argued in 2.1.
- **Credentials at registration.** They go to Identity & Access synchronously, never in events (2.3).
- **Event-driven policies.** Every Event Storming policy is a message handler in its owning context. Time-triggered policies are scheduled jobs in that context.
- **Owners of contested data.**
  - Corrected CV data is owned by Document Intelligence as the record of the correction (EV-028). The profile change itself is owned by Job Seeker Profile (PO-08). See HS-06.
  - The employer's own shortlist (FR-20) and talent pool (FR-96) are both kept in Recommendation's `TalentPool` aggregate. The system top-N list (FR-72) is Matching's `CandidateShortlist` (HS-09).
- **Retention defaults.** These are configuration, not decisions:
  - activity logs: 24 months;
  - access logs: 12 months;
  - admin and government audit: 7 years;
  - notifications: 12 months.
- **Exact values not in the SRS.** Shortlist size (default 100, FR-72), minimum match threshold (default 60%, FR-75) and session timeout (default 30 minutes) are configurable settings with the SRS examples as defaults.
