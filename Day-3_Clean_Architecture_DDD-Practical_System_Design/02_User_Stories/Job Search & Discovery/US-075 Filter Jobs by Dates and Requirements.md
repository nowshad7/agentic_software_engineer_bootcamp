# US-075 Filter Jobs by Dates and Requirements

| Field | Value |
|---|---|
| ID | US-075 |
| Title | Filter Jobs by Dates and Requirements |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-62 |

## Story

As a Job Seeker, I want to filter jobs by date posted, application deadline and job-specific requirements (skills, education, training, years of experience), so that I find new jobs that I qualify for and can still apply to.

## Acceptance Criteria

1. **Date posted**
   - **Given** I am on the search page
   - **When** I filter by jobs posted in the last 7 days
   - **Then** only jobs posted in that period are listed
2. **Application deadline**
   - **Given** I am on the search page
   - **When** I filter by deadline after a date
   - **Then** only jobs with a later deadline are listed
3. **Requirements**
   - **Given** I am on the search page
   - **When** I filter by a skill, an education level, a training and years of experience
   - **Then** only jobs whose requirements fit those values are listed

## SRS Traceability

- **FR-62** (SHALL): “The system SHALL provide a search engine with advanced filtering capabilities, allowing job seekers to search for jobs using the following criteria: Keywords (text); Location; Salary range; Employment type; Date posted; Application deadline; Job-specific requirements (e.g., skills, education, training, years of experience); Company sector/industry (e.g., IT, Health, NGO, Construction)”

## Notes

- Depends on: [US-071 Basic Keyword Job Search](../Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
