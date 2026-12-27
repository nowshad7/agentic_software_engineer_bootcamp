# US-084 Calculate Match Score

| Field | Value |
|---|---|
| ID | US-084 |
| Title | Calculate Match Score |
| Actor | System |
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-70, FR-71 |

## Story

As the System, I want to calculate a match score between each job seeker and each job posting from at least skill overlap, education match, training match, location match, experience range and salary expectation range, so that job seekers are connected with relevant job opportunities.

## Acceptance Criteria

1. **All six criteria used**
   - **Given** a job seeker profile and an active job posting
   - **When** the match score is calculated
   - **Then** skill overlap, education match, training match, location match, experience range and salary expectation range all contribute to it
2. **Score as a percentage**
   - **Given** a match score has been calculated
   - **When** it is shown to a user
   - **Then** it is shown as a match percentage from 0% to 100%
3. **Better fit scores higher**
   - **Given** two job seekers differ only in that one has all the required skills and the other has none
   - **When** both are scored against the job
   - **Then** the one with all the required skills has the higher score
4. **Recalculated on change**
   - **Given** a profile or an active job posting changes
   - **When** matching next runs
   - **Then** the affected scores are recalculated

## SRS Traceability

- **FR-70** (SHALL): “The system SHALL implement AI-driven matching algorithms to connect job seekers with relevant job opportunities.”
- **FR-71** (SHALL): “The system SHALL use a scoring algorithm to calculate a match score between job seekers and job postings minimally based on the following criteria: Skill overlap; Education match; Training match; Location match; Experience range; Salary expectation range”

## Notes

- Assumption: the score is shown as a percentage, since FR-75 and FR-76 speak of match percentage.
- Open question: whether scores are recalculated immediately or on a schedule.
- FR-71 says "minimally": more criteria may be added later.
- Depends on: [US-092 Standardise Skills from CVs](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md), [US-086 Analyse Job Descriptions for Key Attributes](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md).
- Needed by: [US-008 Edit Profile at Any Time](../Job%20Seeker%20Profile/US-008%20Edit%20Profile%20at%20Any%20Time.md), [US-037 Integration Usage Statistics](../Partner%20Job%20Integration/US-037%20Integration%20Usage%20Statistics.md), [US-076 Rank and Sort Search Results](../Job%20Search%20%26%20Discovery/US-076%20Rank%20and%20Sort%20Search%20Results.md), [US-085 Top-Matching Candidate Shortlist per Job](../Matching/US-085%20Top-Matching%20Candidate%20Shortlist%20per%20Job.md), [US-087 Minimum Match Threshold](../Matching/US-087%20Minimum%20Match%20Threshold.md), [US-088 Ranked Matching Jobs for Job Seeker](../Matching/US-088%20Ranked%20Matching%20Jobs%20for%20Job%20Seeker.md), [US-089 Reverse Match of Job Seekers for a Posting](../Matching/US-089%20Reverse%20Match%20of%20Job%20Seekers%20for%20a%20Posting.md), [US-090 Configure Matching Factor Weights](../Matching/US-090%20Configure%20Matching%20Factor%20Weights.md), [US-133 Matching Algorithm Performance Metrics](../System%20Performance%20Monitoring/US-133%20Matching%20Algorithm%20Performance%20Metrics.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
