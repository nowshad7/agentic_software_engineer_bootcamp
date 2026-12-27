# User Stories - AI-Driven Job Matching Platform for Palestine

Day 3 (Clean Architecture and DDD, practical system design) of the Agentic Software Engineering Bootcamp.

Source: Annex A - Detailed Software Requirements Specification (SRS), Section 3 (FR-01 to FR-174), and the 20 Bounded Contexts in 15 Domains of `../01_Context_Map/Bounded Contexts.xlsx`.

## How to read a story

- One file per story, named `US-NNN <Short Title>.md`, in a subfolder named after its Bounded Context. Stories are numbered in SRS order.
- **Story:** As a <actor>, I want <goal>, so that <benefit>.
- **Actors** come from the SRS: Job Seeker, Employer, External Job Site (partner), MoL / PEF Administrator, Government Official, Guest, and System only where the SRS describes an automatic behaviour.
- **Acceptance criteria** are Given / When / Then scenarios worded from the SRS.
- **Priority:** SHALL = Must, SHOULD = Should. A story that mixes both is Must and says so in its notes.
- **Notes** list assumptions (anything inferred, not stated in the SRS), open questions and dependencies by story ID.

## Summary

- Stories: 174 (125 Must, 49 Should).
- Functional requirements covered: 172 of 172 (FR-01 to FR-174 less the empty FR-47 and FR-48).
- Guest stories trace to SRS section 4.1 (5) Guest User, which has SHALL statements but no FR number.

## Stories by Domain and Bounded Context

### AI Job Matching & Recommendation (Core)

#### Matching

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-084 | Calculate Match Score | System | Matching | AI Job Matching & Recommendation | Must | FR-70, FR-71 | [US-084](Matching/US-084%20Calculate%20Match%20Score.md) |
| US-085 | Top-Matching Candidate Shortlist per Job | Employer | Matching | AI Job Matching & Recommendation | Must | FR-72 | [US-085](Matching/US-085%20Top-Matching%20Candidate%20Shortlist%20per%20Job.md) |
| US-087 | Minimum Match Threshold | MoL / PEF Administrator | Matching | AI Job Matching & Recommendation | Must | FR-75 | [US-087](Matching/US-087%20Minimum%20Match%20Threshold.md) |
| US-088 | Ranked Matching Jobs for Job Seeker | Job Seeker | Matching | AI Job Matching & Recommendation | Must | FR-76, FR-77 | [US-088](Matching/US-088%20Ranked%20Matching%20Jobs%20for%20Job%20Seeker.md) |
| US-089 | Reverse Match of Job Seekers for a Posting | Employer | Matching | AI Job Matching & Recommendation | Must | FR-77 | [US-089](Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md) |
| US-090 | Configure Matching Factor Weights | MoL / PEF Administrator | Matching | AI Job Matching & Recommendation | Must | FR-78 | [US-090](Matching/US-090%20Configure%20Matching%20Factor%20Weights.md) |

#### Recommendation

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-077 | Recommended Jobs on Login | Job Seeker | Recommendation | AI Job Matching & Recommendation | Must | FR-63 | [US-077](Recommendation/US-077%20Recommended%20Jobs%20on%20Login.md) |
| US-095 | Personalised Job Recommendations | Job Seeker | Recommendation | AI Job Matching & Recommendation | Must | FR-85, FR-89 | [US-095](Recommendation/US-095%20Personalised%20Job%20Recommendations.md) |
| US-096 | Collaborative Filtering Recommendations | System | Recommendation | AI Job Matching & Recommendation | Must | FR-87 | [US-096](Recommendation/US-096%20Collaborative%20Filtering%20Recommendations.md) |
| US-097 | Content-Based Job Recommendations | Job Seeker | Recommendation | AI Job Matching & Recommendation | Must | FR-88 | [US-097](Recommendation/US-097%20Content-Based%20Job%20Recommendations.md) |
| US-098 | Candidate Recommendations for a Job Posting | Employer | Recommendation | AI Job Matching & Recommendation | Must | FR-86, FR-90 | [US-098](Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md) |
| US-099 | Candidate Ranking with Strengths and Gaps | Employer | Recommendation | AI Job Matching & Recommendation | Must | FR-91 | [US-099](Recommendation/US-099%20Candidate%20Ranking%20with%20Strengths%20and%20Gaps.md) |
| US-100 | Minimum Qualification Threshold for Candidates | Employer | Recommendation | AI Job Matching & Recommendation | Must | FR-92 | [US-100](Recommendation/US-100%20Minimum%20Qualification%20Threshold%20for%20Candidates.md) |
| US-101 | Search the Candidate Database | Employer | Recommendation | AI Job Matching & Recommendation | Must | FR-93 | [US-101](Recommendation/US-101%20Search%20the%20Candidate%20Database.md) |
| US-102 | Respect Candidate Privacy in Recommendations | System | Recommendation | AI Job Matching & Recommendation | Must | FR-94 | [US-102](Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md) |
| US-103 | Candidate Availability, Salary and Fit Insights | Employer | Recommendation | AI Job Matching & Recommendation | Must | FR-95 | [US-103](Recommendation/US-103%20Candidate%20Availability%2C%20Salary%20and%20Fit%20Insights.md) |
| US-104 | Save Candidates to a Talent Pool | Employer | Recommendation | AI Job Matching & Recommendation | Must | FR-96 | [US-104](Recommendation/US-104%20Save%20Candidates%20to%20a%20Talent%20Pool.md) |
| US-153 | Weekly Job Recommendations | Job Seeker | Recommendation | AI Job Matching & Recommendation | Must | FR-151 | [US-153](Recommendation/US-153%20Weekly%20Job%20Recommendations.md) |

#### Document Intelligence (CV & Job Ad Analysis)

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-006 | Auto-Fill Profile from CV | Job Seeker | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Must | FR-05, FR-79, FR-80 | [US-006](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md) |
| US-086 | Analyse Job Descriptions for Key Attributes | System | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Must | FR-73, FR-74 | [US-086](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md) |
| US-091 | Parse Arabic and English CVs | Job Seeker | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Must | FR-81 | [US-091](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-091%20Parse%20Arabic%20and%20English%20CVs.md) |
| US-092 | Standardise Skills from CVs | System | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Must | FR-73, FR-82 | [US-092](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md) |
| US-093 | Confidence Scores for Extracted CV Data | Job Seeker | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Must | FR-83 | [US-093](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-093%20Confidence%20Scores%20for%20Extracted%20CV%20Data.md) |
| US-094 | Review and Correct Parsed CV Data | Job Seeker | Document Intelligence (CV & Job Ad Analysis) | AI Job Matching & Recommendation | Must | FR-84 | [US-094](Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-094%20Review%20and%20Correct%20Parsed%20CV%20Data.md) |

