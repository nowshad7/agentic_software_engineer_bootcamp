# Technical Design: Job Search & Discovery

| Field | Value |
|---|---|
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery (Supporting) |
| SRS | section 3.2.2, 3.2.3; FR-59 to FR-66 |
| Key aggregates / entities (Context Map) | SearchQuery, SearchFilter, SavedSearch, FavouriteJob / InterestedList |
| User stories | 10 (10 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 5 (5 integration events) |
| Events consumed from other contexts | 13 |
| Module / message prefix | `job-search` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Job Search & Discovery/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Job Search & Discovery helps people find jobs:

- **Search modes.** Basic keyword search, advanced search by employer-defined attributes, and semantic search (FR-59 to FR-61).
- **Filters.** Location, salary, employment type, dates, requirements and sector (FR-62).
- **Ranking.** Relevance and skills-matching ranking with sorting options, plus the recommended jobs shown on login (FR-63).
- **Saving.** Favourites and the Interested List (FR-64, FR-66), and saved searches with new-job alerts (FR-65, FR-66).
- **Guests.** Guest browsing and the prompt to register (SRS 4.1 (5)).

**Domain and type.** It belongs to Job Posting & Discovery, a **Supporting** domain, built in-house on an adopted search engine.

- It owns no job data.
- It keeps a search-optimised projection of Job Posting's data.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-071](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md) | Basic Keyword Job Search | Job Seeker | Must | FR-59, FR-60 |
| [US-072](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-072%20Advanced%20Job%20Search%20by%20Employer-Defined%20Attributes.md) | Advanced Job Search by Employer-Defined Attributes | Job Seeker | Must | FR-60 |
| [US-073](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-073%20Semantic%20Job%20Search.md) | Semantic Job Search | Job Seeker | Must | FR-61 |
| [US-074](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-074%20Filter%20Jobs%20by%20Location%2C%20Salary%2C%20Type%20and%20Sector.md) | Filter Jobs by Location, Salary, Type and Sector | Job Seeker | Must | FR-62 |
| [US-075](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-075%20Filter%20Jobs%20by%20Dates%20and%20Requirements.md) | Filter Jobs by Dates and Requirements | Job Seeker | Must | FR-62 |
| [US-076](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-076%20Rank%20and%20Sort%20Search%20Results.md) | Rank and Sort Search Results | Job Seeker | Must | FR-63 |
| [US-078](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-078%20Guest%20Browsing%20of%20Job%20Listings.md) | Guest Browsing of Job Listings | Guest | Must | SRS 4.1 (5) Guest User |
| [US-079](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-079%20Prompt%20Guest%20to%20Register%20or%20Log%20In.md) | Prompt Guest to Register or Log In | Guest | Must | SRS 4.1 (5) Guest User |
| [US-080](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-080%20Save%20Jobs%20to%20Favourites%20and%20Interested%20List.md) | Save Jobs to Favourites and Interested List | Job Seeker | Must | FR-64, FR-66 |
| [US-081](../../02_User_Stories/Job%20Search%20%26%20Discovery/US-081%20Save%20Searches%20with%20New-Job%20Alerts.md) | Save Searches with New-Job Alerts | Job Seeker | Must | FR-65, FR-66 |

**Out of scope.**
- *The postings themselves.* That is Job Posting.
- *Computing match percentages and recommendations.* That is Matching and Recommendation; this context displays and ranks with them (US-077 is Recommendation's).
- *Delivering saved-search alerts.* That is Notification, from EV-105.
- *Applying for a job.* There is no requirement for it in Section 3 (HS-01). The "apply" button prompts guests to register (US-079), but the application itself has no owner yet.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["JobSearchController (REST, guest and job seeker)<br/>InterestedListController (REST)<br/>SavedSearchController (REST)<br/>SearchIndexEventConsumer (job posting, verification, matching and recommendation events)"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["SearchJobsHandler<br/>ViewJobDetailsHandler<br/>AddJobToInterestedListHandler<br/>RemoveJobFromInterestedListHandler<br/>SaveSearchWithAlertsHandler<br/>MatchNewJobToSavedSearchesHandler<br/>IndexJobPostingHandler<br/>Ranking signal projection handlers<br/>Query handlers<br/>Ports: SearchIndexPort, SavedSearchPercolatorPort, JobPostingQueryPort, EmbeddingPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["SearchQuery<br/>SearchFilter<br/>SavedSearch<br/>FavouriteJob<br/>InterestedList<br/>RelevanceRankingPolicy<br/>GuestAccessPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["OpenSearch job index (Arabic and English analyzers, k-NN)<br/>OpenSearch percolator for saved searches<br/>PostgreSQL repositories<br/>Job Posting query client<br/>Embedding client (AI services)<br/>Outbox and inbox"]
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
| Value object (aggregate in the Event Storming) | `SearchQuery` | Mode (Basic, Advanced, Semantic), keywords, a list of `SearchFilter`, sort, page. It is validated, not stored: the search is a query, and only its fact (EV-102) is published. |
| Value object | `SearchFilter` | One FR-62 criterion: keywords, location, salary range, employment type, date posted, application deadline, skills, education, training, years of experience, sector or industry. |
| Aggregate | `SavedSearch` | A job seeker's named `SearchQuery` with alert settings (alert on or off, and frequency Immediate / Daily / Weekly) (FR-65, FR-66). |
| Aggregate | `InterestedList` | One per job seeker. A set of `FavouriteJob` entries (FR-64 heart button, FR-66 Interested List). |
| Entity | `FavouriteJob` | A job posting ID and the time it was added. |
| Domain service | `RelevanceRankingPolicy` | Blends text relevance, semantic similarity and, for a signed-in job seeker, the match percentage (FR-63). |
| Domain service | `GuestAccessPolicy` | Decides which features a guest may use: browse and basic filters. Saving, alerts and applying require sign-in (SRS 4.1 (5)). |
| Domain events | EV-102, EV-103, EV-104, EV-105, EV-106 | |
| Repository interfaces | `SavedSearchRepository`, `InterestedListRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `SearchJobsHandler` | Query that records an event | Search Jobs | US-071, US-072, US-073, US-074, US-075, US-076, US-078 | EV-102 Job Search Performed |
| `ViewJobDetailsHandler` | Query that records an event | View Job Details | US-078 | EV-106 Job Posting Viewed |
| `AddJobToInterestedListHandler` | Command | Add Job to Interested List | US-080, US-079 (guest is prompted) | EV-103 Job Added to Interested List |
| `RemoveJobFromInterestedListHandler` | Command (**Assumption**: not in the Event Storming) | - | US-080 | none |
| `SaveSearchWithAlertsHandler` | Command | Save Search With Alerts | US-081, US-079 (guest is prompted) | EV-104 Search Saved |
| `UpdateSavedSearchHandler`, `DeleteSavedSearchHandler` | Command (**Assumption**) | - | US-081 | none |
| `MatchNewJobToSavedSearchesHandler` | Command (from PO-26) | Match New Job to Saved Searches | US-081 | EV-105 New Matching Job Found for Saved Search |
| `IndexJobPostingHandler` | Event projection (Job Posting and Employer Verification events) | - | US-071 to US-076, US-078 | none |
| `ProjectRankingSignalsHandler` | Event projection (EV-088, EV-091) | - | US-076 | none |
| `GetInterestedListQueryHandler`, `GetSavedSearchesQueryHandler`, `GetFilterOptionsQueryHandler`, `GetLandingJobsQueryHandler` | Queries | - | US-074, US-075, US-080, US-081, US-076 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `SearchIndexPort` | Index and query job documents, with facets | OpenSearch `job-postings` index |
| `SavedSearchPercolatorPort` | Stores saved searches as reverse queries and finds which match a new job (PO-26) | OpenSearch percolator index |
| `JobPostingQueryPort` | Full posting for indexing | Job Posting `GET /job-postings/{id}` |
| `EmbeddingPort` | Vector for semantic search queries and documents (FR-61) | Embedding endpoint of the AI services |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

**Search index.** The OpenSearch index `job-postings` has one document per posting that is Active and Public (or Targeted, with its audience). It has:

- Arabic and English analyzers, with Arabic normalisation and light stemming;
- keyword fields for the filters;
- a `dense_vector` field for semantic search;
- `employerVerified` and the source label.

A posting leaves the index on pause, expiry, archive, take-down, or a change to Private.

**Other stores.**

- PostgreSQL schema `job_search` for saved searches, the Interested List and the ranking signals.
- The index is a projection: it can be rebuilt from Job Posting at any time (NFR-58).

### Interface layer

- REST controllers under `/api/v1/job-search`.
- Event consumers.

## 3. Domain model

**Aggregates and invariants.**

- **`SearchQuery`**
  - At least one keyword or filter, or a browse sort.
  - Salary and experience ranges must have min ≤ max.
  - Guests are limited to the modes and filters that `GuestAccessPolicy` allows. **Assumption**: keyword search plus location, sector and date-posted filters.
- **`SavedSearch`**
  - Belongs to one job seeker.
  - At most 20 per job seeker. **Assumption.**
  - Alerts follow the job seeker's notification preferences in Notification. This context only sets the frequency.
- **`InterestedList`**
  - A posting appears at most once.
  - Saving requires a signed-in job seeker (US-079).
  - Items whose posting is no longer active stay on the list but are shown as closed.
- **Search results**
  - Results never include postings that are not Active, or not visible to the searcher (Private, or Targeted elsewhere).

```mermaid
classDiagram
  class SearchQuery {
    <<ValueObject>>
    +SearchMode mode
    +String keywords
    +List~SearchFilter~ filters
    +SortOrder sort
    +validateFor(Searcher searcher, GuestAccessPolicy policy)
  }
  class SearchFilter {
    <<ValueObject>>
    +FilterKind kind
    +String value
  }
  class SavedSearch {
    <<AggregateRoot>>
    +SavedSearchId id
    +JobSeekerId jobSeekerId
    +String name
    +SearchQuery query
    +bool alertsOn
    +AlertFrequency frequency
    +matches(JobDocument job) bool
  }
  class InterestedList {
    <<AggregateRoot>>
    +JobSeekerId jobSeekerId
    +List~FavouriteJob~ items
    +add(JobPostingId jobPostingId)
    +remove(JobPostingId jobPostingId)
  }
  class FavouriteJob {
    <<Entity>>
    +JobPostingId jobPostingId
    +Instant addedAt
  }
  class RelevanceRankingPolicy {
    <<DomainService>>
    +score(JobDocument job, SearchQuery query, MatchPercentage match) decimal
  }
  class GuestAccessPolicy {
    <<DomainService>>
    +allows(Feature feature, Searcher searcher) bool
  }
  SearchQuery *-- "0..*" SearchFilter
  SavedSearch *-- SearchQuery
  InterestedList *-- "0..*" FavouriteJob
  RelevanceRankingPolicy ..> SearchQuery
```

**Ranking rule (FR-63).** For a signed-in job seeker sorting by relevance:

- score = 0.5 × text relevance + 0.2 × semantic similarity + 0.3 × match percentage from their ranked list (EV-088).
- Guests get text and semantic relevance only.
- Other sorts are date posted, application deadline and salary.
- **Assumption**: these weights are configurable.

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-102 | Job Search Performed | Search Jobs | Job Seeker | SearchQuery | Y: Recommendation, Activity Tracking | FR-59, FR-60, FR-61, FR-62, FR-63 | N |
| EV-103 | Job Added to Interested List | Add Job to Interested List | Job Seeker | FavouriteJob / InterestedList | Y: Recommendation, Activity Tracking | FR-64, FR-66, FR-88 | N |
| EV-104 | Search Saved | Save Search With Alerts | Job Seeker | SavedSearch | Y: Activity Tracking | FR-65, FR-66 | N |
| EV-105 | New Matching Job Found for Saved Search | Match New Job to Saved Searches | Policy PO-26 | SavedSearch | Y: Notification | FR-65 | N |
| EV-106 | Job Posting Viewed | View Job Details | Job Seeker | None (query, no state change) | Y: Partner Job Integration, Activity Tracking | FR-116, FR-33 | N |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-053 | Verified Employer Badge Granted | Employer Verification | Set `employerVerified` on the employer's indexed postings (badge, and a "verified employers only" filter). |
| EV-064 | Job Posting Published | Job Posting | PO-26: Whenever a job posting is published, then check it against saved searches and alert the matching job seekers.<br/>Index the posting (`IndexJobPostingHandler` reads it through `JobPostingQueryPort`). |
| EV-065 | Job Posting Edited | Job Posting | Re-index the posting. |
| EV-066 | Application Deadline Extended | Job Posting | Update the deadline field in the index. |
| EV-067 | Job Posting Visibility Changed | Job Posting | Re-index with the new visibility. Remove the posting if it is now Private. |
| EV-068 | Job Posting Paused | Job Posting | Remove the posting from the index. |
| EV-069 | Job Posting Expired | Job Posting | Remove the posting from the index. It stays visible on Interested Lists as closed. |
| EV-070 | Job Posting Renewed | Job Posting | Re-index the posting. |
| EV-071 | Job Posting Archived | Job Posting | Remove the posting from the index. |
| EV-078 | Imported Job Posting Published | Job Posting | PO-26: Whenever a job posting is published, then check it against saved searches and alert the matching job seekers.<br/>Index the imported posting with its source label and backlink (FR-30, FR-35). |
| EV-088 | Jobs Ranked for Job Seeker | Matching | Store the job seeker's ranked match percentages as a ranking signal (FR-63). |
| EV-091 | Job Recommendations Generated | Recommendation | Cache the recommended jobs, for the landing page shown after sign-in (FR-63, US-077). |
| EV-121 | Job Posting Taken Down by Moderation | Job Posting | Remove the posting from the index at once. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-26 | Whenever a job posting is published, then check it against saved searches and alert the matching job seekers. | EV-064 Job Posting Published; EV-078 Imported Job Posting Published | Match New Job to Saved Searches | EV-105 New Matching Job Found for Saved Search | SRS |

**End-to-end flows this context takes part in.**

- **FL-07 Job search with saved-search alert**: steps 3 (Job Search Performed), 5 (Job Added to Interested List), 6 (Search Saved), 8 (New Matching Job Found for Saved Search).

## 5. API design

**REST endpoints.** Base path `/api/v1/job-search`. Each endpoint below is a separate list item.

- **`GET /jobs`**
  - Request: `q`, `mode` (basic, advanced, semantic), `location`, `salaryMin`, `salaryMax`, `employmentType`, `postedSince`, `deadlineBefore`, `skills`, `education`, `training`, `experienceYears`, `sector`, `verifiedOnly`, `sort` (relevance, match, datePosted, deadline, salary), `cursor`.
  - Response: `{ results: [{ jobPostingId, title, employerName, verified, location, salary?, deadline, matchPercentage?, source? }], facets, nextCursor }`.
  - Role: `Guest` (limited filters); `JobSeeker`.
  - Stories: US-071, US-072, US-073, US-074, US-075, US-076, US-078.
- **`GET /jobs/{jobPostingId}`**
  - Response: the job details, with the company, Verified badge, source and backlink. Includes `signInRequiredFor: [save, apply, alerts]` for guests.
  - Role: `Guest`; `JobSeeker`.
  - Stories: US-078, US-079.
- **`GET /filter-options`**
  - Response: the facets with taxonomy labels in the request language.
  - Role: `Guest`; `JobSeeker`.
  - Stories: US-074, US-075.
- **`GET /landing`**
  - Response: `{ recommended[], latest[], featured[] }` (FR-63; SRS 4.1 dynamic homepage).
  - Role: `Guest` (latest and featured only); `JobSeeker`.
  - Story: US-076.
- **`GET /interested-list`**
  - Response: `[{ jobPostingId, title, status, addedAt }]`.
  - Role: `JobSeeker`.
  - Story: US-080.
- **`POST /interested-list`**
  - Request: `{ jobPostingId }`.
  - Response: `201`, or `401` with a register/sign-in prompt for guests.
  - Role: `JobSeeker`.
  - Stories: US-080, US-079.
- **`DELETE /interested-list/{jobPostingId}`**
  - Response: `204`.
  - Role: `JobSeeker`.
  - Story: US-080.
- **`GET /saved-searches`**
  - Response: the job seeker's saved searches.
  - Role: `JobSeeker`.
  - Story: US-081.
- **`POST /saved-searches`**
  - Request: `{ name, query, alertsOn, frequency }`.
  - Response: `201`, or `401` with a prompt for guests.
  - Role: `JobSeeker`.
  - Stories: US-081, US-079.
- **`PATCH /saved-searches/{savedSearchId}`** and **`DELETE /saved-searches/{savedSearchId}`**
  - Response: `200` or `204`.
  - Role: `JobSeeker` (owner).
  - Story: US-081.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-102 Job Search Performed | `job-search.JobSearchPerformed.v1` | Recommendation, Activity Tracking | `searchId`, `jobSeekerId?` (absent for guests), `mode`, `keywords`, `filters{}`, `resultCount`, `performedAt` |
| EV-103 Job Added to Interested List | `job-search.JobAddedToInterestedList.v1` | Recommendation, Activity Tracking | `jobSeekerId`, `jobPostingId`, `addedAt` |
| EV-104 Search Saved | `job-search.SearchSaved.v1` | Activity Tracking | `savedSearchId`, `jobSeekerId`, `query{}`, `alertsOn`, `frequency`, `savedAt` |
| EV-105 New Matching Job Found for Saved Search | `job-search.NewMatchingJobFoundForSavedSearch.v1` | Notification | `savedSearchId`, `jobSeekerId`, `jobPostingId`, `jobTitle{ar,en}`, `frequency`, `foundAt` |
| EV-106 Job Posting Viewed | `job-search.JobPostingViewed.v1` | Partner Job Integration, Activity Tracking | `jobPostingId`, `jobSeekerId?`, `partnerSiteId?` (for partner usage statistics, FR-33), `viewedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-053 Verified Employer Badge Granted | `employer-verification.VerifiedEmployerBadgeGranted.v1` | Employer Verification | `employerId`, `verificationRequestId`, `method` (Automatic / Manual), `grantedAt` |
| EV-064 Job Posting Published | `job-posting.JobPostingPublished.v1` | Job Posting | `jobPostingId`, `employerId?`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `employerVerified`, `publishedAt` |
| EV-065 Job Posting Edited | `job-posting.JobPostingEdited.v1` | Job Posting | `jobPostingId`, `version`, `changedFields[]`, `editedBy` (Employer / Partner / Administrator) |
| EV-066 Application Deadline Extended | `job-posting.ApplicationDeadlineExtended.v1` | Job Posting | `jobPostingId`, `version`, `previousDeadline`, `newDeadline` |
| EV-067 Job Posting Visibility Changed | `job-posting.JobPostingVisibilityChanged.v1` | Job Posting | `jobPostingId`, `version`, `visibility`, `targetAudience?` |
| EV-068 Job Posting Paused | `job-posting.JobPostingPaused.v1` | Job Posting | `jobPostingId`, `version`, `pausedAt` |
| EV-069 Job Posting Expired | `job-posting.JobPostingExpired.v1` | Job Posting | `jobPostingId`, `version`, `reason` (DeadlineReached / ExpiryReached), `expiredAt` |
| EV-070 Job Posting Renewed | `job-posting.JobPostingRenewed.v1` | Job Posting | `jobPostingId`, `version`, `newDeadline`, `validThrough`, `renewedAt` |
| EV-071 Job Posting Archived | `job-posting.JobPostingArchived.v1` | Job Posting | `jobPostingId`, `version`, `reason` (Employer / PartnerWithdrawn / Administrator), `archivedAt` |
| EV-078 Imported Job Posting Published | `job-posting.ImportedJobPostingPublished.v1` | Job Posting | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `publishedAt` |
| EV-088 Jobs Ranked for Job Seeker | `matching.JobsRankedForJobSeeker.v1` | Matching | `jobSeekerId`, `rankedJobListVersion`, `thresholdApplied`, `entries[]` (`jobPostingId`, `matchPercentage`, `rank`; top 100) |
| EV-091 Job Recommendations Generated | `recommendation.JobRecommendationsGenerated.v1` | Recommendation | `jobSeekerId`, `recommendationVersion`, `entries[]` (`jobPostingId`, `score`, `rank`, `reasons[]`; top 20), `newSinceLastVersion[]` (job posting IDs, so Notification only notifies new ones), `titles{jobPostingId: {ar, en}}` |
| EV-121 Job Posting Taken Down by Moderation | `job-posting.JobPostingTakenDownByModeration.v1` | Job Posting | `jobPostingId`, `version`, `moderationDecisionId`, `action` (Suspended / Removed), `takenDownAt` |

## 6. Data model

Schema `job_search`, plus OpenSearch indexes.

| Store | Key fields | Notes |
|---|---|---|
| OpenSearch `job-postings` | `jobPostingId`, `title.ar`, `title.en`, `description.ar`, `description.en`, `skillCodes`, `educationLevelCode`, `trainingCodes`, `locationCode`, `workFormat`, `contractType`, `salaryMin`, `salaryMax`, `experienceMinMonths`, `postedAt`, `deadline`, `industryCode`, `categoryCode`, `employerName`, `employerVerified`, `visibility`, `targetAudience`, `sourceLabel?`, `backlink?`, `embedding` | A projection, rebuildable from Job Posting. |
| OpenSearch `saved-search-percolator` | `savedSearchId`, `jobSeekerId`, `query` (percolator) | Kept in sync with `saved_search`. |
| `saved_search` | `id`, `job_seeker_id`, `name`, `query` (json), `alerts_on`, `frequency`, `created_at`, `version` | |
| `interested_list_item` | `job_seeker_id`, `job_posting_id`, `added_at` | PK (`job_seeker_id`, `job_posting_id`). |
| `match_signal` | `job_seeker_id`, `job_posting_id`, `match_percentage`, `list_version` | From EV-088. |
| `landing_recommendation` | `job_seeker_id` (PK), `job_posting_ids[]`, `version` | From EV-091. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Recommendation | Customer / Supplier | Context Map #10 | Recommended jobs shown on login (FR-63). Events: EV-091 Job Recommendations Generated | Customer / Supplier, with this context as the customer. Recommended jobs on login come from Recommendation's query, pre-warmed by EV-091. If Recommendation is unavailable, the landing page falls back to Matching's ranked list (`match_signal`), then to the latest jobs. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. Search accepts anonymous (guest) requests. A token, when present, identifies the job seeker for personal ranking, saving and the Interested List. |
| Downstream (consumer) | Employer Verification | Domain events | Proposed in Event Storming section 6 | Events: EV-053 Verified Employer Badge Granted | Proposed flow. EV-053 sets `employerVerified` on the employer's indexed postings. |
| Downstream (consumer) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-064 Job Posting Published, EV-065 Job Posting Edited, EV-066 Application Deadline Extended, EV-067 Job Posting Visibility Changed, EV-068 Job Posting Paused, EV-069 Job Posting Expired, EV-070 Job Posting Renewed, EV-071 Job Posting Archived, EV-078 Imported Job Posting Published, EV-121 Job Posting Taken Down by Moderation | Proposed flow, the most important one in Event Storming section 6. Job Posting's lifecycle events keep the index current: thin events, then a read through `GET /job-postings/{id}`. The index is a disposable projection. |
| Downstream (consumer) | Matching | Domain events | Proposed in Event Storming section 6 | Events: EV-088 Jobs Ranked for Job Seeker | Proposed flow. EV-088 provides each job seeker's match percentages for "skills-matching ranking" (FR-63). |
| Upstream (supplier) | Activity Tracking | Domain events | Context Map #18 | Searches, saved searches and favourites. Events: EV-102 Job Search Performed, EV-103 Job Added to Interested List, EV-104 Search Saved, EV-106 Job Posting Viewed | Domain events (Context Map #18). EV-102, EV-103, EV-104 and EV-106 are recorded as job seeker activity (FR-116). Guest searches are recorded without a person ID. |
| Upstream (supplier) | Partner Job Integration | Domain events | Proposed in Event Storming section 6 | Events: EV-106 Job Posting Viewed | Proposed flow. EV-106 with `partnerSiteId` counts views of partner jobs for the partner's usage statistics (FR-33). |
| Upstream (supplier) | Recommendation | Domain events | Proposed in Event Storming section 6 | Events: EV-102 Job Search Performed, EV-103 Job Added to Interested List | Proposed flow. EV-102 and EV-103 are interest signals for content-based and collaborative filtering (FR-87, FR-88). |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-105 New Matching Job Found for Saved Search | EV-105 New Matching Job Found for Saved Search triggers the alert (PO-16), immediate or in the digest, per the saved search's frequency and the user's preferences. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Search speed | NFR-02 (< 2 s) | A dedicated search engine, filters on keyword fields, cached facets, cursor pagination. A semantic query adds one embedding call, which has a timeout; when the call fails, search falls back to keyword search (NFR-55). |
| Peak load | NFR-07 (5,000 concurrent users), NFR-16 | Replicated search nodes behind the load balancer. The query layer is stateless. |
| Arabic and English | NFR-85, NFR-87, SRS 6.2 (3) | Per-language analyzers, Arabic normalisation (alef, hamza, ta marbuta), cross-language semantic search through multilingual embeddings, and RTL rendering of results. |
| Guests and privacy | SRS 4.1 (5), NFR-40 | Guest searches carry no person ID. Tracking cookies are used only after consent. The cookie banner is clear and guest-friendly. |
| SEO | SRS 4.1 | Server-rendered public job pages, with the Schema.org JSON-LD from Job Posting. |
| Accessibility | NFR-78, NFR-80 | Filters and results are fully keyboard-operable and screen-reader-labelled. Results are announced on update. |
| Fault tolerance | NFR-55, NFR-58 | The index can be rebuilt from Job Posting. A consumer lag alert fires if the index falls behind (NFR-134). |

## 9. Build, buy or adopt

**Build the domain logic in-house; adopt the engine.**

- **Built:** ranking policy, guest rules, saved searches and the Interested List.
- **Adopted:** OpenSearch for full-text, faceted, vector and percolator search. Building a search engine would be wasted effort.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-01 | There is no 'apply for a job' requirement in Section 3, yet FR-116 tracks 'applications', FR-121 measures application rates, hiring rates and time-to-fill, and Section 4.1 lists a 'job search and application interface', a 'dashboard for tracking applications' and guests prompted to log in 'when they attempt to apply for a job'. Is applying (and recording a hire) in scope, and in which context? | FR-116, FR-121, FR-126; Section 4.1 (User Interfaces) | Without an Application Submitted or Candidate Hired event, application rate, hiring rate, time-to-fill (FR-121) and employment outcomes (FR-126) cannot be computed from platform data. A missing aggregate (Application) would need a new bounded context or a home in Job Posting. |
| HS-12 | What is a 'targeted' job posting (FR-57)? Targeted at whom, and who decides? | FR-57 | Targeting changes who Matching and Search may show the job to; the rule is unspecified. |

**New questions from this design.**

1. **Guest filters.** Which filters and modes may guests use? SRS 4.1 names location, sector and date posted as basic filters. Is semantic search for guests too?
2. **Favourites and Interested List.** Are "favourites" (FR-64) and the "Interested List" (FR-66) one list or two? The design treats them as one.
3. **Alert frequencies.** Which alert frequencies apply to saved searches, and does an alert respect the digest setting of FR-146?
4. **Search logs.** May keywords from searches be kept for "top searches" statistics (FR-46), and for how long?
