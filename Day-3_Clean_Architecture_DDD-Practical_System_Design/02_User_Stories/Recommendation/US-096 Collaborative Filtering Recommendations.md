# US-096 Collaborative Filtering Recommendations

| Field | Value |
|---|---|
| ID | US-096 |
| Title | Collaborative Filtering Recommendations |
| Actor | System |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-87 |

## Story

As the System, I want to recommend jobs using collaborative filtering based on similar users' behaviour and preferences, so that job seekers discover jobs that people like them found useful.

## Acceptance Criteria

1. **Similar users**
   - **Given** job seekers with profiles like mine saved or viewed a job
   - **When** my recommendations are generated
   - **Then** that job can be recommended to me
2. **No behaviour yet**
   - **Given** there is not yet enough behaviour data
   - **When** recommendations are generated
   - **Then** they fall back to profile-based recommendations

## SRS Traceability

- **FR-87** (SHALL): “The system SHALL use collaborative filtering to recommend jobs based on similar user behaviors and preferences.”

## Notes

- Assumption: cold-start fallback to profile-based recommendations.
- Depends on: [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md), [US-095 Personalised Job Recommendations](../Recommendation/US-095%20Personalised%20Job%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