### Job Seeker Profile (Supporting)

#### Job Seeker Profile

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-001 | Job Seeker Self-Registration | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-01, FR-03 | [US-001](Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md) |
| US-003 | Job Seeker Onboarding Level 2 Professional Details | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-03 | [US-003](Job%20Seeker%20Profile/US-003%20Job%20Seeker%20Onboarding%20Level%202%20Professional%20Details.md) |
| US-004 | Job Seeker Onboarding Level 3 Social Links and Bio | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-03 | [US-004](Job%20Seeker%20Profile/US-004%20Job%20Seeker%20Onboarding%20Level%203%20Social%20Links%20and%20Bio.md) |
| US-005 | Upload CV | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-04 | [US-005](Job%20Seeker%20Profile/US-005%20Upload%20CV.md) |
| US-007 | Build Profile with Stepwise Form | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-06 | [US-007](Job%20Seeker%20Profile/US-007%20Build%20Profile%20with%20Stepwise%20Form.md) |
| US-008 | Edit Profile at Any Time | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-07 | [US-008](Job%20Seeker%20Profile/US-008%20Edit%20Profile%20at%20Any%20Time.md) |
| US-009 | Profile Completion Recommendation | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-08 | [US-009](Job%20Seeker%20Profile/US-009%20Profile%20Completion%20Recommendation.md) |
| US-010 | Set Job Preferences | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-09 | [US-010](Job%20Seeker%20Profile/US-010%20Set%20Job%20Preferences.md) |
| US-011 | Set Profile Visibility | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-10 | [US-011](Job%20Seeker%20Profile/US-011%20Set%20Profile%20Visibility.md) |
| US-012 | Request Account Deactivation or Deletion | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-10 | [US-012](Job%20Seeker%20Profile/US-012%20Request%20Account%20Deactivation%20or%20Deletion.md) |
| US-013 | Share Public Profile URL and QR Code | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-11 | [US-013](Job%20Seeker%20Profile/US-013%20Share%20Public%20Profile%20URL%20and%20QR%20Code.md) |
| US-014 | Upload Job Seeker Supplementary Documents | Job Seeker | Job Seeker Profile | Job Seeker Profile | Must | FR-12 | [US-014](Job%20Seeker%20Profile/US-014%20Upload%20Job%20Seeker%20Supplementary%20Documents.md) |

### Employer Management & Verification (Supporting)

#### Employer Account & Company Profile

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-015 | Employer Registration Level 1 Company Identity | Employer | Employer Account & Company Profile | Employer Management & Verification | Must | FR-13 | [US-015](Employer%20Account%20%26%20Company%20Profile/US-015%20Employer%20Registration%20Level%201%20Company%20Identity.md) |
| US-017 | Employer Registration Level 2 Company Details | Employer | Employer Account & Company Profile | Employer Management & Verification | Must | FR-13 | [US-017](Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md) |
| US-021 | Company Profile Page | Job Seeker | Employer Account & Company Profile | Employer Management & Verification | Must | FR-18 | [US-021](Employer%20Account%20%26%20Company%20Profile/US-021%20Company%20Profile%20Page.md) |
| US-022 | Upload Company Logo and Images | Employer | Employer Account & Company Profile | Employer Management & Verification | Must | FR-19 | [US-022](Employer%20Account%20%26%20Company%20Profile/US-022%20Upload%20Company%20Logo%20and%20Images.md) |
| US-023 | Manage Company Documents | Employer | Employer Account & Company Profile | Employer Management & Verification | Must | FR-19, FR-21 | [US-023](Employer%20Account%20%26%20Company%20Profile/US-023%20Manage%20Company%20Documents.md) |
| US-024 | Employer Dashboard for Postings and Metrics | Employer | Employer Account & Company Profile | Employer Management & Verification | Must | FR-20 | [US-024](Employer%20Account%20%26%20Company%20Profile/US-024%20Employer%20Dashboard%20for%20Postings%20and%20Metrics.md) |
| US-025 | View Matched Job Seekers and Build Shortlists | Employer | Employer Account & Company Profile | Employer Management & Verification | Must | FR-20 | [US-025](Employer%20Account%20%26%20Company%20Profile/US-025%20View%20Matched%20Job%20Seekers%20and%20Build%20Shortlists.md) |

#### Employer Verification

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-018 | Automatic Employer Verification | Employer | Employer Verification | Employer Management & Verification | Must | FR-15 | [US-018](Employer%20Verification/US-018%20Automatic%20Employer%20Verification.md) |
| US-019 | Manual Employer Verification by MoL | MoL / PEF Administrator | Employer Verification | Employer Management & Verification | Must | FR-16 | [US-019](Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md) |
| US-020 | Verified Employer Badge | Job Seeker | Employer Verification | Employer Management & Verification | Must | FR-17 | [US-020](Employer%20Verification/US-020%20Verified%20Employer%20Badge.md) |

### Job Posting & Discovery (Supporting)

#### Job Posting

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-062 | Create Job Posting with Title, Summary and Skills | Employer | Job Posting | Job Posting & Discovery | Must | FR-54, FR-55 | [US-062](Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md) |
| US-063 | Set Contract Type, Education Level and Work Format | Employer | Job Posting | Job Posting & Discovery | Must | FR-55 | [US-063](Job%20Posting/US-063%20Set%20Contract%20Type%2C%20Education%20Level%20and%20Work%20Format.md) |
| US-064 | Set Application Deadline with Auto-Close | Employer | Job Posting | Job Posting & Discovery | Must | FR-55 | [US-064](Job%20Posting/US-064%20Set%20Application%20Deadline%20with%20Auto-Close.md) |
| US-065 | Add Gender, Headcount, Languages and Job Link | Employer | Job Posting | Job Posting & Discovery | Must | FR-55 | [US-065](Job%20Posting/US-065%20Add%20Gender%2C%20Headcount%2C%20Languages%20and%20Job%20Link.md) |
| US-066 | Store Job Data in Schema.org JobPosting Form | System | Job Posting | Job Posting & Discovery | Must | FR-56 | [US-066](Job%20Posting/US-066%20Store%20Job%20Data%20in%20Schema.org%20JobPosting%20Form.md) |
| US-068 | Edit Job Details and Extend Deadline | Employer | Job Posting | Job Posting & Discovery | Must | FR-57 | [US-068](Job%20Posting/US-068%20Edit%20Job%20Details%20and%20Extend%20Deadline.md) |
| US-069 | Set Job Posting Visibility | Employer | Job Posting | Job Posting & Discovery | Must | FR-57 | [US-069](Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md) |
| US-070 | Job Posting Expiration and Renewal | Employer | Job Posting | Job Posting & Discovery | Must | FR-58 | [US-070](Job%20Posting/US-070%20Job%20Posting%20Expiration%20and%20Renewal.md) |
| US-082 | Manage Job Posting Status | Employer | Job Posting | Job Posting & Discovery | Must | FR-67, FR-68 | [US-082](Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md) |
| US-083 | Job Status Change History | Employer | Job Posting | Job Posting & Discovery | Must | FR-69 | [US-083](Job%20Posting/US-083%20Job%20Status%20Change%20History.md) |

