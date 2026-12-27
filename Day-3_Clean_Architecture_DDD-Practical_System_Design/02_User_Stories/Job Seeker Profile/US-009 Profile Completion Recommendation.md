# US-009 Profile Completion Recommendation

| Field | Value |
|---|---|
| ID | US-009 |
| Title | Profile Completion Recommendation |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-08 |

## Story

As a Job Seeker, I want to be encouraged to complete my profile and to explore opportunities that fit my broader skills, interests and experiences beyond formal education and training, so that I get better matches and see options I might not have thought of.

## Acceptance Criteria

1. **Incomplete profile**
   - **Given** my profile has empty sections
   - **When** I open my dashboard
   - **Then** a recommendation names the sections still to complete
2. **Complete profile**
   - **Given** every profile section is filled
   - **When** I open my dashboard
   - **Then** no completion recommendation is shown
3. **Broader opportunities**
   - **Given** my profile lists skills, interests or experiences outside my formal education and training
   - **When** I open my dashboard
   - **Then** I am shown opportunities aligned with those skills, interests and experiences

## SRS Traceability

- **FR-08** (SHALL): “The system SHALL provide a recommendation to encourage job seekers to complete their profiles and to explore opportunities aligned with their broader skills, interests, and experiences beyond formal education and training.”

## Notes

- Open question: how profile completeness is measured (for example a percentage) is not stated.
- Depends on: [US-007 Build Profile with Stepwise Form](../Job%20Seeker%20Profile/US-007%20Build%20Profile%20with%20Stepwise%20Form.md), [US-095 Personalised Job Recommendations](../Recommendation/US-095%20Personalised%20Job%20Recommendations.md).
- Needed by: [US-077 Recommended Jobs on Login](../Recommendation/US-077%20Recommended%20Jobs%20on%20Login.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
