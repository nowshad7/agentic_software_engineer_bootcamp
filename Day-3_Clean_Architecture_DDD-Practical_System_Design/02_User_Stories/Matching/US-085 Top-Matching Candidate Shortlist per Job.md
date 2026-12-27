# US-085 Top-Matching Candidate Shortlist per Job

| Field | Value |
|---|---|
| ID | US-085 |
| Title | Top-Matching Candidate Shortlist per Job |
| Actor | Employer |
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-72 |

## Story

As an Employer, I want a generated shortlist of the top-matching candidates (for example the top 100) for each job posting, so that I can start my selection from the strongest candidates.

## Acceptance Criteria

1. **Shortlist generated**
   - **Given** my job posting is active and has matches
   - **When** I open its shortlist
   - **Then** the top-matching candidates, up to the configured size (for example 100), are listed by match score
2. **Fewer candidates**
   - **Given** only 30 job seekers match above the threshold
   - **When** I open the shortlist
   - **Then** all 30 are listed
3. **Privacy respected**
   - **Given** a matching job seeker has a private profile
   - **When** the shortlist is generated
   - **Then** that job seeker is not included

## SRS Traceability

- **FR-72** (SHALL): “The system SHALL generate shortlists of top-matching candidates (e.g., top 100) for each job posting to assist employers in the selection process.”

## Notes

- Assumption: the shortlist size (100 in the SRS example) is configurable.
- Depends on: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-087 Minimum Match Threshold](../Matching/US-087%20Minimum%20Match%20Threshold.md), [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).
- Needed by: [US-025 View Matched Job Seekers and Build Shortlists](../Employer%20Account%20%26%20Company%20Profile/US-025%20View%20Matched%20Job%20Seekers%20and%20Build%20Shortlists.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
