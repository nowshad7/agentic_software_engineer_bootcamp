# Technical Design: Labour Market Analytics

| Field | Value |
|---|---|
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence (Supporting) |
| SRS | section 3.5.2 (and 3.1.4 FR-46); FR-46, FR-120 to FR-127 |
| Key aggregates / entities (Context Map) | LabourMarketMetric, SkillDemandTrend, SalaryRangeAnalysis, PeriodicMarketReport |
| User stories | 9 (2 Must = SRS SHALL, Phase 1; 7 Should = SRS SHOULD, Phase 2) |
| Domain events owned | 5 (2 integration events) |
| Events consumed from other contexts | 2 |
| Module / message prefix | `labour-market-analytics` |

_Sources: Annex A SRS (Sections 3 to 6), `01_Context_Map/Bounded Contexts.md`, `03_Event_Storming/Event Storming.xlsx`, `02_User_Stories/Labour Market Analytics/`. Conventions shared by every context are in [the Technical Design README](../README.md). Anything not stated in those sources is marked **Assumption**._

## 1. Purpose and scope

**Responsibility.** Labour Market Analytics turns platform data into labour market insight for MoL, PEF and government stakeholders:

- employment statistics and key metrics: posting trends, application and hiring rates, time-to-fill (FR-120, FR-121);
- industry demand and supply (FR-122);
- skill demand trends and skill gaps (FR-123);
- geographic distribution (FR-124) and salary ranges (FR-125);
- employment outcomes (FR-126) and periodic reports (FR-127);
- the administrators' downloadable statistics reports (FR-46).

**Domain and type.** It belongs to Labour Market Intelligence, a **Supporting** domain, built in-house.

- The insight is MoL-specific.
- The BI tooling to present it is adopted through Report Builder.
- Apart from FR-46 (Must), all its stories are SHOULD, so they are **Phase 2**.

**In scope (user stories).**

| ID | Story | Actor | Priority | SRS |
|---|---|---|---|---|
| [US-053](../../02_User_Stories/Labour%20Market%20Analytics/US-053%20Download%20Job%20Posting%20Reports%20by%20Sector%2C%20Region%20or%20Industry.md) | Download Job Posting Reports by Sector, Region or Industry | MoL / PEF Administrator | Must | FR-46 |
| [US-054](../../02_User_Stories/Labour%20Market%20Analytics/US-054%20Download%20Registration%2C%20Search%2C%20Interaction%20and%20System%20Reports.md) | Download Registration, Search, Interaction and System Reports | MoL / PEF Administrator | Must | FR-46 |
| [US-125](../../02_User_Stories/Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md) | Employment Statistics and Key Metrics | Government Official | Should | FR-120, FR-121 |
| [US-126](../../02_User_Stories/Labour%20Market%20Analytics/US-126%20Industry%20Demand%20and%20Supply%20Analytics.md) | Industry Demand and Supply Analytics | Government Official | Should | FR-122 |
| [US-127](../../02_User_Stories/Labour%20Market%20Analytics/US-127%20Skill%20Demand%20Trends%20and%20Skill%20Gaps.md) | Skill Demand Trends and Skill Gaps | Government Official | Should | FR-123 |
| [US-128](../../02_User_Stories/Labour%20Market%20Analytics/US-128%20Geographic%20Distribution%20of%20Jobs%20and%20Candidates.md) | Geographic Distribution of Jobs and Candidates | Government Official | Should | FR-124 |
| [US-129](../../02_User_Stories/Labour%20Market%20Analytics/US-129%20Salary%20Range%20Analytics.md) | Salary Range Analytics | Government Official | Should | FR-125 |
| [US-130](../../02_User_Stories/Labour%20Market%20Analytics/US-130%20Employment%20Outcomes%20and%20Career%20Progression.md) | Employment Outcomes and Career Progression | Government Official | Should | FR-126 |
| [US-131](../../02_User_Stories/Labour%20Market%20Analytics/US-131%20Periodic%20Labour%20Market%20Reports.md) | Periodic Labour Market Reports | Government Official | Should | FR-127 |

