# Bounded Contexts - AI-Driven Job Matching Platform

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3 (FR-01 to FR-174)._

**Domain** is the business problem area (subdomain). **Bounded Context** is the solution boundary where one model and one ubiquitous language apply. One domain can hold several bounded contexts.

Domain types: **Core** = build in-house, top investment. **Supporting** = build, simpler models acceptable. **Generic** = buy or adopt.

## Domains

| # | Domain | Type | Purpose | Bounded Contexts |
|---|---|---|---|---|
| 1 | AI Job Matching & Recommendation | Core | The reason the platform exists: two-way, vector-based matching of job seekers and jobs, and the AI that turns CVs and job ads into comparable data. Build in-house; top investment. | Matching, Recommendation, Document Intelligence (CV & Job Ad Analysis) |
| 2 | Job Seeker Profile | Supporting | Registration, multi-level onboarding and profile building for job seekers; feeds the job seeker side of matching. | Job Seeker Profile |
| 3 | Employer Management & Verification | Supporting | Employer registration, company profile and the trust process (automatic and manual verification, Verified badge). | Employer Account & Company Profile, Employer Verification |
| 4 | Job Posting & Discovery | Supporting | Creating and managing job postings through their lifecycle, and helping job seekers find them. | Job Posting, Job Search & Discovery |
| 5 | External Job Source Integration | Supporting | Bringing jobs in from partner job sites (e.g. jobs.ps) and keeping them in sync; increases job supply for matching. | Partner Job Integration |
| 6 | Government Data Integration | Supporting | Verifying and enriching data against MoL, PEF, government ID and educational institution systems. | Government Data Gateway |
| 7 | Skills & Occupation Taxonomy | Supporting | The shared vocabulary of skills, occupations, education levels and training programmes that every other domain codes against. | Skills & Occupation Taxonomy |
| 8 | Labour Market Intelligence | Supporting | Turning platform activity into labour market insight for MoL and PEF: activity tracking, employment statistics, skill-gap trends. | Activity Tracking, Labour Market Analytics |
| 9 | Platform Administration | Supporting | MoL/PEF administrators managing users, employers, jobs, settings and moderation, with an audit trail. | Administration & Moderation |
| 10 | Identity & Access Management | Generic | Authentication, OTP activation, MFA, password policy, roles and sessions. Adopt an existing identity provider rather than build. | Identity & Access |
| 11 | API Management | Generic | Partner API keys and OAuth 2.0, REST/JSON standards, documentation, versioning. Adopt an API gateway. | Partner API Access |
| 12 | Notification | Generic | Email, in-app and SMS delivery with templates, preferences and delivery logs. Content comes from the domain contexts. | Notification |
| 13 | Content Management | Generic | News, FAQ, help centre, laws and regulations library, guided tours. Adopt a CMS. | Content & Help Center |
| 14 | Reporting & BI Tooling | Generic | Report templates, scheduling, export and Power BI integration. Generic tooling; the insight itself belongs to Labour Market Intelligence. | Report Builder |
| 15 | Platform Monitoring | Generic | System health, performance metrics, alerts and capacity trends. Adopt observability tooling. | System Performance Monitoring |

## Bounded Contexts

### Core

#### Matching

- **Domain:** AI Job Matching & Recommendation (Core)
- **Responsibility:** Calculates the match score between each job seeker and each job, ranks both directions, applies the minimum threshold and builds the top-N shortlist per job.
- **Key aggregates / entities:** MatchScore, MatchingConfiguration (factor weights, minimum threshold), RankedJobList, CandidateShortlist
- **Ubiquitous language:** match score, match percentage, minimum match threshold, two-way matching, reverse match, shortlist, factor weight
- **SRS:** section 3.3.1; FR-70 to FR-72, FR-75 to FR-78

#### Recommendation

- **Domain:** AI Job Matching & Recommendation (Core)
- **Responsibility:** Personalised job recommendations for job seekers and candidate recommendations for employers, using collaborative and content-based filtering, privacy-aware.
- **Key aggregates / entities:** JobRecommendation, CandidateRecommendation, TalentPool, QualificationThreshold, BehaviourSignal
- **Ubiquitous language:** recommended jobs, candidate recommendation, collaborative filtering, content-based filtering, talent pool, potential fit, strengths and gaps
- **SRS:** section 3.3.2, 3.3.3 (and 3.2.2 FR-63, 3.6.2 FR-151); FR-85 to FR-96; FR-63 (recommended jobs on login); FR-151 (weekly recommendations content)

