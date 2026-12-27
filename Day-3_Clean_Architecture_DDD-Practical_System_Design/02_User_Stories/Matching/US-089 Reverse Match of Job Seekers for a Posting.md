# US-089 Reverse Match of Job Seekers for a Posting

| Field | Value |
|---|---|
| ID | US-089 |
| Title | Reverse Match of Job Seekers for a Posting |
| Actor | Employer |
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-77 |

## Story

As an Employer, I want reverse matches: a ranked list of suitable job seekers for each of my postings, so that matching works for me as well as for job seekers.

## Acceptance Criteria

1. **Ranked job seekers**
   - **Given** my posting is active
   - **When** I open its matches
   - **Then** suitable job seekers are listed by match percentage, highest first
2. **Threshold applies**
   - **Given** the minimum match threshold is set
   - **When** I open the matches
   - **Then** no job seeker below the threshold is listed

## SRS Traceability

- **FR-77** (SHALL): “The system SHALL support two-way matching, where job seekers receive ranked job opportunities based on match percentage, and employers receive reverse matches with ranked lists of suitable job seekers for their postings.”

## Notes

- Depends on: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-087 Minimum Match Threshold](../Matching/US-087%20Minimum%20Match%20Threshold.md), [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).
- Needed by: [US-025 View Matched Job Seekers and Build Shortlists](../Employer%20Account%20%26%20Company%20Profile/US-025%20View%20Matched%20Job%20Seekers%20and%20Build%20Shortlists.md), [US-098 Candidate Recommendations for a Job Posting](../Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