**Out of scope.**
- *Recording raw activity.* That is Activity Tracking.
- *The generic report builder, scheduling, export and Power BI connection.* That is Report Builder. This context supplies the curated datasets and the periodic reports.
- *System health metrics.* That is System Performance Monitoring. FR-46's "overall system metrics" are business counts (registrations, postings, interactions), not technical telemetry. **Assumption.**
- *Applications and hires.* Application rate, hiring rate and time-to-fill (FR-121) and employment outcomes (FR-126) need data no context produces yet (HS-01). The design reserves their facts and ports.

## 2. Clean Architecture layers

```mermaid
flowchart TB
  subgraph InterfaceLayer["Interface layer"]
    InterfaceItems["LabourMarketController (REST: metrics, trends, salary, geography, outcomes)<br/>StatisticsReportController (REST downloads)<br/>DatasetController (REST, for Report Builder)<br/>AnalyticsEventConsumer (activity recorded, job status change recorded)<br/>ReportingPeriodScheduler"]
  end
  subgraph ApplicationLayer["Application layer"]
    ApplicationItems["ComputeLabourMarketMetricsHandler<br/>AnalyseSkillDemandTrendsHandler<br/>RecordEmploymentOutcomeHandler<br/>GeneratePeriodicLabourMarketReportHandler<br/>DownloadStatisticsReportHandler<br/>Fact projection handlers<br/>Query handlers<br/>Ports: SupplySnapshotPort, PostingSnapshotPort, OutcomeDataPort, ReportRenderingPort, EventPublisher"]
  end
  subgraph DomainLayer["Domain layer"]
    DomainItems["LabourMarketMetric<br/>SkillDemandTrend<br/>SalaryRangeAnalysis<br/>PeriodicMarketReport<br/>ReportingPeriod<br/>DisclosureControlPolicy<br/>Repository interfaces"]
  end
  subgraph InfrastructureLayer["Infrastructure layer"]
    InfrastructureItems["Analytical star schema (PostgreSQL)<br/>Read replica for BI<br/>Job Seeker Profile and Job Posting aggregate-export clients<br/>Outcome data import (file or Government Data Gateway)<br/>PDF and Excel renderer<br/>Outbox and inbox"]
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
| Aggregate | `LabourMarketMetric` | One computed metric for a period and a set of dimensions, for example "postings published, ICT sector, Hebron governorate, October 2026". Holds the value, the method version and the disclosure flag. Covers FR-120 to FR-122, FR-124 and FR-126 (outcomes). |
| Aggregate | `SkillDemandTrend` | Per skill and period: demand (postings requiring it), supply (job seekers holding it), growth, and the gap ratio. Emerging, unmapped terms are included (FR-123). |
| Aggregate | `SalaryRangeAnalysis` | Per industry, occupation and location, for a period: percentiles of the posted salary ranges and of job seekers' expectations (FR-125). |
| Aggregate | `PeriodicMarketReport` | A generated report for one period and audience: its sections, its files (PDF and Excel) and its status (FR-127). |
| Value objects | `ReportingPeriod` (Month / Quarter / Year), `DimensionSet` (sector, industry, occupation, location, education, gender, age band), `MetricType`, `MethodVersion` | |
| Domain service | `DisclosureControlPolicy` | Suppresses or rounds cells below a minimum count, so that no person can be identified from published statistics (NFR-36). **Assumption**: threshold 5. |
| Domain events | EV-126, EV-127, EV-128, EV-129, EV-130 | |
| Repository interfaces | `LabourMarketMetricRepository`, `SkillDemandTrendRepository`, `SalaryRangeAnalysisRepository`, `PeriodicMarketReportRepository`, `FactRepository` | |

### Application layer

| Use case (handler) | Kind | Event Storming command | Stories | Emits |
|---|---|---|---|---|
| `ComputeLabourMarketMetricsHandler` | Command (from PO-40, each reporting period; daily for the dashboards) | Compute Labour Market Metrics | US-125, US-126, US-128, US-129 | EV-126 Labour Market Metrics Computed |
| `AnalyseSkillDemandTrendsHandler` | Command (from PO-40) | Analyse Skill Demand Trends | US-127 | EV-127 Skill Gap Identified |
| `RecordEmploymentOutcomeHandler` | Command (outcome data import "where data is available") | Record Employment Outcome | US-130 | EV-128 Employment Outcome Recorded |
| `GeneratePeriodicLabourMarketReportHandler` | Command (from PO-41) | Generate Periodic Labour Market Report | US-131 | EV-129 Periodic Labour Market Report Generated |
| `DownloadStatisticsReportHandler` | Query that records an event | Download Statistics Report | US-053, US-054 | EV-130 Statistics Report Downloaded |
| `ProjectPostingFactHandler`, `ProjectActivityFactHandler` | Event projections (EV-072, EV-124) | - | US-125, US-126, US-128 | none |
| `GetMetricsQueryHandler`, `GetSkillDemandQueryHandler`, `GetSalaryRangesQueryHandler`, `GetEmploymentOutcomesQueryHandler`, `ListPeriodicReportsQueryHandler`, `GetDatasetQueryHandler` | Queries | - | US-125 to US-131 | - |

**Ports (driven).**

| Port | Purpose | Adapter |
|---|---|---|
| `SupplySnapshotPort` | Aggregated, de-identified counts of job seekers by skill, education, location, gender and age band, for supply-side statistics (FR-122 to FR-124) | Job Seeker Profile statistics export query. **New flow**, see section 7. |
| `PostingSnapshotPort` | Required skills and salary ranges of the postings in a period (FR-123, FR-125) | Job Posting aggregate export query. **New flow.** |
| `OutcomeDataPort` | Employment outcomes from MoL and PEF (FR-126) | A file import, or Government Data Gateway (open question) |
| `ReportRenderingPort` | Renders periodic reports to PDF and Excel | Report renderer (shared library) |
| `EventPublisher` | Integration events | Outbox |

### Infrastructure layer

**Analytical schema.** A star schema in the `labour_market_analytics` schema:

- **Facts:** posting status changes, activity, supply snapshots, outcomes.
- **Dimensions:** date, sector or industry, occupation, location, education, skill, gender, age band.

**Reporting replica.** A read replica serves BI queries from Report Builder and Power BI, so heavy reports never load the transactional database (NFR-11).

### Interface layer

- REST under `/api/v1/labour-market`.
- Event consumers.
- The reporting-period scheduler (PO-40, PO-41).

## 3. Domain model

**Aggregates and invariants.**

- **Metrics**
  - A metric is immutable once its period is closed. A recomputation creates a new method version, and the old figures stay reproducible.
  - Every published figure has passed `DisclosureControlPolicy`.
  - Figures are computed only from facts within the period, using the dimension codes of the Skills & Occupation Taxonomy version in force.
- **Periodic reports**
  - A periodic report is generated only after the period's metrics are complete (PO-41).
  - Its files are immutable after generation.
- **Statistics without the data**
  - Hiring rate, time-to-fill and outcome metrics show "not available" until their source exists (HS-01). They are never estimated silently.

```mermaid
classDiagram
  class LabourMarketMetric {
    <<AggregateRoot>>
    +MetricType type
    +ReportingPeriod period
    +DimensionSet dimensions
    +decimal value
    +bool suppressed
    +MethodVersion methodVersion
  }
  class SkillDemandTrend {
    <<AggregateRoot>>
    +SkillCode skill
    +String emergingTerm
    +ReportingPeriod period
    +int demand
    +int supply
    +decimal growthRate
    +decimal gapRatio
    +isGap() bool
  }
  class SalaryRangeAnalysis {
    <<AggregateRoot>>
    +ReportingPeriod period
    +IndustryCode industry
    +OccupationCode occupation
    +LocationCode location
    +SalaryPercentiles postedSalaries
    +SalaryPercentiles expectedSalaries
  }
  class PeriodicMarketReport {
    <<AggregateRoot>>
    +ReportId id
    +ReportingPeriod period
    +String audience
    +ReportStatus status
    +List~ReportFile~ files
    +generate(List~LabourMarketMetric~ metrics)
  }
  class DisclosureControlPolicy {
    <<DomainService>>
    +int minimumCellCount
    +apply(LabourMarketMetric metric) LabourMarketMetric
  }
  PeriodicMarketReport ..> LabourMarketMetric : summarises
  PeriodicMarketReport ..> SkillDemandTrend : summarises
  PeriodicMarketReport ..> SalaryRangeAnalysis : summarises
  DisclosureControlPolicy ..> LabourMarketMetric
