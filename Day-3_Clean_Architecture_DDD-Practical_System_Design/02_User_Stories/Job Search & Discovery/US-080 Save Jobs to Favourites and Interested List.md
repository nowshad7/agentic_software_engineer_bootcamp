# US-080 Save Jobs to Favourites and Interested List

| Field | Value |
|---|---|
| ID | US-080 |
| Title | Save Jobs to Favourites and Interested List |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-64, FR-66 |

## Story

As a Job Seeker, I want to save jobs I am interested in with a favourites (heart) button that adds them to my "Interested List", so that I can come back to them later.

## Acceptance Criteria

1. **Add**
   - **Given** I am signed in and viewing a job
   - **When** I press the heart button
   - **Then** the job is added to my Interested List and the heart shows as selected
2. **Remove**
   - **Given** a job is on my Interested List
   - **When** I press the heart button again
   - **Then** the job is removed from my Interested List
3. **View the list**
   - **Given** I have saved jobs
   - **When** I open my Interested List
   - **Then** the saved jobs are listed with their current status

## SRS Traceability

- **FR-64** (SHALL): “The system SHALL also include a favorites feature (e.g., heart button ) for users to save jobs of interest.”
- **FR-66** (SHALL): “The system SHALL allow job seekers to bookmark and save jobs by adding them to an “Interested List ”, and to save custom search filters for future use.”

## Notes

- FR-64 (favourites) and FR-66 (bookmark to Interested List) are treated as one feature.
- Depends on: [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).
- Needed by: [US-097 Content-Based Job Recommendations](../Recommendation/US-097%20Content-Based%20Job%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