#### Job Search & Discovery

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-071 | Basic Keyword Job Search | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-59, FR-60 | [US-071](Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md) |
| US-072 | Advanced Job Search by Employer-Defined Attributes | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-60 | [US-072](Job%20Search%20%26%20Discovery/US-072%20Advanced%20Job%20Search%20by%20Employer-Defined%20Attributes.md) |
| US-073 | Semantic Job Search | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-61 | [US-073](Job%20Search%20%26%20Discovery/US-073%20Semantic%20Job%20Search.md) |
| US-074 | Filter Jobs by Location, Salary, Type and Sector | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-62 | [US-074](Job%20Search%20%26%20Discovery/US-074%20Filter%20Jobs%20by%20Location%2C%20Salary%2C%20Type%20and%20Sector.md) |
| US-075 | Filter Jobs by Dates and Requirements | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-62 | [US-075](Job%20Search%20%26%20Discovery/US-075%20Filter%20Jobs%20by%20Dates%20and%20Requirements.md) |
| US-076 | Rank and Sort Search Results | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-63 | [US-076](Job%20Search%20%26%20Discovery/US-076%20Rank%20and%20Sort%20Search%20Results.md) |
| US-078 | Guest Browsing of Job Listings | Guest | Job Search & Discovery | Job Posting & Discovery | Must | SRS 4.1 (5) Guest User | [US-078](Job%20Search%20%26%20Discovery/US-078%20Guest%20Browsing%20of%20Job%20Listings.md) |
| US-079 | Prompt Guest to Register or Log In | Guest | Job Search & Discovery | Job Posting & Discovery | Must | SRS 4.1 (5) Guest User | [US-079](Job%20Search%20%26%20Discovery/US-079%20Prompt%20Guest%20to%20Register%20or%20Log%20In.md) |
| US-080 | Save Jobs to Favourites and Interested List | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-64, FR-66 | [US-080](Job%20Search%20%26%20Discovery/US-080%20Save%20Jobs%20to%20Favourites%20and%20Interested%20List.md) |
| US-081 | Save Searches with New-Job Alerts | Job Seeker | Job Search & Discovery | Job Posting & Discovery | Must | FR-65, FR-66 | [US-081](Job%20Search%20%26%20Discovery/US-081%20Save%20Searches%20with%20New-Job%20Alerts.md) |

### External Job Source Integration (Supporting)

#### Partner Job Integration

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-026 | External Job Site Registration and Onboarding | External Job Site | Partner Job Integration | External Job Source Integration | Must | FR-22 | [US-026](Partner%20Job%20Integration/US-026%20External%20Job%20Site%20Registration%20and%20Onboarding.md) |
| US-029 | Push a Job via the Push API | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-24, FR-29 | [US-029](Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md) |
| US-030 | Clear API Response Codes and Messages | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-27 | [US-030](Partner%20Job%20Integration/US-030%20Clear%20API%20Response%20Codes%20and%20Messages.md) |
| US-031 | Configure Data Mapping to the Standard Schema | External Job Site | Partner Job Integration | External Job Source Integration | Must | FR-25 | [US-031](Partner%20Job%20Integration/US-031%20Configure%20Data%20Mapping%20to%20the%20Standard%20Schema.md) |
| US-032 | Test Integration in a Sandbox | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-26 | [US-032](Partner%20Job%20Integration/US-032%20Test%20Integration%20in%20a%20Sandbox.md) |
| US-033 | View Submission Logs | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-28 | [US-033](Partner%20Job%20Integration/US-033%20View%20Submission%20Logs.md) |
| US-034 | Tag Partner Jobs with Source and Backlink | System | Partner Job Integration | External Job Source Integration | Must | FR-30 | [US-034](Partner%20Job%20Integration/US-034%20Tag%20Partner%20Jobs%20with%20Source%20and%20Backlink.md) |
| US-035 | Synchronise Job Updates by Job ID | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-31, FR-98 | [US-035](Partner%20Job%20Integration/US-035%20Synchronise%20Job%20Updates%20by%20Job%20ID.md) |
| US-036 | Partner Sync Dashboard | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-32 | [US-036](Partner%20Job%20Integration/US-036%20Partner%20Sync%20Dashboard.md) |
| US-037 | Integration Usage Statistics | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-33 | [US-037](Partner%20Job%20Integration/US-037%20Integration%20Usage%20Statistics.md) |
| US-038 | Access API Schema and Validation Rules | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-34 | [US-038](Partner%20Job%20Integration/US-038%20Access%20API%20Schema%20and%20Validation%20Rules.md) |
| US-039 | Configure Source Attribution Visibility | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-35 | [US-039](Partner%20Job%20Integration/US-039%20Configure%20Source%20Attribution%20Visibility.md) |
| US-040 | Job-Level Audit Trail of Partner Changes | MoL / PEF Administrator | Partner Job Integration | External Job Source Integration | Should | FR-36 | [US-040](Partner%20Job%20Integration/US-040%20Job-Level%20Audit%20Trail%20of%20Partner%20Changes.md) |
| US-105 | Enable Integration for MoL- and PEF-Recommended Job Sites | MoL / PEF Administrator | Partner Job Integration | External Job Source Integration | Must | FR-97 | [US-105](Partner%20Job%20Integration/US-105%20Enable%20Integration%20for%20MoL-%20and%20PEF-Recommended%20Job%20Sites.md) |
| US-106 | Transform Partner Jobs to the Platform Standard | System | Partner Job Integration | External Job Source Integration | Should | FR-99 | [US-106](Partner%20Job%20Integration/US-106%20Transform%20Partner%20Jobs%20to%20the%20Platform%20Standard.md) |
| US-107 | Pull Jobs from External Sites | MoL / PEF Administrator | Partner Job Integration | External Job Source Integration | Should | FR-100 | [US-107](Partner%20Job%20Integration/US-107%20Pull%20Jobs%20from%20External%20Sites.md) |
| US-108 | Push Platform Jobs to External Sites | External Job Site | Partner Job Integration | External Job Source Integration | Should | FR-100 | [US-108](Partner%20Job%20Integration/US-108%20Push%20Platform%20Jobs%20to%20External%20Sites.md) |
| US-109 | Synchronisation Logs and Failure Handling | MoL / PEF Administrator | Partner Job Integration | External Job Source Integration | Should | FR-101 | [US-109](Partner%20Job%20Integration/US-109%20Synchronisation%20Logs%20and%20Failure%20Handling.md) |
| US-110 | Scheduled and On-Demand Synchronisation | MoL / PEF Administrator | Partner Job Integration | External Job Source Integration | Should | FR-102 | [US-110](Partner%20Job%20Integration/US-110%20Scheduled%20and%20On-Demand%20Synchronisation.md) |
| US-111 | Integration Monitoring Dashboard | MoL / PEF Administrator | Partner Job Integration | External Job Source Integration | Should | FR-103 | [US-111](Partner%20Job%20Integration/US-111%20Integration%20Monitoring%20Dashboard.md) |

