# US-010 Set Job Preferences

| Field | Value |
|---|---|
| ID | US-010 |
| Title | Set Job Preferences |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-09 |

## Story

As a Job Seeker, I want to set my job preferences: job type, industry, location, salary expectations and work arrangements, so that the jobs I am matched and recommended fit what I am looking for.

## Acceptance Criteria

1. **Save preferences**
   - **Given** I am signed in as a job seeker
   - **When** I set job type, industry, location, salary expectation and work arrangement and save
   - **Then** the preferences are stored on my profile
2. **Preferences drive recommendations**
   - **Given** my preferred location is Ramallah and my work arrangement is Online
   - **When** I view my recommended jobs
   - **Then** location, salary expectation and work arrangement are taken into account
3. **Change preferences**
   - **Given** I have saved preferences
   - **When** I change any of them
   - **Then** the new values replace the old ones

## SRS Traceability

- **FR-09** (SHALL): “The system SHALL allow job seekers to set job preferences including job type, industry, location, salary expectations, and work arrangements.”

## Notes

- The Preferences step of the stepwise form (FR-06) collects a subset of these fields.
- Depends on: [US-007 Build Profile with Stepwise Form](../Job%20Seeker%20Profile/US-007%20Build%20Profile%20with%20Stepwise%20Form.md).
- Needed by: [US-095 Personalised Job Recommendations](../Recommendation/US-095%20Personalised%20Job%20Recommendations.md), [US-103 Candidate Availability, Salary and Fit Insights](../Recommendation/US-103%20Candidate%20Availability%2C%20Salary%20and%20Fit%20Insights.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