#### Document Intelligence (CV & Job Ad Analysis)

- **Domain:** AI Job Matching & Recommendation (Core)
- **Responsibility:** Parses CVs (Arabic and English) and analyses job descriptions with NLP; extracts structured data, standardises skills against the taxonomy, gives confidence scores and lets users correct results.
- **Key aggregates / entities:** ParsedResume, ExtractedField (with confidence score), JobDescriptionAnalysis, StandardisedSkill
- **Ubiquitous language:** resume parsing, extracted information, confidence score, manual verification, semantic analysis, key attributes, standardised skill
- **SRS:** section 3.3.1 (and 3.1.1 FR-05); FR-05, FR-73, FR-74, FR-79 to FR-84

### Supporting

#### Job Seeker Profile

- **Domain:** Job Seeker Profile (Supporting)
- **Responsibility:** Self-registration and three-level onboarding, CV upload, stepwise profile building, preferences, privacy and visibility, public profile URL / QR code, supplementary documents, deactivation and deletion.
- **Key aggregates / entities:** JobSeeker (root), Education, WorkExperience, Skill, Training, Certificate, Resume, JobPreference, PrivacySetting, PublicProfile
- **Ubiquitous language:** onboarding level, profile completion, job preference, visibility (public/private), public profile URL, supplementary document
- **SRS:** section 3.1.1; FR-01, FR-03, FR-04, FR-06 to FR-12

#### Employer Account & Company Profile

- **Domain:** Employer Management & Verification (Supporting)
- **Responsibility:** Stepwise employer registration, company profile page, logo, images and documents, and the employer dashboard (postings, matched job seekers, shortlists, metrics).
- **Key aggregates / entities:** Employer / Company (root), CompanyProfile, CompanyDocument, EmployerDashboard
- **Ubiquitous language:** company profile, registration number, company size, supplementary document, employer dashboard
- **SRS:** section 3.1.2; FR-13, FR-18 to FR-21

#### Employer Verification

- **Domain:** Employer Management & Verification (Supporting)
- **Responsibility:** Verifies employers automatically against government records (registration number, VAT number, mobile) with MoL manual verification as fallback; grants the Verified Employer badge.
- **Key aggregates / entities:** VerificationRequest (root), VerificationResult, VerifiedBadge
- **Ubiquitous language:** automatic verification, manual verification, Verified Employer badge, registration number, VAT number
- **SRS:** section 3.1.2; FR-15 to FR-17

#### Job Posting

- **Domain:** Job Posting & Discovery (Supporting)
- **Responsibility:** Structured job creation in Schema.org JobPosting form, editing, visibility (public, private, targeted), deadlines with auto-close, expiry and renewal, and status lifecycle with history.
- **Key aggregates / entities:** JobPosting (root), JobStatus (draft, active, paused, expired, archived), StatusHistory, Deadline, Visibility, ContractType, WorkFormat
- **Ubiquitous language:** job posting, contract type, work format, application deadline, auto-close, visibility, job status, renewal
- **SRS:** section 3.2.1, 3.2.4; FR-54 to FR-58, FR-67 to FR-69

#### Job Search & Discovery

- **Domain:** Job Posting & Discovery (Supporting)
- **Responsibility:** Basic, advanced and semantic job search with filters, relevance ranking and sorting, favourites / Interested List, and saved searches with alerts.
- **Key aggregates / entities:** SearchQuery, SearchFilter, SavedSearch, FavouriteJob / InterestedList
- **Ubiquitous language:** keyword search, advanced search, semantic search, filter, relevance ranking, favourite, Interested List, saved search
- **SRS:** section 3.2.2, 3.2.3; FR-59 to FR-66

#### Partner Job Integration

- **Domain:** External Job Source Integration (Supporting)
- **Responsibility:** Onboards external job sites, receives jobs by push API and imports by pull, maps and transforms their data to the platform schema, syncs updates, keeps sync logs and dashboards, and tags each job with its source and backlink.
- **Key aggregates / entities:** PartnerSite (root), DataMapping, SyncJob, SyncLog, SourceAttribution, IntegrationUsageStatistic
- **Ubiquitous language:** partner site, push API, pull import, data mapping, synchronisation, sync log, source attribution, backlink, sandbox
- **SRS:** section 3.1.3, 3.4.1; FR-22, FR-24 to FR-36, FR-97 to FR-103

#### Government Data Gateway