### Government Data Integration (Supporting)

#### Government Data Gateway

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-112 | Connect to MoL, PEF and Government Databases | MoL / PEF Administrator | Government Data Gateway | Government Data Integration | Should | FR-104, FR-105 | [US-112](Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md) |
| US-113 | Verify Educational Credentials | Job Seeker | Government Data Gateway | Government Data Integration | Should | FR-106 | [US-113](Government%20Data%20Gateway/US-113%20Verify%20Educational%20Credentials.md) |
| US-114 | Verify Identity through Government ID | Job Seeker | Government Data Gateway | Government Data Integration | Should | FR-107 | [US-114](Government%20Data%20Gateway/US-114%20Verify%20Identity%20through%20Government%20ID.md) |
| US-115 | Audit Trail of Government Data Exchanges | MoL / PEF Administrator | Government Data Gateway | Government Data Integration | Should | FR-108 | [US-115](Government%20Data%20Gateway/US-115%20Audit%20Trail%20of%20Government%20Data%20Exchanges.md) |
| US-116 | Privacy-Compliant Use of Government Data | Job Seeker | Government Data Gateway | Government Data Integration | Should | FR-109 | [US-116](Government%20Data%20Gateway/US-116%20Privacy-Compliant%20Use%20of%20Government%20Data.md) |

### Skills & Occupation Taxonomy (Supporting)

#### Skills & Occupation Taxonomy

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-049 | Manage Static Reference Files | MoL / PEF Administrator | Skills & Occupation Taxonomy | Skills & Occupation Taxonomy | Must | FR-43 | [US-049](Skills%20%26%20Occupation%20Taxonomy/US-049%20Manage%20Static%20Reference%20Files.md) |
| US-050 | Manage Skills, Occupations and Training Taxonomies | MoL / PEF Administrator | Skills & Occupation Taxonomy | Skills & Occupation Taxonomy | Must | FR-44 | [US-050](Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md) |
| US-067 | Use Standard Job Categories, Skills and Qualifications | Employer | Skills & Occupation Taxonomy | Skills & Occupation Taxonomy | Must | FR-56 | [US-067](Skills%20%26%20Occupation%20Taxonomy/US-067%20Use%20Standard%20Job%20Categories%2C%20Skills%20and%20Qualifications.md) |

### Labour Market Intelligence (Supporting)

#### Activity Tracking

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-121 | Track Job Seeker Activity | MoL / PEF Administrator | Activity Tracking | Labour Market Intelligence | Must | FR-115, FR-116 | [US-121](Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md) |
| US-122 | Track Employer Activity | MoL / PEF Administrator | Activity Tracking | Labour Market Intelligence | Must | FR-115, FR-117 | [US-122](Activity%20Tracking/US-122%20Track%20Employer%20Activity.md) |
| US-123 | Retention Policy for Activity Logs | MoL / PEF Administrator | Activity Tracking | Labour Market Intelligence | Must | FR-118 | [US-123](Activity%20Tracking/US-123%20Retention%20Policy%20for%20Activity%20Logs.md) |
| US-124 | MoL Live Dashboard of Current Logins | MoL / PEF Administrator | Activity Tracking | Labour Market Intelligence | Should | FR-119 | [US-124](Activity%20Tracking/US-124%20MoL%20Live%20Dashboard%20of%20Current%20Logins.md) |

#### Labour Market Analytics

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-053 | Download Job Posting Reports by Sector, Region or Industry | MoL / PEF Administrator | Labour Market Analytics | Labour Market Intelligence | Must | FR-46 | [US-053](Labour%20Market%20Analytics/US-053%20Download%20Job%20Posting%20Reports%20by%20Sector%2C%20Region%20or%20Industry.md) |
| US-054 | Download Registration, Search, Interaction and System Reports | MoL / PEF Administrator | Labour Market Analytics | Labour Market Intelligence | Must | FR-46 | [US-054](Labour%20Market%20Analytics/US-054%20Download%20Registration%2C%20Search%2C%20Interaction%20and%20System%20Reports.md) |
| US-125 | Employment Statistics and Key Metrics | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-120, FR-121 | [US-125](Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md) |
| US-126 | Industry Demand and Supply Analytics | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-122 | [US-126](Labour%20Market%20Analytics/US-126%20Industry%20Demand%20and%20Supply%20Analytics.md) |
| US-127 | Skill Demand Trends and Skill Gaps | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-123 | [US-127](Labour%20Market%20Analytics/US-127%20Skill%20Demand%20Trends%20and%20Skill%20Gaps.md) |
| US-128 | Geographic Distribution of Jobs and Candidates | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-124 | [US-128](Labour%20Market%20Analytics/US-128%20Geographic%20Distribution%20of%20Jobs%20and%20Candidates.md) |
| US-129 | Salary Range Analytics | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-125 | [US-129](Labour%20Market%20Analytics/US-129%20Salary%20Range%20Analytics.md) |
| US-130 | Employment Outcomes and Career Progression | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-126 | [US-130](Labour%20Market%20Analytics/US-130%20Employment%20Outcomes%20and%20Career%20Progression.md) |
| US-131 | Periodic Labour Market Reports | Government Official | Labour Market Analytics | Labour Market Intelligence | Should | FR-127 | [US-131](Labour%20Market%20Analytics/US-131%20Periodic%20Labour%20Market%20Reports.md) |