```

**Metric catalogue** (initial; **Assumption** to be validated with MoL/PEF).

| Metric | SRS | Source facts |
|---|---|---|
| Postings published, active, expired, by sector, industry, region, contract type | FR-46, FR-120, FR-121, FR-124 | EV-072 |
| Registrations of job seekers and employers | FR-46 | EV-124 (Registration) |
| Top searches by job seekers and employers | FR-46 | EV-124 (JobSearch, CandidateSearch) |
| Interactions with job offers (views, interest) | FR-46, FR-116 | EV-124 (JobViewed, InterestAdded) |
| Demand vs supply by industry and occupation | FR-122 | Posting and supply snapshots |
| Skill demand growth and gap ratio | FR-123 | Posting skills and supply snapshots |
| Geographic distribution of jobs and candidates | FR-124 | EV-072 and supply snapshots |
| Salary percentiles by industry, position and location | FR-125 | Posting snapshots, preferences in the supply snapshots |
| Application rate, hiring rate, time-to-fill | FR-121 | **Not available** (HS-01) |
| Employment outcomes and career progression | FR-126 | EV-128 (imported outcomes) |

## 4. Commands, events and policies

**Commands and the events they produce (owned events).**

| ID | Domain event | Command | Actor / trigger | Aggregate | Integration event? Consumers | SRS | Pivotal |
|---|---|---|---|---|---|---|---|
| EV-126 | Labour Market Metrics Computed | Compute Labour Market Metrics | Time (scheduler) | LabourMarketMetric | N | FR-120, FR-121, FR-122, FR-124, FR-125 | N |
| EV-127 | Skill Gap Identified | Analyse Skill Demand Trends | Time (scheduler) | SkillDemandTrend | Y: Skills & Occupation Taxonomy | FR-123 | N |
| EV-128 | Employment Outcome Recorded | Record Employment Outcome | Government Databases (MoL, PEF, company registry, VAT) | LabourMarketMetric | N | FR-126 | N |
| EV-129 | Periodic Labour Market Report Generated | Generate Periodic Labour Market Report | Time (scheduler) | PeriodicMarketReport | Y: Notification, Report Builder | FR-127 | N |
| EV-130 | Statistics Report Downloaded | Download Statistics Report | MoL/PEF Administrator | None (query, no state change) | N | FR-46 | N |

Basis noted in the Event Storming for these events:

- EV-127 Skill Gap Identified: SRS + assumption: Taxonomy administrators use emerging skills to extend the skills list.
- EV-128 Employment Outcome Recorded: SRS ('where data is available') + assumption: outcome data comes from MoL/PEF systems; no hiring event exists in the SRS (hotspot).

**Events consumed from other contexts.**

| ID | Event consumed | Published by | Reaction in this context |
|---|---|---|---|
| EV-072 | Job Status Change Recorded | Job Posting | PO-40: Every reporting period, compute labour market metrics and skill demand trends from activity and posting data. |
| EV-124 | User Activity Recorded | Activity Tracking | PO-40: Every reporting period, compute labour market metrics and skill demand trends from activity and posting data. |

**Policies owned by this context.**

| ID | Policy | Triggered by | Command issued | Resulting events | Basis |
|---|---|---|---|---|---|
| PO-40 | Every reporting period, compute labour market metrics and skill demand trends from activity and posting data. | Time: reporting period; EV-124 User Activity Recorded; EV-072 Job Status Change Recorded | Compute Labour Market Metrics; Analyse Skill Demand Trends | EV-126 Labour Market Metrics Computed; EV-127 Skill Gap Identified | SRS |
| PO-41 | Every reporting period, generate the labour market report for government stakeholders. | EV-126 Labour Market Metrics Computed | Generate Periodic Labour Market Report | EV-129 Periodic Labour Market Report Generated | SRS |

**End-to-end flows this context takes part in.**

- **FL-09 Activity to labour market report**: steps 2 (Labour Market Metrics Computed), 3 (Skill Gap Identified), 4 (Periodic Labour Market Report Generated).

## 5. API design

**REST endpoints.** Base path `/api/v1/labour-market`. Each endpoint below is a separate list item.

- **`GET /metrics`**
  - Request: `type`, `from`, `to`, `period`, `groupBy` (sector, industry, region, occupation, education, gender, ageBand).
  - Response: `[{ bucket, value, suppressed }]`.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Stories: US-125, US-126, US-128.
- **`GET /skill-demand`**
  - Request: `from`, `to`, `top`.
  - Response: `{ inDemand[], emerging[], gaps[] }`.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-127.
- **`GET /salary-ranges`**
  - Request: `industry`, `occupation`, `location`, `period`.
  - Response: `{ posted: {p25, p50, p75}, expected: {p25, p50, p75}, currency }`.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-129.
- **`GET /employment-outcomes`**
  - Request: `period`, `groupBy`.
  - Response: outcome metrics, or `availability: "not available"`.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-130.
- **`POST /employment-outcomes/imports`**
  - Request: a CSV file from MoL or PEF (**Assumption**).
  - Response: `202 { importId }`.
  - Role: `Administrator`.
  - Story: US-130.
- **`GET /periodic-reports`**
  - Response: `[{ reportId, period, audience, generatedAt, files[] }]`.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-131.
- **`GET /periodic-reports/{reportId}/files/{format}`**
  - Response: a PDF or Excel file.
  - Role: `GovernmentOfficial`; `Administrator`.
  - Story: US-131.
- **`GET /statistics-reports/{reportType}`**
  - The report type is one of: postings-by-sector, postings-by-region, postings-by-industry, registrations, top-searches, interactions, system-metrics.
  - Request: `from`, `to`, `format` (csv, xlsx, pdf).
  - Response: the file. **Records EV-130.**
  - Role: `Administrator`.
  - Stories: US-053, US-054.
- **`GET /datasets/{datasetId}`**
  - Response: a curated, de-identified dataset for BI, paginated, or as an OData-style feed.
  - Role: `System` (Report Builder).
  - Stories: US-125, US-131.

**Integration events published.**

| Event | Message type | Consumers | Payload (`data`) fields |
|---|---|---|---|
| EV-127 Skill Gap Identified | `labour-market-analytics.SkillGapIdentified.v1` | Skills & Occupation Taxonomy | `period` (`start`, `end`), `gaps[]` (`skillCode`, `demand`, `supply`, `gapRatio`), `emergingTerms[]` (`term`, `language`, `demandCount`, `growthRate`), `methodVersion` |
| EV-129 Periodic Labour Market Report Generated | `labour-market-analytics.PeriodicLabourMarketReportGenerated.v1` | Notification, Report Builder | `reportId`, `period`, `reportType` (Monthly / Quarterly / Annual), `title{ar,en}`, `audience` (GovernmentStakeholders), `formats[]`, `generatedAt` |

**Integration events consumed.**

| Event | Message type | Publisher | Payload fields (defined in the publisher design) |
|---|---|---|---|
| EV-072 Job Status Change Recorded | `job-posting.JobStatusChangeRecorded.v1` | Job Posting | `jobPostingId`, `employerId?`, `partnerSiteId?`, `fromStatus`, `toStatus`, `changedByRole`, `reason`, `jobCategoryCode`, `industryCode`, `locationCode`, `contractType`, `changedAt` (codes let Labour Market Analytics compute trends by sector and region without reading postings) |
| EV-124 User Activity Recorded | `activity-tracking.UserActivityRecorded.v1` | Activity Tracking | `activityEventId`, `actorType`, `actorId?`, `activityType`, `subjectType`, `subjectId?`, `statisticsCodes{}` (sector, category, location, contract type where relevant), `sourceEventId`, `occurredAt` |

## 6. Data model

Schema `labour_market_analytics`. It holds facts derived from events and aggregate snapshots. It never stores profile data, and every person reference is pseudonymised.

| Table | Key fields | Notes |
|---|---|---|
| `fact_posting_status` | `job_posting_id`, `from_status`, `to_status`, `changed_at`, `date_key`, `industry_code`, `category_code`, `location_code`, `contract_type`, `partner_source` | From EV-072. |
| `fact_activity` | `activity_event_id`, `activity_type`, `actor_type`, `actor_key` (pseudonymised), `date_key`, `statistics_codes` (json) | From EV-124. Aggregated monthly. Detail rows are kept no longer than the activity retention. |
| `fact_supply_snapshot` | `snapshot_date`, `skill_code`, `education_level_code`, `location_code`, `gender`, `age_band`, `job_seeker_count` | From `SupplySnapshotPort`. Already aggregated. |
| `fact_posting_snapshot` | `snapshot_date`, `job_posting_id`, `skill_codes[]`, `salary_min`, `salary_max`, `currency`, `industry_code`, `occupation_code`, `location_code` | From `PostingSnapshotPort`. |
| `fact_employment_outcome` | `outcome_id`, `person_key` (pseudonymised), `outcome_type`, `occupation_code`, `industry_code`, `date_key`, `source` | From EV-128 imports. |
| `dim_date`, `dim_location`, `dim_industry`, `dim_occupation`, `dim_skill`, `dim_education` | code, labels (ar/en), hierarchy | Refreshed from the taxonomy. |
| `labour_market_metric` | `metric_type`, `period`, `dimension_key`, `value`, `suppressed`, `method_version`, `computed_at` | |
| `skill_demand_trend`, `salary_range_analysis` | `period`, keys, values | |
| `periodic_market_report` | `id`, `period`, `report_type`, `audience`, `status`, `files` (json object keys), `generated_at` | |
| `statistics_download` | `id`, `report_type`, `parameters` (json), `format`, `downloaded_by`, `downloaded_at` | Source of EV-130. |
| `outbox_message`, `inbox_message` | standard | |

## 7. Integration

| This context is | Counterpart | Pattern | Source | What flows | Implementation |
|---|---|---|---|---|---|
| Downstream (consumer) | Identity & Access | Open Host Service / Conformist | Context Map #16 | Authenticated user, roles and permissions | Conformist. Roles `GovernmentOfficial` and `Administrator`. Fine-grained report permissions follow FR-142. |
| Downstream (consumer) | Activity Tracking | Customer / Supplier | Context Map #19 | Activity events for statistics and the live MoL dashboard. Events: EV-124 User Activity Recorded | Customer / Supplier, with this context as the customer. EV-124 feeds `fact_activity`. Its statistics codes are agreed with Activity Tracking, so analytics never has to read profiles. |
| Downstream (consumer) | Job Posting | Domain events | Proposed in Event Storming section 6 | Events: EV-072 Job Status Change Recorded | Proposed flow. EV-072 Job Status Change Recorded feeds `fact_posting_status` with its codes. **New flow (proposal)**: a periodic aggregate export from Job Posting (`PostingSnapshotPort`) for required skills and salaries. |
| Upstream (supplier) | Report Builder | Customer / Supplier | Context Map #20 | Metrics and datasets for templates, schedules and Power BI. Events: EV-129 Periodic Labour Market Report Generated | Customer / Supplier, with this context as the supplier. It publishes curated, disclosure-controlled datasets (`GET /datasets/{id}` on the reporting replica) for templates, schedules and Power BI. EV-129 tells Report Builder that a periodic report is ready for its library. |
| Upstream (supplier) | Skills & Occupation Taxonomy | Domain events | Proposed in Event Storming section 6 | Events: EV-127 Skill Gap Identified | Proposed flow. EV-127 Skill Gap Identified sends emerging skill terms and gaps to the taxonomy curators' queue. |
| Upstream (supplier) | Notification | Domain events -> Open Host Service | Context Map #21 | Events: EV-129 Periodic Labour Market Report Generated | EV-129 triggers PO-16, which notifies the government stakeholders' distribution group that the periodic report is available. |

**New flow (proposal), not in the Context Map.** Job Seeker Profile → Labour Market Analytics: a periodic aggregated, de-identified supply snapshot through `SupplySnapshotPort`. Without it, FR-122 (supply), FR-123 (skill gaps) and FR-124 (geographic distribution of candidates) cannot be computed.

## 8. Non-functional concerns

| Concern | SRS | How this context meets it |
|---|---|---|
| Privacy | NFR-36, NFR-39, NFR-42 | Pseudonymised person keys. Aggregate snapshots from Job Seeker Profile. Small-cell suppression before anything is published or exported. |
| Performance | NFR-11, NFR-14 | A star schema with pre-aggregated metrics. BI reads from a replica. Batch computation off-peak (NFR-52). |
| Accuracy and reproducibility | NFR-121 | A method version on every metric. Closed periods are immutable. Recomputations are versioned. |
| Arabic and English | NFR-85, NFR-88, NFR-157 | Bilingual dimension labels. Locale-aware number and date formats in reports. Hijri dates on reports where MoL wants them. |
| Politics | NFR-160, NFR-162 | Geography follows the taxonomy's approved location list, covering all territories. |
| Export | FR-46, NFR-116 | CSV, Excel and PDF downloads, each recorded (EV-130). |

## 9. Build, buy or adopt

**Build the analytics logic in-house** (Supporting domain): the metric definitions, disclosure control and periodic report content are MoL-specific.

**Adopted:**

- the BI and visualisation layer: Power BI, through Report Builder;
- the database's analytical features;
- a reporting library for PDF and Excel.

## 10. Open questions

**Event Storming hotspots affecting this context.**

| ID | Hotspot | SRS | Why it matters |
|---|---|---|---|
| HS-01 | There is no 'apply for a job' requirement in Section 3, yet FR-116 tracks 'applications', FR-121 measures application rates, hiring rates and time-to-fill, and Section 4.1 lists a 'job search and application interface', a 'dashboard for tracking applications' and guests prompted to log in 'when they attempt to apply for a job'. Is applying (and recording a hire) in scope, and in which context? | FR-116, FR-121, FR-126; Section 4.1 (User Interfaces) | Without an Application Submitted or Candidate Hired event, application rate, hiring rate, time-to-fill (FR-121) and employment outcomes (FR-126) cannot be computed from platform data. A missing aggregate (Application) would need a new bounded context or a home in Job Posting. |

**New questions from this design.**

1. **Supply-side data.** Will MoL accept the new aggregated supply snapshot from Job Seeker Profile? It is needed for FR-122 to FR-124.
2. **Outcome data.** Where do employment outcomes come from (FR-126): MoL or PEF systems through Government Data Gateway, a periodic file, or a future Job Application context?
3. **Reporting cycle.** Which periodic reports, for which audiences, and when (FR-127)? Monthly, quarterly, or yearly?
4. **Disclosure rule.** Which minimum cell size and disclosure rules must published statistics follow? Is there a national statistical disclosure standard?
