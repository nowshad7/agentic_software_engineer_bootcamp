# US-099 Candidate Ranking with Strengths and Gaps

| Field | Value |
|---|---|
| ID | US-099 |
| Title | Candidate Ranking with Strengths and Gaps |
| Actor | Employer |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-91 |

## Story

As an Employer, I want recommended candidates ranked by match quality, with each candidate's strengths and potential gaps highlighted, so that I can judge each candidate quickly.

## Acceptance Criteria

1. **Ranked**
   - **Given** I have candidate recommendations
   - **When** I open them
   - **Then** they are ordered by match quality, best first
2. **Strengths and gaps**
   - **Given** I look at a recommended candidate
   - **When** I open the details
   - **Then** the requirements they meet are shown as strengths and the ones they miss as potential gaps

## SRS Traceability

- **FR-91** (SHALL): “The system SHALL rank candidates based on match quality, highlighting the strengths and potential gaps of each candidate.”

## Notes

- Depends on: [US-098 Candidate Recommendations for a Job Posting](../Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