### Platform Administration (Supporting)

#### Administration & Moderation

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-041 | Administrator User Management Interface | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-37, FR-39 | [US-041](Administration%20%26%20Moderation/US-041%20Administrator%20User%20Management%20Interface.md) |
| US-042 | Add and Manage Job Seekers, Employers and Job Offerings | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-38 | [US-042](Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md) |
| US-043 | Approve, Ban or Deactivate User Accounts | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-39 | [US-043](Administration%20%26%20Moderation/US-043%20Approve%2C%20Ban%20or%20Deactivate%20User%20Accounts.md) |
| US-044 | Reset User Account Credentials | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-39 | [US-044](Administration%20%26%20Moderation/US-044%20Reset%20User%20Account%20Credentials.md) |
| US-045 | Assist Users with Account Recovery and Technical Issues | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-40 | [US-045](Administration%20%26%20Moderation/US-045%20Assist%20Users%20with%20Account%20Recovery%20and%20Technical%20Issues.md) |
| US-046 | Approve Pending Employer Registrations | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-40 | [US-046](Administration%20%26%20Moderation/US-046%20Approve%20Pending%20Employer%20Registrations.md) |
| US-047 | Audit Log of Administrative Actions | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-41 | [US-047](Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md) |
| US-048 | Define and Update System Settings | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-42 | [US-048](Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md) |
| US-051 | Oversee Active and Inactive Job Postings | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-45 | [US-051](Administration%20%26%20Moderation/US-051%20Oversee%20Active%20and%20Inactive%20Job%20Postings.md) |
| US-052 | Suspend or Remove Inappropriate Job Offerings | MoL / PEF Administrator | Administration & Moderation | Platform Administration | Must | FR-45 | [US-052](Administration%20%26%20Moderation/US-052%20Suspend%20or%20Remove%20Inappropriate%20Job%20Offerings.md) |

### Identity & Access Management (Generic)

#### Identity & Access

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-002 | Job Seeker Account Activation by Mobile | Job Seeker | Identity & Access | Identity & Access Management | Must | FR-02 | [US-002](Identity%20%26%20Access/US-002%20Job%20Seeker%20Account%20Activation%20by%20Mobile.md) |
| US-016 | Employer Account Activation by OTP | Employer | Identity & Access | Identity & Access Management | Must | FR-14 | [US-016](Identity%20%26%20Access/US-016%20Employer%20Account%20Activation%20by%20OTP.md) |
| US-055 | Sign In with Username and Password | Job Seeker | Identity & Access | Identity & Access Management | Must | FR-49 | [US-055](Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md) |
| US-056 | Verify Email Address | Job Seeker | Identity & Access | Identity & Access Management | Must | FR-49 | [US-056](Identity%20%26%20Access/US-056%20Verify%20Email%20Address.md) |
| US-057 | Multi-Factor Authentication | Job Seeker | Identity & Access | Identity & Access Management | Must | FR-49 | [US-057](Identity%20%26%20Access/US-057%20Multi-Factor%20Authentication.md) |
| US-058 | Configurable Strong Password Policy | MoL / PEF Administrator | Identity & Access | Identity & Access Management | Must | FR-50 | [US-058](Identity%20%26%20Access/US-058%20Configurable%20Strong%20Password%20Policy.md) |
| US-059 | Role-Based Access Control | MoL / PEF Administrator | Identity & Access | Identity & Access Management | Must | FR-51 | [US-059](Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md) |
| US-060 | Configurable Session Timeout | MoL / PEF Administrator | Identity & Access | Identity & Access Management | Must | FR-52 | [US-060](Identity%20%26%20Access/US-060%20Configurable%20Session%20Timeout.md) |
| US-061 | Access Logs for Security Monitoring | MoL / PEF Administrator | Identity & Access | Identity & Access Management | Must | FR-53 | [US-061](Identity%20%26%20Access/US-061%20Access%20Logs%20for%20Security%20Monitoring.md) |
| US-157 | Reset Forgotten Password by SMS | Job Seeker | Identity & Access | Identity & Access Management | Must | FR-156 | [US-157](Identity%20%26%20Access/US-157%20Reset%20Forgotten%20Password%20by%20SMS.md) |

### API Management (Generic)

#### Partner API Access

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-027 | Issue Partner API Key or Token | External Job Site | Partner API Access | API Management | Should | FR-23 | [US-027](Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md) |
| US-028 | Control Partner Access with IP Whitelist, Usage Limits and Expiry | MoL / PEF Administrator | Partner API Access | API Management | Should | FR-23 | [US-028](Partner%20API%20Access/US-028%20Control%20Partner%20Access%20with%20IP%20Whitelist%2C%20Usage%20Limits%20and%20Expiry.md) |
| US-117 | RESTful JSON Integration API | External Job Site | Partner API Access | API Management | Should | FR-110, FR-111 | [US-117](Partner%20API%20Access/US-117%20RESTful%20JSON%20Integration%20API.md) |
| US-118 | API Documentation with Examples and Testing Tools | External Job Site | Partner API Access | API Management | Should | FR-112 | [US-118](Partner%20API%20Access/US-118%20API%20Documentation%20with%20Examples%20and%20Testing%20Tools.md) |
| US-119 | OAuth 2.0 API Authentication | External Job Site | Partner API Access | API Management | Should | FR-113 | [US-119](Partner%20API%20Access/US-119%20OAuth%202.0%20API%20Authentication.md) |
| US-120 | API Versioning for Backward Compatibility | External Job Site | Partner API Access | API Management | Should | FR-114 | [US-120](Partner%20API%20Access/US-120%20API%20Versioning%20for%20Backward%20Compatibility.md) |

### Notification (Generic)