- **Domain:** Government Data Integration (Supporting)
- **Responsibility:** Adapters to MoL, PEF, government ID and educational institution systems for identity, credential and employer verification and data enrichment, with an audit trail of every exchange and privacy rules.
- **Key aggregates / entities:** ExternalSystemAdapter, VerificationQuery, VerificationResult, DataExchangeAuditRecord
- **Ubiquitous language:** government database, identity verification, credential verification, data enrichment, data exchange audit
- **SRS:** section 3.4.2; FR-104 to FR-109

#### Skills & Occupation Taxonomy

- **Domain:** Skills & Occupation Taxonomy (Supporting)
- **Responsibility:** Curated Arabic/English vocabularies (skills, occupations, education levels, training programmes, job categories) and platform constants that all contexts code their data against.
- **Key aggregates / entities:** Skill, Occupation, TrainingProgram, JobCategory, EducationLevel, ReferenceValue
- **Ubiquitous language:** skills list, occupations catalogue, training programme, job category, reference data, taxonomy
- **SRS:** section 3.1.4 (and 3.2.1 FR-56); FR-43, FR-44, FR-56

#### Activity Tracking

- **Domain:** Labour Market Intelligence (Supporting)
- **Responsibility:** Records job seeker and employer activity (profile views, searches, applications, postings, candidate searches) with retention rules, and feeds the live MoL dashboard.
- **Key aggregates / entities:** ActivityEvent, RetentionPolicy, LiveSession
- **Ubiquitous language:** user activity, interaction, activity log, data retention, live dashboard, current logins
- **SRS:** section 3.5.1; FR-115 to FR-119

#### Labour Market Analytics

- **Domain:** Labour Market Intelligence (Supporting)
- **Responsibility:** Employment statistics and labour market insight: posting trends, application and hiring rates, time-to-fill, sector demand and supply, skill gaps, geography, salary ranges, outcomes, periodic government reports.
- **Key aggregates / entities:** LabourMarketMetric, SkillDemandTrend, SalaryRangeAnalysis, PeriodicMarketReport
- **Ubiquitous language:** time-to-fill, hiring rate, skill gap, demand and supply, salary range, career progression, labour market report
- **SRS:** section 3.5.2 (and 3.1.4 FR-46); FR-46, FR-120 to FR-127

#### Administration & Moderation

- **Domain:** Platform Administration (Supporting)
- **Responsibility:** Administrator management of job seekers, employers and job offerings: approve, ban, deactivate, reset credentials, account recovery support, pending employer approval, job moderation, system settings, admin audit log.
- **Key aggregates / entities:** AdminAction, ModerationDecision, SystemSetting, AdminAuditLog
- **Ubiquitous language:** approve, ban, deactivate, suspend, moderate, pending registration, system setting, audit log
- **SRS:** section 3.1.4; FR-37 to FR-42, FR-45

### Generic

#### Identity & Access

- **Domain:** Identity & Access Management (Generic)
- **Responsibility:** User accounts and sign-in: mobile and OTP activation, email verification, MFA, password policy, role-based access control, sessions and access logs.
- **Key aggregates / entities:** UserAccount (root), Role, Permission, Session, OtpChallenge, AccessLog
- **Ubiquitous language:** user account, OTP, activation, multi-factor authentication, role, permission, session timeout, access log
- **SRS:** section 3.1.5 (and 3.1.1 FR-02, 3.1.2 FR-14); FR-02, FR-14, FR-49 to FR-53

#### Partner API Access

- **Domain:** API Management (Generic)
- **Responsibility:** Partner API keys or tokens with IP whitelisting, usage limits and expiry; OAuth 2.0; REST/JSON standards; Swagger documentation and testing tools; API versioning.
- **Key aggregates / entities:** ApiClient, ApiKey / Token, UsageLimit, ApiVersion
- **Ubiquitous language:** API key, token, IP whitelist, usage limit, OAuth 2.0, API version, schema
- **SRS:** section 3.1.3, 3.4.3; FR-23, FR-110 to FR-114

#### Notification

- **Domain:** Notification (Generic)
- **Responsibility:** Sends email, in-app and SMS notifications from templates; user preferences and opt-in; immediate or digest delivery; notification centre and history; delivery tracking; anti-spam and telecom compliance.
- **Key aggregates / entities:** Notification, NotificationTemplate, NotificationPreference, DeliveryLog, Channel (email, in-app, SMS)
- **Ubiquitous language:** notification, template, preference, digest, notification centre, delivery status, opt-in
- **SRS:** section 3.6.1, 3.6.2, 3.6.3; FR-143 to FR-150, FR-152 to FR-160

