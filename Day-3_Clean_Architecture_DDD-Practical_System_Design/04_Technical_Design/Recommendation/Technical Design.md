# Technical Design: Recommendation

| Field | Value |
|---|---|
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation (Core) |
| SRS | section 3.3.2, 3.3.3 (and 3.2.2 FR-63, 3.6.2 FR-151); FR-85 to FR-96; FR-63 (recommended jobs on login); FR-151 (weekly recommendations content) |
| Key aggregates / entities (Context Map) | JobRecommendation, CandidateRecommendation, TalentPool, QualificationThreshold, BehaviourSignal |
| User stories | 12 (12 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 6 (5 integration events) |
| Events consumed from other contexts | 11 |
| Module / message prefix | `recommendation` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Recommendation/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Recommendation turns match scores and behaviour into personalised suggestions in both directions:

- **For job seekers:** jobs recommended on login (FR-63), personalised (FR-85, FR-89), from collaborative filtering (FR-87) and from content-based filtering (FR-88), plus weekly recommendations (FR-151).
- **For employers:** candidates per posting (FR-86, FR-90), ranked with strengths and gaps (FR-91), filtered by the employer's minimum qualification threshold (FR-92), searchable (FR-93), privacy-aware (FR-94), with availability, salary and fit insights (FR-95), and savable to talent pools (FR-96).

**Domain and type.** Recommendation belongs to AI Job Matching & Recommendation, a **Core** domain, and is built in-house.

- It consumes Matching's scores and never recalculates them.
- What it adds: behaviour signals, job seeker preferences, privacy rules and the employer's own filters.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-077](../../02_User_Stories/Recommendation/US-077%20Recommended%20Jobs%20on%20Login.md) | Recommended Jobs on Login | Job Seeker | Must | FR-63 |
| [US-095](../../02_User_Stories/Recommendation/US-095%20Personalised%20Job%20Recommendations.md) | Personalised Job Recommendations | Job Seeker | Must | FR-85, FR-89 |
| [US-096](../../02_User_Stories/Recommendation/US-096%20Collaborative%20Filtering%20Recommendations.md) | Collaborative Filtering Recommendations | System | Must | FR-87 |
| [US-097](../../02_User_Stories/Recommendation/US-097%20Content-Based%20Job%20Recommendations.md) | Content-Based Job Recommendations | Job Seeker | Must | FR-88 |
| [US-098](../../02_User_Stories/Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md) | Candidate Recommendations for a Job Posting | Employer | Must | FR-86, FR-90 |
| [US-099](../../02_User_Stories/Recommendation/US-099%20Candidate%20Ranking%20with%20Strengths%20and%20Gaps.md) | Candidate Ranking with Strengths and Gaps | Employer | Must | FR-91 |
| [US-100](../../02_User_Stories/Recommendation/US-100%20Minimum%20Qualification%20Threshold%20for%20Candidates.md) | Minimum Qualification Threshold for Candidates | Employer | Must | FR-92 |
| [US-101](../../02_User_Stories/Recommendation/US-101%20Search%20the%20Candidate%20Database.md) | Search the Candidate Database | Employer | Must | FR-93 |
| [US-102](../../02_User_Stories/Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md) | Respect Candidate Privacy in Recommendations | System | Must | FR-94 |
| [US-103](../../02_User_Stories/Recommendation/US-103%20Candidate%20Availability%2C%20Salary%20and%20Fit%20Insights.md) | Candidate Availability, Salary and Fit Insights | Employer | Must | FR-95 |
| [US-104](../../02_User_Stories/Recommendation/US-104%20Save%20Candidates%20to%20a%20Talent%20Pool.md) | Save Candidates to a Talent Pool | Employer | Must | FR-96 |
| [US-153](../../02_User_Stories/Recommendation/US-153%20Weekly%20Job%20Recommendations.md) | Weekly Job Recommendations | Job Seeker | Must | FR-151 |

**Out of scope.**
- *Calculating match scores and the system top-N shortlist (FR-72).* That is Matching.
- *Displaying recommendations inside search results and the employer dashboard.* That is Job Search & Discovery and Employer Account & Company Profile, which consume this context's events and queries.
- *Delivering the weekly recommendations by email or in-app.* That is Notification (HS-25).
- *Recording raw activity.* That is Activity Tracking, which supplies the behaviour signals.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["JobRecommendationController (REST)<br/>CandidateRecommendationController (REST)<br/>TalentPoolController (REST)<br/>CandidateSearchController (REST)<br/>RecommendationEventConsumer<br/>WeeklyRecommendationScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["GenerateJobRecommendationsHandler<br/>CompileWeeklyRecommendationsHandler<br/>GenerateCandidateRecommendationsHandler<br/>SetMinimumQualificationThresholdHandler<br/>SearchCandidateDatabaseHandler<br/>SaveCandidateToTalentPoolHandler<br/>RemoveCandidateFromTalentPoolHandler<br/>WithdrawCandidateHandler<br/>Query handlers<br/>Ports: CandidateProfilePort, JobSummaryPort, CandidateSearchIndexPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["JobRecommendation<br/>CandidateRecommendation<br/>TalentPool<br/>QualificationThreshold<br/>BehaviourSignal<br/>HybridRankingService<br/>CollaborativeFilteringService<br/>ContentBasedFilteringService<br/>CandidateInsightService<br/>CandidatePrivacyPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL repositories<br/>Collaborative filtering model job (implicit-feedback factorisation)<br/>Candidate search index (OpenSearch)<br/>Job Seeker Profile and Job Posting query clients<br/>Outbox and inbox"]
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
| Aggregate | `JobRecommendation` | One per job seeker. Holds the current list of recommended jobs, each with its score and reasons (matching, content-based, collaborative), plus the weekly digest list. |
| Aggregate | `CandidateRecommendation` | One per job posting. Holds the ranked, privacy-filtered candidates that pass the posting's threshold, each with insights. |
| Aggregate | `QualificationThreshold` | One per job posting. Set by the employer (FR-92): minimum match percentage, must-have skills, minimum education level, minimum experience. |
| Aggregate | `TalentPool` | Belongs to an employer. A named pool, or the per-posting shortlist that the employer builds by hand (FR-20, FR-96). Members are job seeker IDs with a note. |
| Entity | `BehaviourSignal` | Implicit feedback from one job seeker about one job: viewed, added to Interested List, searched (FR-87, FR-88). Weighted and time-decayed. |
| Value objects | `RecommendationReason`, `RecommendationScore`, `CandidateInsight` (strengths, gaps, availability, salary expectation, potential fit), `PoolKind` (Shortlist / TalentPool), `SearchCriteria` | |
| Domain services | `HybridRankingService`, `CollaborativeFilteringService`, `ContentBasedFilteringService`, `CandidateInsightService`, `CandidatePrivacyPolicy` | `HybridRankingService` blends the match percentage, content similarity and collaborative score, then applies the preference filters (FR-89). |
| Domain events | EV-091, EV-092, EV-093, EV-094, EV-095, EV-096 | |
| Repository interfaces | `JobRecommendationRepository`, `CandidateRecommendationRepository`, `QualificationThresholdRepository`, `TalentPoolRepository`, `BehaviourSignalRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `GenerateJobRecommendationsHandler` | Command (from PO-13) | Generate Job Recommendations | US-095, US-096, US-097, US-077 | EV-091 Job Recommendations Generated |
| `CompileWeeklyRecommendationsHandler` | Command (from PO-15, weekly) | Compile Weekly Recommendations | US-153 | EV-092 Weekly Job Recommendations Compiled |
| `GenerateCandidateRecommendationsHandler` | Command (from PO-14) | Generate Candidate Recommendations | US-098, US-099, US-102, US-103 | EV-093 Candidate Recommendations Generated |
| `SetMinimumQualificationThresholdHandler` | Command | Set Minimum Qualification Threshold | US-100 | EV-094 Qualification Threshold Set |
| `SearchCandidateDatabaseHandler` | Command and query (the search is tracked, FR-117) | Search Candidate Database | US-101, US-102 | EV-095 Candidate Search Performed |
| `SaveCandidateToTalentPoolHandler` | Command | Save Candidate to Talent Pool | US-104 | EV-096 Candidate Saved to Talent Pool |
| `CreateTalentPoolHandler`, `RemoveCandidateFromTalentPoolHandler` | Command | - (**Assumption**: management actions not in the Event Storming) | US-104 | none |
| `WithdrawCandidateHandler` | Command (on EV-034, EV-143, EV-144) | - | US-102 | none |
| `RecordBehaviourSignalHandler` | Event projection (EV-102, EV-103, EV-124) | - | US-096, US-097 | none |
| `GetRecommendedJobsQueryHandler` | Query (called on login) | - | US-077, US-095 | - |
| `GetWeeklyRecommendationsQueryHandler` | Query | - | US-153 | - |
| `GetCandidateRecommendationsQueryHandler` | Query | - | US-098, US-099, US-103 | - |
| `GetTalentPoolsQueryHandler` | Query | - | US-104 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `CandidateProfilePort` | Candidate card fields for insights and search: availability, salary expectation, location, education, skills. Privacy-filtered by the owner. | Job Seeker Profile query API |
| `JobSummaryPort` | Job title, employer, location and salary for content-based similarity and display | Job Posting query API |
| `CandidateSearchIndexPort` | Advanced candidate search with filters (FR-93) | OpenSearch index owned by this context |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `recommendation`. The candidate search index is a separate OpenSearch index owned by Recommendation. It is fed from `CandidateProfilePort` whenever a job seeker becomes matchable or changes.
- **Collaborative filtering.** A nightly job trains an implicit-feedback model on `BehaviourSignal`: either matrix factorisation or item-item similarity. Online requests only read the model's precomputed neighbours. **Assumption**: the SRS names collaborative filtering but no algorithm (Appendix B (4)).
- **Messaging.** Consumes the events in section 4 and publishes to exchange `recommendation`.

### Interface layer

- REST controllers under `/api/v1/recommendations`.
- Event consumers.
- A weekly scheduler for PO-15. **Assumption**: Sunday 08:00 Palestine time, the start of the working week (NFR-50).

## 3. Domain model

**Aggregates and invariants.**

- **`JobRecommendation`**
  - Only active postings the job seeker may see are recommended. A posting made private (EV-067) or closed drops out.
  - The job seeker's hard preferences are filters, not just signals (FR-89): preferred locations or online work, work arrangement, salary floor.
  - At most 50 entries. **Assumption.**
  - Each entry keeps at least one reason, so the UI can say why it was recommended.
  - Entries below the administrator's minimum match threshold (FR-75) are never shown.
- **`CandidateRecommendation`**
  - Never contains a private, deactivated or deleted profile (FR-94, US-102).
  - Every entry passes the posting's `QualificationThreshold` (FR-92).
  - Ordered by match quality (FR-91). Each entry carries strengths and gaps derived from the factor scores and the missing skills.
- **`QualificationThreshold`**
  - The minimum match percentage is 0 to 100.
  - **Assumption** pending HS-08: the effective cut-off is the higher of the employer's threshold and the administrator's minimum match threshold.
  - Only the employer that owns the posting may set it.
- **`TalentPool`**
  - Belongs to exactly one employer.
  - A job seeker appears at most once per pool.
  - Only recommendable job seekers can be added.
  - A member whose profile later becomes private stays in the pool but is shown as "no longer available", and their details are hidden. **Assumption**, HS-18.
  - A shortlist pool (`PoolKind.Shortlist`) is tied to one job posting; a talent pool is not (HS-09).

```mermaid
classDiagram
  class JobRecommendation {
    <<AggregateRoot>>
    +JobSeekerId jobSeekerId
    +List~RecommendedJob~ entries
    +List~JobPostingId~ weeklyDigest
    +int version
    +refresh(List~RecommendedJob~ candidates, JobPreferences preferences)
    +compileWeekly()
  }
  class RecommendedJob {
    <<ValueObject>>
    +JobPostingId jobPostingId
    +RecommendationScore score
    +List~RecommendationReason~ reasons
    +int rank
  }
  class CandidateRecommendation {
    <<AggregateRoot>>
    +JobPostingId jobPostingId
    +EmployerId employerId
    +List~RecommendedCandidate~ entries
    +regenerate(List~RankedCandidate~ ranking, QualificationThreshold threshold)
    +withdraw(JobSeekerId jobSeekerId)
  }
  class RecommendedCandidate {
    <<ValueObject>>
    +JobSeekerId jobSeekerId
    +MatchPercentage matchPercentage
    +CandidateInsight insight
    +int rank
  }
  class CandidateInsight {
    <<ValueObject>>
    +List~String~ strengths
    +List~String~ gaps
    +Availability availability
    +SalaryRange salaryExpectation
    +FitLabel potentialFit
  }
  class QualificationThreshold {
    <<AggregateRoot>>
    +JobPostingId jobPostingId
    +MatchPercentage minimumMatch
    +List~SkillCode~ mustHaveSkills
    +EducationLevelCode minimumEducation
    +int minimumExperienceMonths
    +admits(RecommendedCandidate candidate) bool
  }
  class TalentPool {
    <<AggregateRoot>>
    +TalentPoolId id
    +EmployerId employerId
    +PoolKind kind
    +JobPostingId jobPostingId
    +List~TalentPoolMember~ members
    +saveCandidate(JobSeekerId jobSeekerId, String note)
    +removeCandidate(JobSeekerId jobSeekerId)
  }
  class TalentPoolMember {
    <<Entity>>
    +JobSeekerId jobSeekerId
    +String note
    +Instant savedAt
  }
  class BehaviourSignal {
    <<Entity>>
    +JobSeekerId jobSeekerId
    +JobPostingId jobPostingId
    +SignalType type
    +decimal weight
    +Instant occurredAt
  }
  class HybridRankingService {
    <<DomainService>>
    +rank(JobSeekerId jobSeekerId) List~RecommendedJob~
  }
  JobRecommendation *-- "0..50" RecommendedJob
  CandidateRecommendation *-- "0..*" RecommendedCandidate
  RecommendedCandidate *-- CandidateInsight
  TalentPool *-- "0..*" TalentPoolMember
  CandidateRecommendation ..> QualificationThreshold : filtered by
  HybridRankingService ..> BehaviourSignal : uses
```

**Hybrid ranking rule.**

- score = 0.6 × match percentage + 0.25 × content similarity + 0.15 × collaborative score, after the hard preference filters.
- Content similarity compares the posting with jobs the job seeker has viewed or added to the Interested List.
- The collaborative score comes from job seekers with similar behaviour.
- **Assumption**: these are starting values, configurable in the module. A job seeker with no behaviour gets match-based recommendations only (cold start).

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-091 | Job Recommendations Generated | Generate Job Recommendations | Policy PO-13 | JobRecommendation | Y: Job Search & Discovery, Notification | FR-85, FR-87, FR-88, FR-89, FR-63 | Y |
| EV-092 | Weekly Job Recommendations Compiled | Compile Weekly Recommendations | Time (scheduler) | JobRecommendation | Y: Notification | FR-151 | N |
| EV-093 | Candidate Recommendations Generated | Generate Candidate Recommendations | Policy PO-14 | CandidateRecommendation | Y: Employer Account & Company Profile, Notification | FR-86, FR-90, FR-91, FR-94, FR-95 | Y |
| EV-094 | Qualification Threshold Set | Set Minimum Qualification Threshold | Employer | QualificationThreshold | N | FR-92 | N |
| EV-095 | Candidate Search Performed | Search Candidate Database | Employer | TalentPool search (query, no state change) | Y: Activity Tracking | FR-93, FR-94, FR-117 | N |
| EV-096 | Candidate Saved to Talent Pool | Save Candidate to Talent Pool | Employer | TalentPool | Y: Employer Account & Company Profile, Activity Tracking | FR-96, FR-20 | N |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-030 | Job Preferences Set | Job Seeker Profile | PO-13: Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). |
| EV-034 | Profile Visibility Changed | Job Seeker Profile | PO-14: Whenever candidates are ranked, a qualification threshold is set or a profile's visibility changes, then refresh candidate recommendations, excluding private profiles and candidates below the employer's threshold.<br/>Run `WithdrawCandidateHandler` when the profile becomes private: remove the job seeker from every `CandidateRecommendation` and from the candidate search index (FR-94). Re-include them when the profile becomes public. |
| EV-067 | Job Posting Visibility Changed | Job Posting | Update the local posting visibility. Drop a private or targeted posting from `JobRecommendation` lists it no longer belongs in, and freeze the posting's `CandidateRecommendation` while it is private. |
| EV-088 | Jobs Ranked for Job Seeker | Matching | PO-13: Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). |
| EV-089 | Candidates Ranked for Job Posting | Matching | PO-14: Whenever candidates are ranked, a qualification threshold is set or a profile's visibility changes, then refresh candidate recommendations, excluding private profiles and candidates below the employer's threshold. |
| EV-097 | User Signed In | Identity & Access | PO-13: Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). |
| EV-102 | Job Search Performed | Job Search & Discovery | PO-13: Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). |
| EV-103 | Job Added to Interested List | Job Search & Discovery | PO-13: Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). |
| EV-124 | User Activity Recorded | Activity Tracking | PO-13: Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). |
| EV-143 | Account Deactivation Requested | Job Seeker Profile | Withdraw the job seeker from candidate recommendations and search. Keep their talent-pool memberships, marked unavailable. Stop generating their job recommendations. |
| EV-144 | Account Deletion Requested | Job Seeker Profile | As for EV-143. Also delete their `JobRecommendation`, `BehaviourSignal` rows and talent-pool memberships (NFR-37). |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-13 | Whenever jobs are re-ranked for a job seeker or the job seeker shows new interest, then refresh personalised job recommendations (collaborative and content-based, honouring location, salary and work arrangement). | EV-088 Jobs Ranked for Job Seeker; EV-103 Job Added to Interested List; EV-102 Job Search Performed; EV-030 Job Preferences Set; EV-097 User Signed In; EV-124 User Activity Recorded | Generate Job Recommendations | EV-091 Job Recommendations Generated | SRS |
| PO-14 | Whenever candidates are ranked, a qualification threshold is set or a profile's visibility changes, then refresh candidate recommendations, excluding private profiles and candidates below the employer's threshold. | EV-089 Candidates Ranked for Job Posting; EV-094 Qualification Threshold Set; EV-034 Profile Visibility Changed | Generate Candidate Recommendations | EV-093 Candidate Recommendations Generated | SRS |
| PO-15 | Every week, compile job recommendations for each job seeker from search history and profile. | Time: weekly | Compile Weekly Recommendations | EV-092 Weekly Job Recommendations Compiled | SRS |

**End-to-end flows this context takes part in.**

- **FL-01 Job seeker onboarding to first match**: steps 16 (Job Recommendations Generated).
- **FL-03 Employer job posting to shortlist**: steps 8 (Candidate Recommendations Generated), 10 (Candidate Search Performed), 12 (Candidate Saved to Talent Pool).
- **FL-04 Partner onboarding and job push**: steps 15 (Job Recommendations Generated).
- **FL-07 Job search with saved-search alert**: steps 2 (Job Recommendations Generated).

## 5. API design

**REST endpoints.** Base path `/api/v1/recommendations`. Each endpoint below is a separate list item.

- **`GET /job-seekers/{jobSeekerId}/jobs`**
  - Request: `limit`.
  - Response: `[{ jobPostingId, title{ar,en}, employerName, score, reasons[] }]`.
  - Role: `JobSeeker` (self).
  - Stories: US-077, US-095, US-096, US-097.
- **`GET /job-seekers/{jobSeekerId}/weekly`**
  - Response: `{ weekStart, jobs[] }`.
  - Role: `JobSeeker` (self).
  - Story: US-153.
- **`GET /job-postings/{jobPostingId}/candidates`**
  - Request: `cursor`, `limit`.
  - Response: `[{ jobSeekerId, displayName, matchPercentage, strengths[], gaps[], availability, salaryExpectation, potentialFit }]`.
  - Role: `Employer` (owner of the posting).
  - Stories: US-098, US-099, US-102, US-103.
- **`GET /job-postings/{jobPostingId}/qualification-threshold`**
  - Response: the threshold.
  - Role: `Employer` (owner).
  - Story: US-100.
- **`PUT /job-postings/{jobPostingId}/qualification-threshold`**
  - Request: `{ minimumMatchPercentage, mustHaveSkillCodes[], minimumEducationLevelCode, minimumExperienceMonths }` with `If-Match`.
  - Response: `200`, or `422` if invalid.
  - Role: `Employer` (owner).
  - Story: US-100.
- **`POST /candidate-searches`**
  - Request: `{ keywords, skillCodes[], educationLevelCode, locationCodes[], experienceRange, availability, salaryRange }`.
  - Response: `{ searchId, results[] }` (public, recommendable profiles only).
  - Role: `Employer`.
  - Stories: US-101, US-102.
- **`GET /talent-pools`**
  - Response: the employer's pools with member counts.
  - Role: `Employer`.
  - Story: US-104.
- **`POST /talent-pools`**
  - Request: `{ name, kind: Shortlist / TalentPool, jobPostingId? }`.
  - Response: `201` with the pool.
  - Role: `Employer`.
  - Story: US-104.
- **`POST /talent-pools/{talentPoolId}/candidates`**
  - Request: `{ jobSeekerId, note? }`.
  - Response: `201`, or `409` if already a member.
  - Role: `Employer` (owner of the pool).
  - Story: US-104.
- **`DELETE /talent-pools/{talentPoolId}/candidates/{jobSeekerId}`**
  - Response: `204`.
  - Role: `Employer` (owner of the pool).
  - Story: US-104.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-091 Job Recommendations Generated | `recommendation.JobRecommendationsGenerated.v1` | Job Search & Discovery, Notification | `jobSeekerId`, `recommendationVersion`, `entries[]` (`jobPostingId`, `score`, `rank`, `reasons[]`; top 20), `newSinceLastVersion[]` (job posting IDs, so Notification only notifies new ones), `titles{jobPostingId: {ar, en}}` |
| EV-092 Weekly Job Recommendations Compiled | `recommendation.WeeklyJobRecommendationsCompiled.v1` | Notification | `jobSeekerId`, `weekStart`, `jobPostingIds[]` (top 10), `titles{jobPostingId: {ar, en}}` |
| EV-093 Candidate Recommendations Generated | `recommendation.CandidateRecommendationsGenerated.v1` | Employer Account & Company Profile, Notification | `jobPostingId`, `employerId`, `recommendationVersion`, `candidateCount`, `newCandidateCount`, `jobTitle{ar, en}` |
| EV-095 Candidate Search Performed | `recommendation.CandidateSearchPerformed.v1` | Activity Tracking | `searchId`, `employerId`, `criteria{}` (filter names and values, no free-text personal data), `resultCount`, `performedAt` |
| EV-096 Candidate Saved to Talent Pool | `recommendation.CandidateSavedToTalentPool.v1` | Employer Account & Company Profile, Activity Tracking | `talentPoolId`, `poolKind`, `employerId`, `jobPostingId?`, `jobSeekerId`, `savedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-030 Job Preferences Set | `job-seeker-profile.JobPreferencesSet.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `changedFields[]` (values are read through the matching-profile query) |
| EV-034 Profile Visibility Changed | `job-seeker-profile.ProfileVisibilityChanged.v1` | Job Seeker Profile | `jobSeekerId`, `visibility` (Public / Private), `publicLinkActive`, `changedAt` |
| EV-067 Job Posting Visibility Changed | `job-posting.JobPostingVisibilityChanged.v1` | Job Posting | `jobPostingId`, `version`, `visibility`, `targetAudience?` |
| EV-088 Jobs Ranked for Job Seeker | `matching.JobsRankedForJobSeeker.v1` | Matching | `jobSeekerId`, `rankedJobListVersion`, `thresholdApplied`, `entries[]` (`jobPostingId`, `matchPercentage`, `rank`; top 100) |
| EV-089 Candidates Ranked for Job Posting | `matching.CandidatesRankedForJobPosting.v1` | Matching | `jobPostingId`, `employerId?` (absent for partner jobs without a platform employer), `rankingVersion`, `entries[]` (`jobSeekerId`, `matchPercentage`, `rank`, `factorScores{}`, `missingSkillCodes[]`; top 500) |
| EV-097 User Signed In | `identity-access.UserSignedIn.v1` | Identity & Access | `userAccountId`, `role`, `partyType`, `partyId`, `mfaUsed`, `signedInAt` |
| EV-102 Job Search Performed | `job-search.JobSearchPerformed.v1` | Job Search & Discovery | `searchId`, `jobSeekerId?` (absent for guests), `mode`, `keywords`, `filters{}`, `resultCount`, `performedAt` |
| EV-103 Job Added to Interested List | `job-search.JobAddedToInterestedList.v1` | Job Search & Discovery | `jobSeekerId`, `jobPostingId`, `addedAt` |
| EV-124 User Activity Recorded | `activity-tracking.UserActivityRecorded.v1` | Activity Tracking | `activityEventId`, `actorType`, `actorId?`, `activityType`, `subjectType`, `subjectId?`, `statisticsCodes{}` (sector, category, location, contract type where relevant), `sourceEventId`, `occurredAt` |
| EV-143 Account Deactivation Requested | `job-seeker-profile.AccountDeactivationRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt` |
| EV-144 Account Deletion Requested | `job-seeker-profile.AccountDeletionRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt`, `erasureDueAt` |

## 6. Data model

Schema `recommendation`, plus the OpenSearch index `recommendation-candidates`.

| Table | Key fields | Notes |
|---|---|---|
| `job_recommendation` | `job_seeker_id` (PK), `version`, `generated_at` | |
| `recommended_job` | `job_seeker_id`, `rank`, `job_posting_id`, `score`, `reasons[]` | Replaced on every refresh. |
| `weekly_recommendation` | `job_seeker_id`, `week_start`, `job_posting_ids[]`, `compiled_at` | PK (`job_seeker_id`, `week_start`). |
| `candidate_recommendation` | `job_posting_id` (PK), `employer_id`, `version`, `generated_at`, `frozen` | |
| `recommended_candidate` | `job_posting_id`, `rank`, `job_seeker_id`, `match_percentage`, `strengths` (json), `gaps` (json), `availability`, `salary_expectation`, `potential_fit` | |
| `qualification_threshold` | `job_posting_id` (PK), `employer_id`, `minimum_match_percentage`, `must_have_skill_codes[]`, `minimum_education_level_code`, `minimum_experience_months`, `version` | |
| `talent_pool` | `id`, `employer_id`, `name`, `kind`, `job_posting_id?`, `created_at` | |
| `talent_pool_member` | `talent_pool_id`, `job_seeker_id`, `note`, `saved_at`, `available` | PK (`talent_pool_id`, `job_seeker_id`). |
| `behaviour_signal` | `job_seeker_id`, `job_posting_id`, `signal_type`, `weight`, `occurred_at` | Purged with the activity retention period (FR-118). |
| `candidate_availability` | `job_seeker_id` (PK), `recommendable`, `reason`, `updated_at` | Local projection of EV-034, EV-143 and EV-144. |
| `posting_visibility` | `job_posting_id` (PK), `visibility`, `active` | Local projection of EV-067 and Matching's lists. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Matching | Customer / Supplier | Context Map #8 | Match scores and ranked lists. Events: EV-088 Jobs Ranked for Job Seeker, EV-089 Candidates Ranked for Job Posting | Customer / Supplier, with Recommendation as the customer. It consumes EV-088 (ranked jobs per job seeker) and EV-089 (ranked candidates per posting, with factor scores and missing skills) as the only source of match quality. It never recomputes scores; for a single pair it calls Matching's `GET /match-scores`. |
| Downstream (consumer) | Activity Tracking | Customer / Supplier | Context Map #9 | Behaviour signals for collaborative filtering. Events: EV-124 User Activity Recorded | Customer / Supplier. EV-124 User Activity Recorded feeds `BehaviourSignal` for collaborative filtering (FR-87). Only job-related interactions are kept (views, interest, searches), not every activity. Behaviour use depends on HS-28. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions. Events: EV-097 User Signed In | Conformist on tokens and roles. EV-097 User Signed In also triggers PO-13, so that fresh recommendations are ready on the landing page (FR-63). |
| Downstream (consumer) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-067 Job Posting Visibility Changed | Proposed flow. EV-067 Job Posting Visibility Changed keeps private and targeted postings out of recommendations. Job titles and summaries for display come from Job Posting's query API through `JobSummaryPort`. |
| Downstream (consumer) | Job Search & Discovery | Domain events | Proposed in Event Storming section 6 | Events: EV-102 Job Search Performed, EV-103 Job Added to Interested List | Proposed flow. EV-102 Job Search Performed and EV-103 Job Added to Interested List are strong interest signals for content-based filtering (FR-88). They are stored as `BehaviourSignal`. |
| Downstream (consumer) | Job Seeker Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-030 Job Preferences Set, EV-034 Profile Visibility Changed, EV-143 Account Deactivation Requested, EV-144 Account Deletion Requested | Proposed flow. EV-030 (preferences for FR-89), EV-034 (visibility for FR-94), EV-143 and EV-144 (withdrawal). Candidate card fields are read through `CandidateProfilePort`, Job Seeker Profile's privacy-filtered query. **New proposal**: also subscribe to EV-029 Job Seeker Profile Updated, to keep the candidate search index fresh (see open questions). |
| Upstream (supplier) | Job Search & Discovery | Customer / Supplier | Context Map #10 | Recommended jobs shown on login (FR-63). Events: EV-091 Job Recommendations Generated | Customer / Supplier, with Recommendation as the supplier. Job Search & Discovery shows the recommended jobs on login from EV-091 or `GET /job-seekers/{id}/jobs`. The query is the source of truth; the event lets it pre-warm its cache. |
| Upstream (supplier) | Employer Account & Company Profile | Customer / Supplier | Context Map #11 | Matched job seekers and shortlists on the employer dashboard (FR-20). Events: EV-093 Candidate Recommendations Generated, EV-096 Candidate Saved to Talent Pool | Customer / Supplier. The employer dashboard shows candidate recommendations, shortlists and talent pools (FR-20) by reading this context's queries. EV-093 and EV-096 update the dashboard counters. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-091 Job Recommendations Generated, EV-092 Weekly Job Recommendations Compiled, EV-093 Candidate Recommendations Generated | EV-091 (new recommendations), EV-092 (weekly recommendations) and EV-093 (new candidates) trigger PO-16. Notification decides channel and timing from the user's preferences (HS-25). |
| Upstream (supplier) | Activity Tracking | Domain events | Event Storming consumer column (cross-cutting fan-in) | Events: EV-095 Candidate Search Performed, EV-096 Candidate Saved to Talent Pool | EV-095 Candidate Search Performed and EV-096 Candidate Saved to Talent Pool are recorded as employer activity (FR-117, PO-38). |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Login landing time | NFR-01 (< 3 s), FR-63 | Recommendations are precomputed and read from `recommended_job`. Sign-in only triggers an asynchronous refresh. |
| Candidate search speed | NFR-02 (< 2 s) | A dedicated OpenSearch index with filters. Results are paginated. |
| Privacy | FR-94, NFR-37, NFR-39, NFR-40 | Private and withdrawn profiles are excluded at write time (`candidate_availability`) and again at query time. Candidate cards come from Job Seeker Profile's privacy-filtered query. Behaviour signals are deleted on account deletion. Consent for behaviour-based personalisation is HS-28. |
| Explainability and fairness | FR-91, NFR-158 | Every recommendation carries reasons. Candidate insights state strengths and gaps in neutral wording. Gender is never a ranking input. |
| Arabic and English | NFR-85, NFR-90 | Reasons, strengths and gaps are codes rendered by the UI in the user's language. Content similarity uses multilingual embeddings. |
| Availability | NFR-55 | When the model job fails, the last model stays in use. When Recommendation is down, Job Search & Discovery falls back to Matching's ranked list. |
| Scale | NFR-18 to NFR-21 | Per-user lists are bounded (50). Collaborative filtering trains offline. Refreshes are debounced, at most one per job seeker per 10 minutes. **Assumption.** |

## 9. Build, buy or adopt

**Build in-house** (Core domain).

- **Adopted:** OpenSearch for candidate search, and a standard open-source recommender library for the implicit-feedback model.
- **Kept in-house:** the hybrid ranking, the privacy rules, the employer threshold logic and the insights. These are the platform's value.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-08 | How do the admin minimum match threshold (FR-75) and the employer minimum qualification threshold (FR-92) combine? | FR-75, FR-92 | Two thresholds owned by different contexts filter the same candidates; the order and the winner must be explicit. |
| HS-09 | 'Shortlist' means three things: the system top-100 (FR-72), the employer's own shortlist (FR-20) and the talent pool 'add to shortlist' (FR-96). | FR-20, FR-72, FR-96 | A ubiquitous-language conflict across Matching, Employer Account and Recommendation. Each needs its own name or one owner. |
| HS-18 | Does a 'private' profile (FR-10) take the job seeker out of matching and candidate recommendations, or only out of public view? How does it combine with the public URL (FR-11)? | FR-10, FR-11, FR-94 | FR-94 requires recommendations to respect privacy but does not define what private means for employers. |
| HS-25 | How are weekly recommendations (FR-151) delivered: email, in-app or both, and do they honour notification preferences (FR-145, FR-153)? | FR-145, FR-151, FR-153 | FR-151 sits in In-App Notifications but its content comes from Recommendation. |
| HS-28 | Recommendations use 'platform activity' and 'similar user behaviours' (FR-85, FR-87). Is consent needed for behaviour tracking? | FR-85, FR-87, FR-116 | Activity Tracking feeds Recommendation; privacy rules (FR-94, FR-109) suggest consent may be required. |

**New questions from this design.**

1. **Candidate search freshness.** Candidate search (FR-93) needs current profile data. The Event Storming does not route EV-029 Job Seeker Profile Updated to Recommendation. Should that flow be added? The alternative is to search a profile index owned by Job Seeker Profile.
2. **Strengths and gaps wording.** Who writes the "strengths and gaps" vocabulary in both languages (FR-91)? MoL/PEF content owners, or generated from taxonomy labels?
3. **Availability.** What does "availability" mean in FR-95: an immediate start date, notice period, or currently employed? It is not in the FR-03 profile fields.
4. **Weekly timing.** Which day and time do weekly recommendations (FR-151) run? The design assumes the start of the working week.
