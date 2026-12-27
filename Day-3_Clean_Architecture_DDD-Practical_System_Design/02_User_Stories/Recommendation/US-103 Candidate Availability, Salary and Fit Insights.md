# US-103 Candidate Availability, Salary and Fit Insights

| Field | Value |
|---|---|
| ID | US-103 |
| Title | Candidate Availability, Salary and Fit Insights |
| Actor | Employer |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-95 |

## Story

As an Employer, I want insights on each candidate's availability, salary expectations and potential fit, so that I can decide whom to contact.

## Acceptance Criteria

1. **Insights shown**
   - **Given** I look at a recommended candidate
   - **When** I open the insights
   - **Then** I see their availability, salary expectations and potential fit
2. **Missing data**
   - **Given** a candidate has not given a salary expectation
   - **When** I open the insights
   - **Then** salary expectation shows as not provided

## SRS Traceability

- **FR-95** (SHALL): “The system SHALL provide insights on candidate availability, salary expectations, and potential fit.”

## Notes

- Open question: how availability is captured on the job seeker profile is not stated.
- Depends on: [US-098 Candidate Recommendations for a Job Posting](../Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md), [US-010 Set Job Preferences](../Job%20Seeker%20Profile/US-010%20Set%20Job%20Preferences.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