#### Content & Help Center

- **Domain:** Content Management (Generic)
- **Responsibility:** News and updates, FAQ and help centre organised by topic and role, laws and contract-type regulations library, context-sensitive help, guided tours, multimedia help and feedback.
- **Key aggregates / entities:** Article, Category / Tag, FaqEntry, HelpTopic, GuidedTour, HelpFeedback
- **Ubiquitous language:** article, announcement, category, tag, FAQ, help topic, guided tour, context-sensitive help
- **SRS:** section 3.7.1, 3.7.2; FR-161 to FR-174

#### Report Builder

- **Domain:** Reporting & BI Tooling (Generic)
- **Responsibility:** Report templates with parameters, report builder, saved report library, scheduled distribution, export (PDF, Excel, CSV), role-based report access and Power BI integration.
- **Key aggregates / entities:** ReportTemplate, SavedReport, ReportSchedule, ReportExport
- **Ubiquitous language:** report template, saved report, scheduled report, export, report builder, Power BI
- **SRS:** section 3.5.4; FR-135 to FR-142

#### System Performance Monitoring

- **Domain:** Platform Monitoring (Generic)
- **Responsibility:** Monitors technical and usage metrics (response times, errors, peak times, engagement) and matching quality metrics; admin health dashboards, alerts and historical trends.
- **Key aggregates / entities:** PerformanceMetric, HealthDashboard, Alert, MetricHistory
- **Ubiquitous language:** response time, error rate, usage pattern, health dashboard, alert, capacity planning, matching accuracy
- **SRS:** section 3.5.3; FR-128 to FR-134

## Context Map

| # | Upstream (supplier) | Downstream (consumer) | Pattern | What flows |
|---|---|---|---|---|
| 1 | Skills & Occupation Taxonomy | Document Intelligence (CV & Job Ad Analysis) | Published Language (shared kernel of terms) | Standard skills, occupations and education levels to code extracted data |
| 2 | Skills & Occupation Taxonomy | Job Posting | Published Language | Job categories, required skills and qualifications (FR-56) |
| 3 | Skills & Occupation Taxonomy | Job Seeker Profile | Published Language | Skills, education levels and training programmes |
| 4 | Document Intelligence (CV & Job Ad Analysis) | Job Seeker Profile | Customer / Supplier | Parsed CV fields with confidence scores for review and correction (FR-05, FR-84) |
| 5 | Job Seeker Profile | Matching | Customer / Supplier | Job seeker profile and preferences (job seeker vector) |
| 6 | Job Posting | Matching | Customer / Supplier | Active job postings and requirements (job vector) |
| 7 | Document Intelligence (CV & Job Ad Analysis) | Matching | Customer / Supplier | Standardised skills and job description attributes |
| 8 | Matching | Recommendation | Customer / Supplier | Match scores and ranked lists |
| 9 | Activity Tracking | Recommendation | Customer / Supplier | Behaviour signals for collaborative filtering |
| 10 | Recommendation | Job Search & Discovery | Customer / Supplier | Recommended jobs shown on login (FR-63) |
| 11 | Recommendation | Employer Account & Company Profile | Customer / Supplier | Matched job seekers and shortlists on the employer dashboard (FR-20) |
| 12 | Partner Job Integration | Job Posting | Anti-Corruption Layer | Partner jobs translated to the platform schema, tagged with source and backlink |
| 13 | Partner API Access | Partner Job Integration | Open Host Service | Authenticated partner API calls (keys, OAuth 2.0, versioning) |
| 14 | Government Data Gateway | Employer Verification | Anti-Corruption Layer | Registration and VAT verification results (FR-15) |
| 15 | Government Data Gateway | Job Seeker Profile | Anti-Corruption Layer | Identity and educational credential verification (FR-106, FR-107) |
| 16 | Identity & Access | All contexts | Open Host Service / Conformist | Authenticated user, roles and permissions |
| 17 | Job Seeker Profile | Activity Tracking | Domain events | Profile views and updates |
| 18 | Job Search & Discovery | Activity Tracking | Domain events | Searches, saved searches and favourites |
| 19 | Activity Tracking | Labour Market Analytics | Customer / Supplier | Activity events for statistics and the live MoL dashboard |
| 20 | Labour Market Analytics | Report Builder | Customer / Supplier | Metrics and datasets for templates, schedules and Power BI |
| 21 | All domain contexts | Notification | Domain events -> Open Host Service | Events to notify (new matching jobs, verification result, password reset OTP) |
| 22 | Administration & Moderation | Job Posting | Customer / Supplier | Suspend or remove job offerings (FR-45) |
| 23 | Administration & Moderation | Employer Verification | Customer / Supplier | Manual MoL verification decisions (FR-16, FR-40) |
| 24 | Matching | System Performance Monitoring | Domain events | Matching accuracy, precision and recall metrics (FR-129) |