#### Notification

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-146 | Email Notifications for Important Events | Job Seeker | Notification | Notification | Must | FR-143 | [US-146](Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md) |
| US-147 | Customisable Email Templates | MoL / PEF Administrator | Notification | Notification | Must | FR-144 | [US-147](Notification/US-147%20Customisable%20Email%20Templates.md) |
| US-148 | Email Notification Preferences and Digest | Job Seeker | Notification | Notification | Must | FR-145, FR-146 | [US-148](Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md) |
| US-149 | Email Notification Log | MoL / PEF Administrator | Notification | Notification | Must | FR-147 | [US-149](Notification/US-149%20Email%20Notification%20Log.md) |
| US-150 | Anti-Spam Compliant Email | Job Seeker | Notification | Notification | Must | FR-148 | [US-150](Notification/US-150%20Anti-Spam%20Compliant%20Email.md) |
| US-151 | In-App Notification Centre and History | Job Seeker | Notification | Notification | Must | FR-149, FR-152 | [US-151](Notification/US-151%20In-App%20Notification%20Centre%20and%20History.md) |
| US-152 | Real-Time Notifications with Type Indicators | Job Seeker | Notification | Notification | Must | FR-150, FR-154 | [US-152](Notification/US-152%20Real-Time%20Notifications%20with%20Type%20Indicators.md) |
| US-154 | In-App Notification Preferences | Job Seeker | Notification | Notification | Must | FR-153 | [US-154](Notification/US-154%20In-App%20Notification%20Preferences.md) |
| US-155 | Mark, Delete and Act on Notifications | Job Seeker | Notification | Notification | Must | FR-155 | [US-155](Notification/US-155%20Mark%2C%20Delete%20and%20Act%20on%20Notifications.md) |
| US-156 | SMS for Registration Codes and Critical Updates | Job Seeker | Notification | Notification | Must | FR-156 | [US-156](Notification/US-156%20SMS%20for%20Registration%20Codes%20and%20Critical%20Updates.md) |
| US-158 | Opt In to SMS Notifications | Job Seeker | Notification | Notification | Must | FR-157 | [US-158](Notification/US-158%20Opt%20In%20to%20SMS%20Notifications.md) |
| US-159 | Limit SMS to Essential Communications | System | Notification | Notification | Must | FR-158 | [US-159](Notification/US-159%20Limit%20SMS%20to%20Essential%20Communications.md) |
| US-160 | Track and Log SMS Delivery | MoL / PEF Administrator | Notification | Notification | Must | FR-159 | [US-160](Notification/US-160%20Track%20and%20Log%20SMS%20Delivery.md) |
| US-161 | Telecom-Compliant SMS Messaging | System | Notification | Notification | Must | FR-160 | [US-161](Notification/US-161%20Telecom-Compliant%20SMS%20Messaging.md) |

### Content Management (Generic)

#### Content & Help Center

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-162 | Publish News Articles and Announcements | MoL / PEF Administrator | Content & Help Center | Content Management | Must | FR-161, FR-162 | [US-162](Content%20%26%20Help%20Center/US-162%20Publish%20News%20Articles%20and%20Announcements.md) |
| US-163 | Rich Text, Images and Embedded Media in Content | MoL / PEF Administrator | Content & Help Center | Content Management | Must | FR-163 | [US-163](Content%20%26%20Help%20Center/US-163%20Rich%20Text%2C%20Images%20and%20Embedded%20Media%20in%20Content.md) |
| US-164 | Categorise and Tag Content | MoL / PEF Administrator | Content & Help Center | Content Management | Must | FR-164 | [US-164](Content%20%26%20Help%20Center/US-164%20Categorise%20and%20Tag%20Content.md) |
| US-165 | Relevant News on My Dashboard | Job Seeker | Content & Help Center | Content Management | Must | FR-165 | [US-165](Content%20%26%20Help%20Center/US-165%20Relevant%20News%20on%20My%20Dashboard.md) |
| US-166 | Search the News Archive | Job Seeker | Content & Help Center | Content Management | Must | FR-166 | [US-166](Content%20%26%20Help%20Center/US-166%20Search%20the%20News%20Archive.md) |
| US-167 | FAQ and Help Centre by Topic and Role | Job Seeker | Content & Help Center | Content Management | Must | FR-167, FR-168 | [US-167](Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md) |
| US-168 | Laws, Regulations and Contract Types Library | Job Seeker | Content & Help Center | Content Management | Must | FR-167 | [US-168](Content%20%26%20Help%20Center/US-168%20Laws%2C%20Regulations%20and%20Contract%20Types%20Library.md) |
| US-169 | Search Help Content | Job Seeker | Content & Help Center | Content Management | Must | FR-169 | [US-169](Content%20%26%20Help%20Center/US-169%20Search%20Help%20Content.md) |
| US-170 | Context-Sensitive Help | Job Seeker | Content & Help Center | Content Management | Must | FR-170 | [US-170](Content%20%26%20Help%20Center/US-170%20Context-Sensitive%20Help.md) |
| US-171 | Update Help Content | MoL / PEF Administrator | Content & Help Center | Content Management | Must | FR-171 | [US-171](Content%20%26%20Help%20Center/US-171%20Update%20Help%20Content.md) |
| US-172 | Rate Help Content | Job Seeker | Content & Help Center | Content Management | Must | FR-172 | [US-172](Content%20%26%20Help%20Center/US-172%20Rate%20Help%20Content.md) |
| US-173 | Guided Tours for New Users | Job Seeker | Content & Help Center | Content Management | Must | FR-173 | [US-173](Content%20%26%20Help%20Center/US-173%20Guided%20Tours%20for%20New%20Users.md) |
| US-174 | Videos and Interactive Help Guides | Job Seeker | Content & Help Center | Content Management | Must | FR-174 | [US-174](Content%20%26%20Help%20Center/US-174%20Videos%20and%20Interactive%20Help%20Guides.md) |

### Reporting & BI Tooling (Generic)

