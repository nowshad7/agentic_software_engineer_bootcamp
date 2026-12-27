# US-088 Ranked Matching Jobs for Job Seeker

| Field | Value |
|---|---|
| ID | US-088 |
| Title | Ranked Matching Jobs for Job Seeker |
| Actor | Job Seeker |
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-76, FR-77 |

## Story

As a Job Seeker, I want to see job postings ranked by my individual match percentage, most relevant first, so that I look at the best opportunities first.

## Acceptance Criteria

1. **Ranked list**
   - **Given** I have matches at 85%, 70% and 62%
   - **When** I open my matching jobs
   - **Then** they are listed in the order 85%, 70%, 62%
2. **Match percentage shown**
   - **Given** I see a matching job
   - **When** I look at it
   - **Then** its match percentage is shown

## SRS Traceability

- **FR-76** (SHALL): “The system SHALL rank/order job postings for each job seeker based on their individual match percentage, displaying the most relevant opportunities first.”
- **FR-77** (SHALL): “The system SHALL support two-way matching, where job seekers receive ranked job opportunities based on match percentage, and employers receive reverse matches with ranked lists of suitable job seekers for their postings.”

## Notes

- Depends on: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-087 Minimum Match Threshold](../Matching/US-087%20Minimum%20Match%20Threshold.md).
- Needed by: [US-095 Personalised Job Recommendations](../Recommendation/US-095%20Personalised%20Job%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
