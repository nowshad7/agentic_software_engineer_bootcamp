# US-104 Save Candidates to a Talent Pool

| Field | Value |
|---|---|
| ID | US-104 |
| Title | Save Candidates to a Talent Pool |
| Actor | Employer |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-96 |

## Story

As an Employer, I want to save promising candidates to talent pools (add to shortlist) for future opportunities, so that I can contact them when a suitable job opens.

## Acceptance Criteria

1. **Save**
   - **Given** I see a promising candidate
   - **When** I add them to a talent pool
   - **Then** they appear in that talent pool
2. **Reuse**
   - **Given** I have a talent pool
   - **When** I open it while managing a new posting
   - **Then** I can review the saved candidates for it
3. **Privacy change**
   - **Given** a saved candidate sets their profile to private
   - **When** I open the talent pool
   - **Then** their profile details are no longer shown

## SRS Traceability

- **FR-96** (SHALL): “The system SHALL allow employers to save promising candidates to talent pools for future opportunities (add to shortlist).”

## Notes

- Assumption: privacy changes apply to candidates already saved.
- Depends on: [US-098 Candidate Recommendations for a Job Posting](../Recommendation/US-098%20Candidate%20Recommendations%20for%20a%20Job%20Posting.md), [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