#### Report Builder

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-138 | Power BI Reporting Integration | MoL / PEF Administrator | Report Builder | Reporting & BI Tooling | Should | FR-135 | [US-138](Report%20Builder/US-138%20Power%20BI%20Reporting%20Integration.md) |
| US-139 | Report Templates with Parameters | MoL / PEF Administrator | Report Builder | Reporting & BI Tooling | Should | FR-136 | [US-139](Report%20Builder/US-139%20Report%20Templates%20with%20Parameters.md) |
| US-140 | Reports as Tables, Charts and Visualisations | Government Official | Report Builder | Reporting & BI Tooling | Should | FR-137 | [US-140](Report%20Builder/US-140%20Reports%20as%20Tables%2C%20Charts%20and%20Visualisations.md) |
| US-141 | Schedule Recurring Reports with Automated Distribution | MoL / PEF Administrator | Report Builder | Reporting & BI Tooling | Should | FR-138 | [US-141](Report%20Builder/US-141%20Schedule%20Recurring%20Reports%20with%20Automated%20Distribution.md) |
| US-142 | Export Reports as PDF, Excel or CSV | Government Official | Report Builder | Reporting & BI Tooling | Should | FR-139 | [US-142](Report%20Builder/US-142%20Export%20Reports%20as%20PDF%2C%20Excel%20or%20CSV.md) |
| US-143 | Report Builder Interface | Government Official | Report Builder | Reporting & BI Tooling | Should | FR-140 | [US-143](Report%20Builder/US-143%20Report%20Builder%20Interface.md) |
| US-144 | Saved Report Library | Government Official | Report Builder | Reporting & BI Tooling | Should | FR-141 | [US-144](Report%20Builder/US-144%20Saved%20Report%20Library.md) |
| US-145 | Role-Based Report Access | MoL / PEF Administrator | Report Builder | Reporting & BI Tooling | Should | FR-142 | [US-145](Report%20Builder/US-145%20Role-Based%20Report%20Access.md) |

### Platform Monitoring (Generic)

#### System Performance Monitoring

| ID | Title | Actor | Bounded Context | Domain | Priority | FR IDs | File |
|---|---|---|---|---|---|---|---|
| US-132 | Technical Performance Metrics | MoL / PEF Administrator | System Performance Monitoring | Platform Monitoring | Should | FR-128, FR-131 | [US-132](System%20Performance%20Monitoring/US-132%20Technical%20Performance%20Metrics.md) |
| US-133 | Matching Algorithm Performance Metrics | MoL / PEF Administrator | System Performance Monitoring | Platform Monitoring | Should | FR-129 | [US-133](System%20Performance%20Monitoring/US-133%20Matching%20Algorithm%20Performance%20Metrics.md) |
| US-134 | System Usage Patterns | MoL / PEF Administrator | System Performance Monitoring | Platform Monitoring | Should | FR-130 | [US-134](System%20Performance%20Monitoring/US-134%20System%20Usage%20Patterns.md) |
| US-135 | System Health Dashboard | MoL / PEF Administrator | System Performance Monitoring | Platform Monitoring | Should | FR-132 | [US-135](System%20Performance%20Monitoring/US-135%20System%20Health%20Dashboard.md) |
| US-136 | Performance and Anomaly Alerts | MoL / PEF Administrator | System Performance Monitoring | Platform Monitoring | Should | FR-133 | [US-136](System%20Performance%20Monitoring/US-136%20Performance%20and%20Anomaly%20Alerts.md) |
| US-137 | Historical Performance Data for Capacity Planning | MoL / PEF Administrator | System Performance Monitoring | Platform Monitoring | Should | FR-134 | [US-137](System%20Performance%20Monitoring/US-137%20Historical%20Performance%20Data%20for%20Capacity%20Planning.md) |

## Coverage Check

Every functional requirement from FR-01 to FR-174 is covered by at least one story. FR-47 and FR-48 are empty in the SRS. Uncovered requirements: none.

