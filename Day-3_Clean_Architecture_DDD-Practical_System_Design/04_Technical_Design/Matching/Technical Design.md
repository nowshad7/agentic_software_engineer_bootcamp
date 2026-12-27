# Technical Design: Matching

| Field | Value |
|---|---|
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation (Core) |
| SRS | section 3.3.1; FR-70 to FR-72, FR-75 to FR-78 |
| Key aggregates / entities (Context Map) | MatchScore, MatchingConfiguration (factor weights, minimum threshold), RankedJobList, CandidateShortlist |
| User stories | 6 (6 Must = SRS SHALL, Phase 1; 0 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 6 (4 integration events) |
| Events consumed from other contexts | 18 |
| Module / message prefix | `matching` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Matching/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Matching computes the match score between job seekers and job postings, ranks both directions, applies the administrator's minimum threshold and builds the top-N shortlist per posting (Context Map; SRS 3.3.1, FR-70 to FR-72, FR-75 to FR-78). It is the reason the platform exists.

**Domain and type.**
- Matching belongs to AI Job Matching & Recommendation, a **Core** domain. It is built in-house and gets the top investment.
- It owns only 6 events but consumes 18 from other contexts, the signature of a core domain (Event Storming section 6).
- Its input contract must be designed first: the job seeker vector, the job vector and the standardised skills.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-084](../../02_User_Stories/Matching/US-084%20Calculate%20Match%20Score.md) | Calculate Match Score | System | Must | FR-70, FR-71 |
| [US-085](../../02_User_Stories/Matching/US-085%20Top-Matching%20Candidate%20Shortlist%20per%20Job.md) | Top-Matching Candidate Shortlist per Job | Employer | Must | FR-72 |
| [US-087](../../02_User_Stories/Matching/US-087%20Minimum%20Match%20Threshold.md) | Minimum Match Threshold | MoL / PEF Administrator | Must | FR-75 |
| [US-088](../../02_User_Stories/Matching/US-088%20Ranked%20Matching%20Jobs%20for%20Job%20Seeker.md) | Ranked Matching Jobs for Job Seeker | Job Seeker | Must | FR-76, FR-77 |
| [US-089](../../02_User_Stories/Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md) | Reverse Match of Job Seekers for a Posting | Employer | Must | FR-77 |
| [US-090](../../02_User_Stories/Matching/US-090%20Configure%20Matching%20Factor%20Weights.md) | Configure Matching Factor Weights | MoL / PEF Administrator | Must | FR-78 |

