# US-100 Minimum Qualification Threshold for Candidates

| Field | Value |
|---|---|
| ID | US-100 |
| Title | Minimum Qualification Threshold for Candidates |
| Actor | Employer |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-92 |

## Story

As an Employer, I want to set minimum qualification thresholds that filter candidates automatically, so that I only review candidates who meet my minimum bar.

## Acceptance Criteria

1. **Set a threshold**
   - **Given** I manage a posting
   - **When** I set a minimum qualification such as a bachelor's degree
   - **Then** the threshold is saved for that posting
2. **Automatic filtering**
   - **Given** a threshold is set
   - **When** candidates are recommended
   - **Then** candidates below the threshold are filtered out

## SRS Traceability

- **FR-92** (SHALL): “The system SHALL allow employers to set minimum qualification thresholds for automatic candidate filtering.”

## Notes

- Open question: which qualifications can be thresholds (education, experience years, match score) is not stated.
- Depends on: [US-098 Candidate Recommendations for a Job Posting](../Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