| FR ID | SRS verb | Stories | Status |
|---|---|---|---|
| FR-01 | SHALL | US-001 | covered |
| FR-02 | SHALL | US-002 | covered |
| FR-03 | SHALL | US-001, US-003, US-004 | covered |
| FR-04 | SHALL | US-005 | covered |
| FR-05 | SHALL | US-006 | covered |
| FR-06 | SHALL | US-007 | covered |
| FR-07 | SHALL | US-008 | covered |
| FR-08 | SHALL | US-009 | covered |
| FR-09 | SHALL | US-010 | covered |
| FR-10 | SHALL | US-011, US-012 | covered |
| FR-11 | SHALL | US-013 | covered |
| FR-12 | SHALL | US-014 | covered |
| FR-13 | SHALL | US-015, US-017 | covered |
| FR-14 | SHALL | US-016 | covered |
| FR-15 | SHALL | US-018 | covered |
| FR-16 | SHALL | US-019 | covered |
| FR-17 | SHALL | US-020 | covered |
| FR-18 | SHALL | US-021 | covered |
| FR-19 | SHALL | US-022, US-023 | covered |
| FR-20 | SHALL | US-024, US-025 | covered |
| FR-21 | SHALL | US-023 | covered |
| FR-22 | SHALL | US-026 | covered |
| FR-23 | SHOULD | US-027, US-028 | covered |
| FR-24 | SHOULD | US-029 | covered |
| FR-25 | SHALL | US-031 | covered |
| FR-26 | SHOULD | US-032 | covered |
| FR-27 | SHOULD | US-030 | covered |
| FR-28 | SHOULD | US-033 | covered |
| FR-29 | SHOULD | US-029 | covered |
| FR-30 | SHALL | US-034 | covered |
| FR-31 | SHOULD | US-035 | covered |
| FR-32 | SHOULD | US-036 | covered |
| FR-33 | SHOULD | US-037 | covered |
| FR-34 | SHOULD | US-038 | covered |
| FR-35 | SHOULD | US-039 | covered |
| FR-36 | SHOULD | US-040 | covered |
| FR-37 | SHALL | US-041 | covered |
| FR-38 | SHALL | US-042 | covered |
| FR-39 | SHALL | US-041, US-043, US-044 | covered |
| FR-40 | SHALL | US-045, US-046 | covered |
| FR-41 | SHALL | US-047 | covered |
| FR-42 | SHALL | US-048 | covered |
| FR-43 | SHALL | US-049 | covered |
| FR-44 | SHALL | US-050 | covered |
| FR-45 | SHALL | US-051, US-052 | covered |
| FR-46 | SHALL | US-053, US-054 | covered |
| FR-47 | - | (empty in the SRS) | not applicable |
| FR-48 | - | (empty in the SRS) | not applicable |
| FR-49 | SHALL | US-055, US-056, US-057 | covered |
| FR-50 | SHALL | US-058 | covered |
| FR-51 | SHALL | US-059 | covered |
| FR-52 | SHALL | US-060 | covered |
| FR-53 | SHALL | US-061 | covered |
| FR-54 | SHALL | US-062 | covered |
| FR-55 | SHALL | US-062, US-063, US-064, US-065 | covered |
| FR-56 | SHALL | US-066, US-067 | covered |
| FR-57 | SHALL | US-068, US-069 | covered |
| FR-58 | SHALL | US-070 | covered |
| FR-59 | SHALL | US-071 | covered |
| FR-60 | SHALL | US-071, US-072 | covered |
| FR-61 | SHALL | US-073 | covered |
| FR-62 | SHALL | US-074, US-075 | covered |
| FR-63 | SHALL | US-076, US-077 | covered |
| FR-64 | SHALL | US-080 | covered |
| FR-65 | SHALL | US-081 | covered |
| FR-66 | SHALL | US-080, US-081 | covered |
| FR-67 | SHALL | US-082 | covered |
| FR-68 | SHALL | US-082 | covered |
| FR-69 | SHALL | US-083 | covered |
| FR-70 | SHALL | US-084 | covered |
| FR-71 | SHALL | US-084 | covered |
| FR-72 | SHALL | US-085 | covered |
| FR-73 | SHALL | US-086, US-092 | covered |
| FR-74 | SHALL | US-086 | covered |
| FR-75 | SHALL | US-087 | covered |
| FR-76 | SHALL | US-088 | covered |
| FR-77 | SHALL | US-088, US-089 | covered |
| FR-78 | SHALL | US-090 | covered |
| FR-79 | SHALL | US-006 | covered |
| FR-80 | SHALL | US-006 | covered |
| FR-81 | SHALL | US-091 | covered |
| FR-82 | SHALL | US-092 | covered |
| FR-83 | SHALL | US-093 | covered |
| FR-84 | SHALL | US-094 | covered |
| FR-85 | SHALL | US-095 | covered |
| FR-86 | SHALL | US-098 | covered |
| FR-87 | SHALL | US-096 | covered |
| FR-88 | SHALL | US-097 | covered |
| FR-89 | SHALL | US-095 | covered |
| FR-90 | SHALL | US-098 | covered |
| FR-91 | SHALL | US-099 | covered |
| FR-92 | SHALL | US-100 | covered |
| FR-93 | SHALL | US-101 | covered |
| FR-94 | SHALL | US-102 | covered |
| FR-95 | SHALL | US-103 | covered |
| FR-96 | SHALL | US-104 | covered |
| FR-97 | SHALL | US-105 | covered |
| FR-98 | SHOULD | US-035 | covered |
| FR-99 | SHOULD | US-106 | covered |
| FR-100 | SHOULD | US-107, US-108 | covered |
| FR-101 | SHOULD | US-109 | covered |
| FR-102 | SHOULD | US-110 | covered |
| FR-103 | SHOULD | US-111 | covered |
| FR-104 | SHOULD | US-112 | covered |
| FR-105 | SHOULD | US-112 | covered |
| FR-106 | SHOULD | US-113 | covered |
| FR-107 | SHOULD | US-114 | covered |
| FR-108 | SHOULD | US-115 | covered |
| FR-109 | SHOULD | US-116 | covered |
| FR-110 | SHOULD | US-117 | covered |
| FR-111 | SHOULD | US-117 | covered |
| FR-112 | SHOULD | US-118 | covered |
| FR-113 | SHOULD | US-119 | covered |
| FR-114 | SHOULD | US-120 | covered |
| FR-115 | SHALL | US-121, US-122 | covered |
| FR-116 | SHALL | US-121 | covered |
| FR-117 | SHALL | US-122 | covered |
| FR-118 | SHALL | US-123 | covered |
| FR-119 | SHOULD | US-124 | covered |
| FR-120 | SHOULD | US-125 | covered |
| FR-121 | SHOULD | US-125 | covered |
| FR-122 | SHOULD | US-126 | covered |
| FR-123 | SHOULD | US-127 | covered |
| FR-124 | SHOULD | US-128 | covered |
| FR-125 | SHOULD | US-129 | covered |
| FR-126 | SHOULD | US-130 | covered |
| FR-127 | SHOULD | US-131 | covered |
| FR-128 | SHOULD | US-132 | covered |
| FR-129 | SHOULD | US-133 | covered |
| FR-130 | SHOULD | US-134 | covered |
| FR-131 | SHOULD | US-132 | covered |
| FR-132 | SHOULD | US-135 | covered |
| FR-133 | SHOULD | US-136 | covered |
| FR-134 | SHOULD | US-137 | covered |
| FR-135 | SHOULD | US-138 | covered |
| FR-136 | SHOULD | US-139 | covered |
| FR-137 | SHOULD | US-140 | covered |
| FR-138 | SHOULD | US-141 | covered |
| FR-139 | SHOULD | US-142 | covered |
| FR-140 | SHOULD | US-143 | covered |
| FR-141 | SHOULD | US-144 | covered |
| FR-142 | SHOULD | US-145 | covered |
| FR-143 | SHALL | US-146 | covered |
| FR-144 | SHALL | US-147 | covered |
| FR-145 | SHALL | US-148 | covered |
| FR-146 | SHALL | US-148 | covered |
| FR-147 | SHALL | US-149 | covered |
| FR-148 | SHALL | US-150 | covered |
| FR-149 | SHALL | US-151 | covered |
| FR-150 | SHALL | US-152 | covered |
| FR-151 | SHALL | US-153 | covered |
| FR-152 | SHALL | US-151 | covered |
| FR-153 | SHALL | US-154 | covered |
| FR-154 | SHALL | US-152 | covered |
| FR-155 | SHALL | US-155 | covered |
| FR-156 | SHALL | US-156, US-157 | covered |
| FR-157 | SHALL | US-158 | covered |
| FR-158 | SHALL | US-159 | covered |
| FR-159 | SHALL | US-160 | covered |
| FR-160 | SHALL | US-161 | covered |
| FR-161 | SHALL | US-162 | covered |
| FR-162 | SHALL | US-162 | covered |
| FR-163 | SHALL | US-163 | covered |
| FR-164 | SHALL | US-164 | covered |
| FR-165 | SHALL | US-165 | covered |
| FR-166 | SHALL | US-166 | covered |
| FR-167 | SHALL | US-167, US-168 | covered |
| FR-168 | SHALL | US-167 | covered |
| FR-169 | SHALL | US-169 | covered |
| FR-170 | SHALL | US-170 | covered |
| FR-171 | SHALL | US-171 | covered |
| FR-172 | SHALL | US-172 | covered |
| FR-173 | SHALL | US-173 | covered |
| FR-174 | SHALL | US-174 | covered |