**Out of scope.**
- *Turning CVs and job ads into structured data.* That is Document Intelligence (CV & Job Ad Analysis).
- *Personalised recommendations and the employer-facing candidate view.* That is Recommendation, which consumes the ranked lists: collaborative filtering, strengths and gaps, the employer qualification threshold and talent pools.
- *Search ranking.* That is Job Search & Discovery, which reads Matching's ranked lists for its "skills-matching ranking" (FR-63).
- *The employer's hand-picked shortlist (FR-20) and talent pools (FR-96).* Both are kept in Recommendation's `TalentPool`. Matching's `CandidateShortlist` is only the system-generated top-N (FR-72); see HS-09.
- *Matching quality measurement.* That is System Performance Monitoring (FR-129, PO-53).

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["MatchingController (REST, /api/v1/matching)<br/>MatchingConfigurationController (REST)<br/>MatchingEventConsumer (job seeker, job posting and Document Intelligence events)<br/>RecalculationScheduler (catch-up runs)"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["ConfigureMatchingFactorWeightsHandler<br/>SetMinimumMatchThresholdHandler<br/>CalculateMatchScoresHandler<br/>RankJobsByMatchPercentageHandler<br/>RankCandidatesHandler<br/>GenerateTopNShortlistHandler<br/>WithdrawJobSeekerFromMatchingHandler<br/>Projection handlers (JobSeekerVector, JobVector)<br/>Query handlers<br/>Ports: JobSeekerMatchingProfilePort, JobMatchingProfilePort, EmbeddingPort, CandidateRetrievalPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["MatchingConfiguration<br/>MatchScore<br/>RankedJobList<br/>CandidateShortlist<br/>JobSeekerVector, JobVector (local read models)<br/>MatchScoringService<br/>FactorCalculator per FR-71 factor<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["PostgreSQL + pgvector repositories<br/>ANN candidate retrieval (HNSW index)<br/>Embedding model adapter<br/>Job Seeker Profile and Job Posting query clients<br/>Outbox publisher and inbox<br/>Scheduler lock"]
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
| Aggregate | `MatchingConfiguration` | Singleton, versioned. Holds the factor weights (FR-78), the minimum match threshold (FR-75) and the shortlist size N (FR-72). |
| Aggregate | `MatchScore` | Score of one job seeker against one job posting. Holds the per-factor breakdown and the configuration version used. |
| Aggregate | `RankedJobList` | One per job seeker: postings at or above the threshold, ordered by match percentage (FR-75 to FR-77). |
| Aggregate | `CandidateShortlist` | One per job posting: the full reverse-match ranking (FR-77) and the top-N shortlist taken from it (FR-72). |
| Entity (read model) | `JobSeekerVector` | Local snapshot of what Matching needs from a job seeker: standardised skills, education level, training, location, experience, salary expectation, work arrangement, embedding, and whether the profile is matchable. |
| Entity (read model) | `JobVector` | Local snapshot of a posting: required skills, education level, training, location and work format, experience range, salary range, embedding, status, visibility. |
| Value objects | `MatchPercentage` (0 to 100), `FactorWeights`, `FactorScore`, `MatchFactor` (enum of the six FR-71 factors, extensible), `ExperienceRange`, `SalaryRange` (amount and currency), `LocationCode`, `SkillCode` (taxonomy code), `ConfigurationVersion` | Immutable, and validated on creation. |
| Domain service | `MatchScoringService` | Combines `FactorCalculator` results with the weights: score = Σ weight × factor score × 100. |
| Domain service | `FactorCalculator` (one per factor) | Skill overlap, education match, training match, location match, experience range, salary expectation range. Each returns a value from 0 to 1. |
| Domain events | EV-006, EV-007, EV-087, EV-088, EV-089, EV-090 | See section 4. |
| Repository interfaces | `MatchingConfigurationRepository`, `MatchScoreRepository`, `RankedJobListRepository`, `CandidateShortlistRepository`, `JobSeekerVectorRepository`, `JobVectorRepository` | Implemented in Infrastructure. |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `ConfigureMatchingFactorWeightsHandler` | Command | Configure Matching Factor Weights | US-090 | EV-006 Matching Factor Weights Configured |
| `SetMinimumMatchThresholdHandler` | Command | Set Minimum Match Threshold | US-087 | EV-007 Minimum Match Threshold Adjusted |
| `CalculateMatchScoresHandler` | Command (from PO-09, PO-10, PO-48) | Calculate Match Scores | US-084 | EV-087 Match Scores Calculated |
| `RankJobsByMatchPercentageHandler` | Command (from PO-11) | Rank Jobs by Match Percentage | US-088 | EV-088 Jobs Ranked for Job Seeker |
| `RankCandidatesHandler` | Command (from PO-11) | Rank Candidates (reverse match) | US-089 | EV-089 Candidates Ranked for Job Posting |
| `GenerateTopNShortlistHandler` | Command (from PO-12) | Generate Top-N Shortlist | US-085 | EV-090 Candidate Shortlist Generated |
| `WithdrawJobSeekerFromMatchingHandler` | Command (from PO-47) | Withdraw Job Seeker From Matching | US-088, US-089 (privacy side) | none (removes the job seeker from lists, then re-ranks) |
| `ProjectJobSeekerVectorHandler`, `ProjectJobVectorHandler` | Event projection | - | US-084 | none |
| `GetRankedJobListQueryHandler` | Query | - | US-088 | - |
| `GetCandidateRankingQueryHandler` | Query | - | US-089 | - |
| `GetCandidateShortlistQueryHandler` | Query | - | US-085 | - |
| `GetMatchScoreQueryHandler` | Query (on demand; computes inline if missing, within NFR-03's 5 s) | - | US-084 | - |
| `GetMatchingConfigurationQueryHandler` | Query | - | US-087, US-090 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `JobSeekerMatchingProfilePort` | Reads the matchable fields of a profile after a change event (Customer / Supplier contract with Job Seeker Profile) | REST/in-process client of Job Seeker Profile's matching-profile query |
| `JobMatchingProfilePort` | Reads a posting's requirements and the Document Intelligence attributes | Client of the Job Posting query API |
| `EmbeddingPort` | Turns a profile or posting into a multilingual vector (FR-73) | Local embedding model in the AI services |
| `CandidateRetrievalPort` | Returns the top-K nearest postings or job seekers by vector and hard filters, so that not every pair is scored | pgvector HNSW index |
| `EventPublisher` | Publishes integration events | Outbox |

### Infrastructure layer

- **Persistence.** PostgreSQL schema `matching`, with pgvector for the two embedding columns and an HNSW index on each. Match scores are partitioned by job posting.
- **Messaging.** Consumes the job seeker, job posting and Document Intelligence events listed in section 4 through the inbox. Publishes through the outbox to exchange `matching`.
- **Retrieval-then-score.** Scoring all pairs is impossible at scale: 100,000 job seekers × 50,000 postings is 5 × 10⁹ pairs (NFR-18, NFR-20), and doubling yearly (NFR-21). So `CalculateMatchScoresHandler` works in two stages:
  1. It retrieves the K nearest counterparts. **Assumption**: K = 500, configurable. Hard filters apply: the posting is active and visible, and the job seeker is matchable.
  2. It scores those K pairs with the weighted factors.
- **Batching.** Configuration changes (PO-48) trigger a background re-score in pages of postings. The SRS budget is 2 minutes per standard batch (NFR-04), so large re-scores run as many small batches. Until the new scores land, the last good lists keep being served.
- **External adapters.** None. Matching talks to no external system.

### Interface layer

- REST controllers under `/api/v1/matching` (section 5).
- Event consumers for the consumed events.
- A scheduled catch-up job re-scores any vector whose `source_version` is newer than its last calculation (self-healing after outages, NFR-58).

## 3. Domain model

**Aggregates and invariants.**

- **`MatchingConfiguration`**
  - The six FR-71 factors are always present. More may be added, because FR-71 says "minimally".
  - Each weight is ≥ 0, and the weights sum to 1.00 (100%).
  - The threshold is 0 to 100%. **Assumption**: default 60%, the FR-75 example.
  - The shortlist size N is 1 to 500. **Assumption**: default 100, the FR-72 example.
  - Every change increments `version` and raises EV-006 or EV-007. Earlier versions are kept for audit and for explaining old scores.
- **`MatchScore`**
  - The percentage equals Σ(weight × factor score) × 100 under the configuration version stored with it.
  - A score is only valid while the input versions of its `JobSeekerVector` and `JobVector` match the ones recorded. Otherwise it is stale and must be recomputed (US-084 criterion 4).
  - No score exists for a posting that is not active, or for a job seeker who is not matchable.
- **`RankedJobList`**
  - Entries are sorted by match percentage, descending (FR-76).
  - Every entry is ≥ the minimum threshold in force (FR-75).
  - It contains only postings the job seeker may see: public, or targeted at them (HS-12).
- **`CandidateShortlist`**
  - The reverse-match ranking is sorted by percentage, descending (FR-77).
  - The shortlist is its first N entries (FR-72).
  - Job seekers whose profile is private or withdrawn are never included (FR-94, PO-47; **Assumption** pending HS-18).
  - Partner jobs whose employer is not on the platform get a ranking but no employer-facing shortlist (HS-17, **Assumption**).

```mermaid
classDiagram
  class MatchingConfiguration {
    <<AggregateRoot>>
    +MatchingConfigurationId id
    +FactorWeights factorWeights
    +MatchPercentage minimumMatchThreshold
    +int shortlistSize
    +ConfigurationVersion version
    +configureFactorWeights(FactorWeights weights)
    +setMinimumMatchThreshold(MatchPercentage threshold)
  }
  class FactorWeights {
    <<ValueObject>>
    +Map~MatchFactor, decimal~ weights
    +weightOf(MatchFactor factor) decimal
  }
  class MatchScore {
    <<AggregateRoot>>
    +JobSeekerId jobSeekerId
    +JobPostingId jobPostingId
    +MatchPercentage percentage
    +List~FactorScore~ factorScores
    +ConfigurationVersion configurationVersion
    +isStale(JobSeekerVector seeker, JobVector job) bool
  }
  class FactorScore {
    <<ValueObject>>
    +MatchFactor factor
    +decimal value
    +decimal weight
  }
  class RankedJobList {
    <<AggregateRoot>>
    +JobSeekerId jobSeekerId
    +List~RankedJobEntry~ entries
    +rank(List~MatchScore~ scores, MatchPercentage threshold)
  }
  class RankedJobEntry {
    <<ValueObject>>
    +JobPostingId jobPostingId
    +MatchPercentage percentage
    +int rank
  }
  class CandidateShortlist {
    <<AggregateRoot>>
    +JobPostingId jobPostingId
    +List~CandidateEntry~ ranking
    +List~CandidateEntry~ shortlist
    +rankCandidates(List~MatchScore~ scores)
    +generateTopN(int size)
  }
  class CandidateEntry {
    <<ValueObject>>
    +JobSeekerId jobSeekerId
    +MatchPercentage percentage
    +int rank
  }
  class JobSeekerVector {
    <<ReadModel>>
    +JobSeekerId jobSeekerId
    +List~SkillCode~ skills
    +EducationLevelCode educationLevel
    +LocationCode location
    +ExperienceRange experience
    +SalaryRange salaryExpectation
    +Embedding embedding
    +bool matchable
  }
  class JobVector {
    <<ReadModel>>
    +JobPostingId jobPostingId
    +List~SkillCode~ requiredSkills
    +EducationLevelCode requiredEducation
    +WorkFormat workFormat
    +ExperienceRange experienceRange
    +SalaryRange salaryRange
    +Embedding embedding
    +bool matchable
  }
  class MatchScoringService {
    <<DomainService>>
    +score(JobSeekerVector seeker, JobVector job, MatchingConfiguration configuration) MatchScore
  }
  MatchingConfiguration *-- FactorWeights
  MatchScore *-- "6..*" FactorScore
  RankedJobList *-- "0..*" RankedJobEntry
  CandidateShortlist *-- "0..*" CandidateEntry
  MatchScoringService ..> JobSeekerVector
  MatchScoringService ..> JobVector
  MatchScoringService ..> MatchScore : creates
```

**Factor calculators.** These are the domain rules. The SRS names the factors but not the formulas, so each formula is an **Assumption** to be validated with MoL/PEF (Appendix B (4)).

| Factor (FR-71) | Rule (0 to 1) |
|---|---|
| Skill overlap | Share of the posting's required skill codes held by the job seeker. Primary skills weigh double. Taxonomy neighbours earn partial credit, from embedding similarity of the skill labels. |
| Education match | 1 if the job seeker's education level is ≥ the required level, minus 0.25 per level short. |
| Training match | Share of the required or preferred training programmes completed. |
| Location match | 1 if the work format is online, or the location is the same or among the job seeker's preferred locations. Partial for hybrid or a neighbouring governorate. 0 otherwise. |
| Experience range | 1 inside the posting's range, decaying linearly to 0 at 3 years outside it. |
| Salary expectation range | Overlap of the job seeker's expected range with the posting's range, after conversion to one currency. |

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-006 | Matching Factor Weights Configured | Configure Matching Factor Weights | MoL/PEF Administrator | MatchingConfiguration | N | FR-78, FR-71 | N |
| EV-007 | Minimum Match Threshold Adjusted | Set Minimum Match Threshold | MoL/PEF Administrator | MatchingConfiguration | N | FR-75 | N |
| EV-087 | Match Scores Calculated | Calculate Match Scores | Policy PO-09, PO-10, PO-48 | MatchScore | Y: System Performance Monitoring | FR-70, FR-71, FR-73 | Y |
| EV-088 | Jobs Ranked for Job Seeker | Rank Jobs by Match Percentage | Policy PO-11 | RankedJobList | Y: Recommendation, Job Search & Discovery | FR-75, FR-76, FR-77, FR-63 | N |
| EV-089 | Candidates Ranked for Job Posting | Rank Candidates (reverse match) | Policy PO-11 | CandidateShortlist | Y: Recommendation, Employer Account & Company Profile | FR-77 | N |
| EV-090 | Candidate Shortlist Generated | Generate Top-N Shortlist | Policy PO-12 | CandidateShortlist | Y: Employer Account & Company Profile, Notification | FR-72, FR-20 | Y |

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-021 | Onboarding Level 2 Completed | Job Seeker Profile | PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. |
| EV-025 | CV Skills Standardised | Document Intelligence (CV & Job Ad Analysis) | PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. |
| EV-027 | Profile Prefilled From CV | Job Seeker Profile | PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. |
| EV-029 | Job Seeker Profile Updated | Job Seeker Profile | PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. |
| EV-030 | Job Preferences Set | Job Seeker Profile | PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. |
| EV-034 | Profile Visibility Changed | Job Seeker Profile | PO-09: Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores.<br/>PO-47: Whenever a job seeker deactivates or deletes the account, or sets the profile to private, then withdraw the profile from matching, recommendations and candidate search. |
| EV-063 | Job Description Analysed | Document Intelligence (CV & Job Ad Analysis) | PO-10: Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. |
| EV-064 | Job Posting Published | Job Posting | PO-10: Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. |
| EV-065 | Job Posting Edited | Job Posting | PO-10: Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. |
| EV-067 | Job Posting Visibility Changed | Job Posting | Update `JobVector.visibility`. A private posting leaves every `RankedJobList`; a targeted one stays only in the lists of its target group (HS-12). |
| EV-068 | Job Posting Paused | Job Posting | Mark the `JobVector` not matchable. Remove the posting from every `RankedJobList` and freeze its `CandidateShortlist`. |
| EV-069 | Job Posting Expired | Job Posting | As for EV-068. The posting's scores are kept until it is renewed or archived (HS-11). |
| EV-070 | Job Posting Renewed | Job Posting | PO-10: Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. |
| EV-071 | Job Posting Archived | Job Posting | Mark the `JobVector` not matchable, delete its scores and archive its `CandidateShortlist`. |
| EV-078 | Imported Job Posting Published | Job Posting | PO-10: Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. |
| EV-121 | Job Posting Taken Down by Moderation | Job Posting | As for EV-068. The posting leaves every list at once. |
| EV-143 | Account Deactivation Requested | Job Seeker Profile | PO-47: Whenever a job seeker deactivates or deletes the account, or sets the profile to private, then withdraw the profile from matching, recommendations and candidate search. |
| EV-144 | Account Deletion Requested | Job Seeker Profile | PO-47: Whenever a job seeker deactivates or deletes the account, or sets the profile to private, then withdraw the profile from matching, recommendations and candidate search. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-09 | Whenever a job seeker's profile, preferences, standardised skills or visibility change, then recalculate that job seeker's match scores. | EV-021 Onboarding Level 2 Completed; EV-027 Profile Prefilled From CV; EV-029 Job Seeker Profile Updated; EV-030 Job Preferences Set; EV-025 CV Skills Standardised; EV-034 Profile Visibility Changed | Calculate Match Scores | EV-087 Match Scores Calculated | Assumption: event-driven recalculation; the SRS does not state when scoring runs (hotspot). |
| PO-10 | Whenever a job posting is published, edited, renewed or re-analysed, then recalculate match scores for that posting. | EV-064 Job Posting Published; EV-078 Imported Job Posting Published; EV-065 Job Posting Edited; EV-070 Job Posting Renewed; EV-063 Job Description Analysed | Calculate Match Scores | EV-087 Match Scores Calculated | Assumption: event-driven recalculation (hotspot). |
| PO-11 | Whenever match scores are calculated, then rank jobs for each job seeker (only those above the minimum match threshold) and rank candidates for each posting. | EV-087 Match Scores Calculated | Rank Jobs by Match Percentage; Rank Candidates | EV-088 Jobs Ranked for Job Seeker; EV-089 Candidates Ranked for Job Posting | SRS |
| PO-12 | Whenever candidates are ranked for a job posting, then generate its top-N shortlist (e.g. top 100). | EV-089 Candidates Ranked for Job Posting | Generate Top-N Shortlist | EV-090 Candidate Shortlist Generated | SRS |
| PO-47 | Whenever a job seeker deactivates or deletes the account, or sets the profile to private, then withdraw the profile from matching, recommendations and candidate search. | EV-143 Account Deactivation Requested; EV-144 Account Deletion Requested; EV-034 Profile Visibility Changed | Withdraw Job Seeker From Matching | (no new event; updates a read model or state) | Assumption: the SRS states privacy must be respected, not the mechanism. |
| PO-48 | Whenever the matching weights or the minimum threshold change, then recalculate and re-rank matches. | EV-006 Matching Factor Weights Configured; EV-007 Minimum Match Threshold Adjusted | Calculate Match Scores | EV-087 Match Scores Calculated | Assumption: configuration changes apply to existing matches (hotspot). |

**End-to-end flows this context takes part in.**

- **FL-01 Job seeker onboarding to first match**: steps 14 (Match Scores Calculated), 15 (Jobs Ranked for Job Seeker).
- **FL-03 Employer job posting to shortlist**: steps 5 (Match Scores Calculated), 6 (Candidates Ranked for Job Posting), 7 (Candidate Shortlist Generated).
- **FL-04 Partner onboarding and job push**: steps 13 (Match Scores Calculated), 14 (Jobs Ranked for Job Seeker).
- **FL-12 Matching quality monitoring**: steps 1 (Match Scores Calculated).

## 5. API design

**REST endpoints.** Base path `/api/v1/matching`. Each endpoint below is a separate list item.

- **`GET /job-seekers/{jobSeekerId}/ranked-jobs`**
  - Request: `cursor`, `limit`.
  - Response: `[{ jobPostingId, matchPercentage, rank }]` and `thresholdApplied`.
  - Role: `JobSeeker` (own ID only); `System`.
  - Story: US-088.
- **`GET /job-postings/{jobPostingId}/ranked-candidates`**
  - Request: `cursor`, `limit`.
  - Response: `[{ jobSeekerId, matchPercentage, rank, factorScores }]` (matchable job seekers only).
  - Role: `Employer` (owner of the posting); `System`.
  - Story: US-089.
- **`GET /job-postings/{jobPostingId}/shortlist`**
  - Response: `{ size, generatedAt, entries: [{ jobSeekerId, matchPercentage, rank }] }`.
  - Role: `Employer` (owner); `Administrator`.
  - Story: US-085.
- **`GET /match-scores?jobSeekerId=&jobPostingId=`**
  - Response: `{ matchPercentage, factorScores: [{ factor, value, weight }], configurationVersion, calculatedAt }`. Computed on demand when missing (NFR-03).
  - Role: `JobSeeker` (self); `Employer` (owner of the posting); `System`.
  - Story: US-084.
- **`GET /configuration`**
  - Response: `{ factorWeights, minimumMatchThreshold, shortlistSize, version }`.
  - Role: `Administrator`.
  - Stories: US-087, US-090.
- **`PUT /configuration/factor-weights`**
  - Request: `{ weights: { skillOverlap, educationMatch, trainingMatch, locationMatch, experienceRange, salaryExpectationRange } }` with `If-Match`.
  - Response: `200` with the new configuration, or `422` if the weights do not sum to 1.
  - Role: `Administrator`.
  - Story: US-090.
- **`PUT /configuration/minimum-match-threshold`**
  - Request: `{ thresholdPercentage }` with `If-Match`.
  - Response: `200`, or `422` if out of range.
  - Role: `Administrator`.
  - Story: US-087.
- **`POST /recalculations`**
  - Request: `{ scope: all | jobSeeker | jobPosting, id? }`.
  - Response: `202` with a calculation ID (operations use; **Assumption**).
  - Role: `Administrator`; `System`.
  - Story: US-084.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-087 Match Scores Calculated | `matching.MatchScoresCalculated.v1` | System Performance Monitoring | `calculationId`, `trigger` (JobSeekerChanged / JobPostingChanged / ConfigurationChanged), `jobSeekerId?`, `jobPostingId?`, `configurationVersion`, `pairsScored`, `pairsAboveThreshold`, `averageMatchPercentage`, `durationMilliseconds` |
| EV-088 Jobs Ranked for Job Seeker | `matching.JobsRankedForJobSeeker.v1` | Recommendation, Job Search & Discovery | `jobSeekerId`, `rankedJobListVersion`, `thresholdApplied`, `entries[]` (`jobPostingId`, `matchPercentage`, `rank`; top 100) |
| EV-089 Candidates Ranked for Job Posting | `matching.CandidatesRankedForJobPosting.v1` | Recommendation, Employer Account & Company Profile | `jobPostingId`, `employerId?` (absent for partner jobs without a platform employer), `rankingVersion`, `entries[]` (`jobSeekerId`, `matchPercentage`, `rank`, `factorScores{}`, `missingSkillCodes[]`; top 500) |
| EV-090 Candidate Shortlist Generated | `matching.CandidateShortlistGenerated.v1` | Employer Account & Company Profile, Notification | `jobPostingId`, `employerId?`, `shortlistSize`, `entries[]` (`jobSeekerId`, `matchPercentage`, `rank`), `generatedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-021 Onboarding Level 2 Completed | `job-seeker-profile.OnboardingLevel2Completed.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `educationEntryIds[]`, `certificateIds[]`, `completionPercentage` |
| EV-025 CV Skills Standardised | `document-intelligence.CVSkillsStandardised.v1` | Document Intelligence (CV & Job Ad Analysis) | `resumeId`, `jobSeekerId`, `parsedResumeVersion`, `skills[]` (`skillCode`, `confidence`, `primary`), `unmappedCount`, `taxonomyVersion` |
| EV-027 Profile Prefilled From CV | `job-seeker-profile.ProfilePrefilledFromCV.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `resumeId`, `sectionsPrefilled[]` |
| EV-029 Job Seeker Profile Updated | `job-seeker-profile.JobSeekerProfileUpdated.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `sectionsChanged[]`, `completionPercentage` |
| EV-030 Job Preferences Set | `job-seeker-profile.JobPreferencesSet.v1` | Job Seeker Profile | `jobSeekerId`, `profileVersion`, `changedFields[]` (values are read through the matching-profile query) |
| EV-034 Profile Visibility Changed | `job-seeker-profile.ProfileVisibilityChanged.v1` | Job Seeker Profile | `jobSeekerId`, `visibility` (Public / Private), `publicLinkActive`, `changedAt` |
| EV-063 Job Description Analysed | `document-intelligence.JobDescriptionAnalysed.v1` | Document Intelligence (CV & Job Ad Analysis) | `jobPostingId`, `postingVersion`, `requiredSkills[]` (`skillCode`, `confidence`), `experienceRange` (`minMonths`, `maxMonths`), `experienceLevel`, `jobCategoryCode`, `occupationCode`, `educationLevelCode`, `languageCodes[]`, `taxonomyVersion`, `modelVersion` |
| EV-064 Job Posting Published | `job-posting.JobPostingPublished.v1` | Job Posting | `jobPostingId`, `employerId?`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `employerVerified`, `publishedAt` |
| EV-065 Job Posting Edited | `job-posting.JobPostingEdited.v1` | Job Posting | `jobPostingId`, `version`, `changedFields[]`, `editedBy` (Employer / Partner / Administrator) |
| EV-067 Job Posting Visibility Changed | `job-posting.JobPostingVisibilityChanged.v1` | Job Posting | `jobPostingId`, `version`, `visibility`, `targetAudience?` |
| EV-068 Job Posting Paused | `job-posting.JobPostingPaused.v1` | Job Posting | `jobPostingId`, `version`, `pausedAt` |
| EV-069 Job Posting Expired | `job-posting.JobPostingExpired.v1` | Job Posting | `jobPostingId`, `version`, `reason` (DeadlineReached / ExpiryReached), `expiredAt` |
| EV-070 Job Posting Renewed | `job-posting.JobPostingRenewed.v1` | Job Posting | `jobPostingId`, `version`, `newDeadline`, `validThrough`, `renewedAt` |
| EV-071 Job Posting Archived | `job-posting.JobPostingArchived.v1` | Job Posting | `jobPostingId`, `version`, `reason` (Employer / PartnerWithdrawn / Administrator), `archivedAt` |
| EV-078 Imported Job Posting Published | `job-posting.ImportedJobPostingPublished.v1` | Job Posting | `jobPostingId`, `partnerSiteId`, `partnerJobId`, `version`, `title{ar,en}`, `visibility`, `applicationDeadline`, `publishedAt` |
| EV-121 Job Posting Taken Down by Moderation | `job-posting.JobPostingTakenDownByModeration.v1` | Job Posting | `jobPostingId`, `version`, `moderationDecisionId`, `action` (Suspended / Removed), `takenDownAt` |
| EV-143 Account Deactivation Requested | `job-seeker-profile.AccountDeactivationRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt` |
| EV-144 Account Deletion Requested | `job-seeker-profile.AccountDeletionRequested.v1` | Job Seeker Profile | `jobSeekerId`, `userAccountId`, `requestedAt`, `erasureDueAt` |

## 6. Data model

Schema `matching`. Matching owns all of these tables. Job seeker and posting data is a projection, refreshed from events and from the owners' query APIs. It is never the source of truth.

| Table | Key fields | Notes |
|---|---|---|
| `matching_configuration` | `id`, `version`, `factor_weights` (json), `minimum_match_threshold`, `shortlist_size`, `changed_by`, `changed_at` | One current row, plus `matching_configuration_history` with every version. |
| `job_seeker_vector` | `job_seeker_id` (PK), `skill_codes[]`, `education_level_code`, `training_codes[]`, `location_code`, `preferred_location_codes[]`, `work_arrangements[]`, `experience_months`, `salary_expectation_min`, `salary_expectation_max`, `currency`, `embedding vector(1024)`, `matchable`, `source_version`, `updated_at` | HNSW index on `embedding`. |
| `job_vector` | `job_posting_id` (PK), `employer_id?`, `required_skill_codes[]`, `primary_skill_codes[]`, `education_level_code`, `training_codes[]`, `location_code`, `work_format`, `experience_min_months`, `experience_max_months`, `salary_min`, `salary_max`, `currency`, `visibility`, `target_group?`, `status`, `embedding vector(1024)`, `matchable`, `source_version` | HNSW index on `embedding`. |
| `match_score` | (`job_posting_id`, `job_seeker_id`) PK, `percentage`, `factor_scores` (json), `configuration_version`, `seeker_source_version`, `job_source_version`, `calculated_at` | Hash-partitioned by `job_posting_id`. Rows below a floor (e.g. 20%) are not stored. |
| `ranked_job_list` / `ranked_job_entry` | `job_seeker_id`, `version` / `job_seeker_id`, `rank`, `job_posting_id`, `percentage` | Rebuilt whenever the list is re-ranked. |
| `candidate_shortlist` / `candidate_entry` | `job_posting_id`, `version`, `shortlist_size`, `generated_at` / `job_posting_id`, `rank`, `job_seeker_id`, `percentage`, `in_shortlist` | |
| `calculation_run` | `id`, `trigger`, `scope_id`, `pairs_scored`, `duration_ms`, `started_at`, `finished_at` | Source of EV-087 and of the monitoring metrics. |
| `outbox_message`, `inbox_message` | standard (README 3.5) | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Job Seeker Profile | Customer / Supplier | Context Map #5 | Job seeker profile and preferences (job seeker vector). Events: EV-021 Onboarding Level 2 Completed, EV-027 Profile Prefilled From CV, EV-029 Job Seeker Profile Updated, EV-030 Job Preferences Set, EV-034 Profile Visibility Changed, EV-143 Account Deactivation Requested, EV-144 Account Deletion Requested | Matching **conforms** to a published "job seeker matching profile" contract. It is a query endpoint in Job Seeker Profile returning the standardised skills, education, training, location, experience, salary expectation, preferences and matchability. The profile's events (EV-021, EV-027, EV-029, EV-030, EV-034, EV-143, EV-144) tell Matching *when* to re-read it. The events carry only IDs, so personal data stays with its owner. |
| Downstream (consumer) | Job Posting | Customer / Supplier | Context Map #6 | Active job postings and requirements (job vector). Events: EV-064 Job Posting Published, EV-065 Job Posting Edited, EV-067 Job Posting Visibility Changed, EV-068 Job Posting Paused, EV-069 Job Posting Expired, EV-070 Job Posting Renewed, EV-071 Job Posting Archived, EV-078 Imported Job Posting Published, EV-121 Job Posting Taken Down by Moderation | Same pattern. Job Posting events signal a change; Matching reads the posting's requirements through Job Posting's matching-profile query and updates `JobVector`. Status events (paused, expired, archived, taken down) only flip `matchable` and need no read. |
| Downstream (consumer) | Document Intelligence (CV & Job Ad Analysis) | Customer / Supplier | Context Map #7 | Standardised skills and job description attributes. Events: EV-025 CV Skills Standardised, EV-063 Job Description Analysed | EV-025 carries the standardised skill codes and EV-063 the job's key attributes (skills, experience level, category). Matching takes them straight into the vectors. Both contexts code against the Skills & Occupation Taxonomy's Published Language, so no translation is needed. |
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. The API validates the access token and reads the roles; ownership checks (employer owns posting, job seeker is self) are done in the query handlers. |
| Upstream (supplier) | Recommendation | Customer / Supplier | Context Map #8 | Match scores and ranked lists. Events: EV-088 Jobs Ranked for Job Seeker, EV-089 Candidates Ranked for Job Posting | Customer / Supplier. Matching publishes EV-088 and EV-089 with the ranked entries. Recommendation adds behaviour and preferences and never recalculates scores. A breaking change to the ranked-list payload needs Recommendation's agreement (they are the customer). |
| Upstream (supplier) | System Performance Monitoring | Domain events | Context Map #24 | Matching accuracy, precision and recall metrics (FR-129). Events: EV-087 Match Scores Calculated | Matching publishes EV-087 with the counts and timings of each run. Monitoring derives throughput and latency, and later accuracy, precision and recall once outcome data exists (HS-22, HS-01). |
| Upstream (supplier) | Employer Account & Company Profile | Domain events | Proposed in Event Storming section 6 | Events: EV-089 Candidates Ranked for Job Posting, EV-090 Candidate Shortlist Generated | Proposed flow. The employer dashboard's read model counts matched job seekers per posting and shows the shortlist from EV-089 and EV-090. It is a pure consumer; no call back into Matching. |
| Upstream (supplier) | Job Search & Discovery | Domain events | Proposed in Event Storming section 6 | Events: EV-088 Jobs Ranked for Job Seeker | Proposed flow. Search keeps the job seeker's ranked list (EV-088) as a ranking signal for "skills-matching ranking" (FR-63), combined with text relevance at query time. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-090 Candidate Shortlist Generated | EV-090 reaches Notification (PO-16), which tells the employer that a new shortlist is ready. Notification renders the message from its own template; Matching sends no text. |

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Single-match latency | NFR-03 (< 5 s) | Precomputed scores are read in milliseconds. An on-demand score for one pair is computed inline: two vector reads plus six factor calculations. |
| Batch latency | NFR-04 (≤ 2 min standard batch) | Retrieval-then-score with K = 500. The work is split into pages processed in parallel by the AI service instances. A posting's full re-score is one batch. |
| Scale | NFR-16, NFR-18 to NFR-21 | Not every pair is scored. ANN indexes are sub-linear. Score partitions by posting. Horizontal scaling of the AI services. |
| Resource use | NFR-11, NFR-12 | Scoring runs at a lower queue priority than user-facing work. Recalculations are rate-limited. |
| Availability | NFR-55, NFR-58 | When Matching is down, consumers keep the last ranked lists they received. The catch-up job re-scores anything missed. |
| Privacy | FR-94, NFR-39, NFR-42 | Private or withdrawn job seekers are excluded at retrieval time (PO-47). Events carry IDs and scores only. Automated profiling needs a DPIA (NFR-42) before go-live. |
| Fairness and culture | NFR-155, NFR-158 | Gender is **not** a scoring factor (it is not in FR-71). Whether a posting's gender field (FR-55) may filter candidates is a new open question below. Factor scores are stored so every score can be explained. |
| Arabic and English | FR-73, FR-81, NFR-85 | Skills are compared as taxonomy codes, so the language does not matter. The embeddings are multilingual, so an Arabic CV and an English posting compare correctly. |
| Configurability | NFR-103 | Weights, threshold, N and K are configuration, changed through the API without a code change. |
| Audit | FR-41, NFR-38 | Every configuration version is kept with who changed it and when. The administrator's action is also audited by Administration & Moderation through the admin UI flow. |

## 9. Build, buy or adopt

**Build in-house** (Core domain). Only commodity parts are adopted:

- The vector index: pgvector.
- A pre-trained multilingual embedding model, run locally.
- Standard numeric libraries.

The scoring rules, weights, thresholds and ranking are the platform's differentiator. MoL/PEF must be able to explain and tune them, so they stay in readable domain code, not in a vendor black box. The algorithm choice is still open (SRS Appendix B (4)). This design isolates it behind `MatchScoringService` and the `FactorCalculator`s, so it can be swapped or learned later.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-07 | When does matching run: on every profile or posting change, in a nightly batch, or on demand? Do new weights (FR-78) and thresholds (FR-75) re-score existing matches? | FR-70, FR-71, FR-75, FR-78 | Drives load on the AI engine, the freshness of recommendations and shortlists, and whether Match Scores Calculated is a frequent or a batch event. |
| HS-08 | How do the admin minimum match threshold (FR-75) and the employer minimum qualification threshold (FR-92) combine? | FR-75, FR-92 | Two thresholds owned by different contexts filter the same candidates; the order and the winner must be explicit. |
| HS-09 | 'Shortlist' means three things: the system top-100 (FR-72), the employer's own shortlist (FR-20) and the talent pool 'add to shortlist' (FR-96). | FR-20, FR-72, FR-96 | A ubiquitous-language conflict across Matching, Employer Account and Recommendation. Each needs its own name or one owner. |
| HS-12 | What is a 'targeted' job posting (FR-57)? Targeted at whom, and who decides? | FR-57 | Targeting changes who Matching and Search may show the job to; the rule is unspecified. |
| HS-17 | Who is the employer behind a partner job? Can partner jobs get the Verified badge, reverse matches and shortlists when the employer is not on the platform? | FR-30, FR-72, FR-77 | Two-way matching (FR-77) and shortlists (FR-72) assume an employer who can see them. |
| HS-18 | Does a 'private' profile (FR-10) take the job seeker out of matching and candidate recommendations, or only out of public view? How does it combine with the public URL (FR-11)? | FR-10, FR-11, FR-94 | FR-94 requires recommendations to respect privacy but does not define what private means for employers. |
| HS-22 | Where does 'user satisfaction' for matching (FR-129) come from? No feedback-on-match event exists in the SRS. | FR-129 | Matching accuracy, precision and recall need ground truth (a hire, an application, a rating) that the SRS does not capture. |

**New questions from this design.**

1. **Gender filter.** FR-55 lets an employer set a gender on a posting. May Matching use it as a hard filter? This touches NFR-158 (gender sensitivity) and NFR-118 (Palestinian labour law). The design assumes not.
2. **Salary currency.** Salaries in Palestine are quoted in several currencies (ILS, USD, JOD). Which currency and which exchange rate does the salary factor normalise to, and who maintains the rate (Skills & Occupation Taxonomy reference values)?
3. **Retrieval depth K.** The value of K (500) trades recall against the NFR-04 budget. MoL/PEF should accept that a pair outside the top K gets no score at all.
4. **Re-score scope on configuration change (PO-48).** Should it re-score everything at once (hours at year-3 volumes) or lazily as lists are read? The design does a background re-score and keeps serving the old lists meanwhile.
