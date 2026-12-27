# US-097 Content-Based Job Recommendations

| Field | Value |
|---|---|
| ID | US-097 |
| Title | Content-Based Job Recommendations |
| Actor | Job Seeker |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-88 |

## Story

As a Job Seeker, I want jobs similar to those I have shown interest in to be recommended to me, so that I see more of what I like.

## Acceptance Criteria

1. **Similar to my interests**
   - **Given** I added a data entry job to my Interested List
   - **When** my recommendations are generated
   - **Then** other data entry jobs are recommended
2. **Interest signals**
   - **Given** I view, save or search for jobs
   - **When** my interest is recorded
   - **Then** it is used as input to content-based filtering

## SRS Traceability

- **FR-88** (SHALL): “The system SHALL incorporate content-based filtering to recommend jobs similar to those the user has shown interest in.”

## Notes

- Depends on: [US-080 Save Jobs to Favourites and Interested List](../Job%20Search%20%26%20Discovery/US-080%20Save%20Jobs%20to%20Favourites%20and%20Interested%20List.md), [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