### Context map diagram

Renders on GitHub, GitLab and in VS Code with Mermaid support.

```mermaid
flowchart LR
  subgraph D_AI_Job_Matching_Recommendation["AI Job Matching & Recommendation (Core)"]
    BC1["Matching"]
    BC2["Recommendation"]
    BC3["Document Intelligence (CV & Job Ad Analysis)"]
  end
  subgraph D_Job_Seeker_Profile["Job Seeker Profile (Supporting)"]
    BC4["Job Seeker Profile"]
  end
  subgraph D_Employer_Management_Verification["Employer Management & Verification (Supporting)"]
    BC5["Employer Account & Company Profile"]
    BC6["Employer Verification"]
  end
  subgraph D_Job_Posting_Discovery["Job Posting & Discovery (Supporting)"]
    BC7["Job Posting"]
    BC8["Job Search & Discovery"]
  end
  subgraph D_External_Job_Source_Integration["External Job Source Integration (Supporting)"]
    BC9["Partner Job Integration"]
  end
  subgraph D_Government_Data_Integration["Government Data Integration (Supporting)"]
    BC10["Government Data Gateway"]
  end
  subgraph D_Skills_Occupation_Taxonomy["Skills & Occupation Taxonomy (Supporting)"]
    BC11["Skills & Occupation Taxonomy"]
  end
  subgraph D_Labour_Market_Intelligence["Labour Market Intelligence (Supporting)"]
    BC12["Activity Tracking"]
    BC13["Labour Market Analytics"]
  end
  subgraph D_Platform_Administration["Platform Administration (Supporting)"]
    BC14["Administration & Moderation"]
  end
  subgraph D_Identity_Access_Management["Identity & Access Management (Generic)"]
    BC15["Identity & Access"]
  end
  subgraph D_API_Management["API Management (Generic)"]
    BC16["Partner API Access"]
  end
  subgraph D_Notification["Notification (Generic)"]
    BC17["Notification"]
  end
  subgraph D_Content_Management["Content Management (Generic)"]
    BC18["Content & Help Center"]
  end
  subgraph D_Reporting_BI_Tooling["Reporting & BI Tooling (Generic)"]
    BC19["Report Builder"]
  end
  subgraph D_Platform_Monitoring["Platform Monitoring (Generic)"]
    BC20["System Performance Monitoring"]
  end
  BC11 -->|"Published Language (shared kernel of terms)"| BC3
  BC11 -->|"Published Language"| BC7
  BC11 -->|"Published Language"| BC4
  BC3 -->|"Customer / Supplier"| BC4
  BC4 -->|"Customer / Supplier"| BC1
  BC7 -->|"Customer / Supplier"| BC1
  BC3 -->|"Customer / Supplier"| BC1
  BC1 -->|"Customer / Supplier"| BC2
  BC12 -->|"Customer / Supplier"| BC2
  BC2 -->|"Customer / Supplier"| BC8
  BC2 -->|"Customer / Supplier"| BC5
  BC9 -->|"Anti-Corruption Layer"| BC7
  BC16 -->|"Open Host Service"| BC9
  BC10 -->|"Anti-Corruption Layer"| BC6
  BC10 -->|"Anti-Corruption Layer"| BC4
  BC4 -->|"Domain events"| BC12
  BC8 -->|"Domain events"| BC12
  BC12 -->|"Customer / Supplier"| BC13
  BC13 -->|"Customer / Supplier"| BC19
  BC14 -->|"Customer / Supplier"| BC7
  BC14 -->|"Customer / Supplier"| BC6
  BC1 -->|"Domain events"| BC20
```

Cross-cutting links not drawn: Identity & Access serves all contexts (Open Host Service / Conformist); all domain contexts publish events to Notification.

## Notes

- The domain list consolidates the team analyses in Day 2 `Domains.xlsx`.
- FR-47 and FR-48 are empty in the SRS and are not mapped.
- FR-56 (standard job categories) sits in both Job Posting and Skills & Occupation Taxonomy; FR-63 (recommended jobs on login) sits in both Recommendation and Job Search & Discovery.
- Same content as `Bounded Contexts.xlsx` and `Bounded Contexts.drawio` in this folder.
