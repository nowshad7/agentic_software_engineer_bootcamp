# US-101 Search the Candidate Database

| Field | Value |
|---|---|
| ID | US-101 |
| Title | Search the Candidate Database |
| Actor | Employer |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-93 |

## Story

As an Employer, I want to search the candidate database with advanced filters, so that I can look for candidates beyond those recommended.

## Acceptance Criteria

1. **Filtered search**
   - **Given** I am a signed-in employer
   - **When** I search candidates by skill, education, location and years of experience
   - **Then** matching candidates are listed
2. **Privacy respected**
   - **Given** a job seeker's profile is private
   - **When** I search
   - **Then** that job seeker is not in the results

## SRS Traceability

- **FR-93** (SHALL): “The system SHALL allow employers to search the candidate database using advanced filtering options.”

## Notes

- Assumption: filter fields mirror the job seeker profile fields; the SRS says only "advanced filtering options".
- Depends on: [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md), [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-122 Track Employer Activity](../Activity%20Tracking/US-122%20Track%20Employer%20Activity.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
