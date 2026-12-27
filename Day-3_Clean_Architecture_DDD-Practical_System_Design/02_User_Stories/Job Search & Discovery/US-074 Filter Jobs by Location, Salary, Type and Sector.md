# US-074 Filter Jobs by Location, Salary, Type and Sector

| Field | Value |
|---|---|
| ID | US-074 |
| Title | Filter Jobs by Location, Salary, Type and Sector |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-62 |

## Story

As a Job Seeker, I want to filter jobs by keywords, location, salary range, employment type and company sector/industry, so that I see only jobs that fit my situation.

## Acceptance Criteria

1. **Location and salary**
   - **Given** I am on the search page
   - **When** I filter by location Nablus and a salary range
   - **Then** only jobs in Nablus within that salary range are listed
2. **Employment type**
   - **Given** I am on the search page
   - **When** I filter by part-time
   - **Then** only part-time jobs are listed
3. **Sector**
   - **Given** I am on the search page
   - **When** I filter by sector such as IT, Health, NGO or Construction
   - **Then** only jobs from companies in that sector are listed
4. **Clear filters**
   - **Given** filters are applied
   - **When** I clear them
   - **Then** results return to the unfiltered list

## SRS Traceability

- **FR-62** (SHALL): “The system SHALL provide a search engine with advanced filtering capabilities, allowing job seekers to search for jobs using the following criteria: Keywords (text); Location; Salary range; Employment type; Date posted; Application deadline; Job-specific requirements (e.g., skills, education, training, years of experience); Company sector/industry (e.g., IT, Health, NGO, Construction)”

## Notes

- Depends on: [US-071 Basic Keyword Job Search](../Job%20Search%20%26%20Discovery/US-071%20Basic%20Keyword%20Job%20Search.md).
- Needed by: [US-081 Save Searches with New-Job Alerts](../Job%20Search%20%26%20Discovery/US-081%20Save%20Searches%20with%20New-Job%20Alerts.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
