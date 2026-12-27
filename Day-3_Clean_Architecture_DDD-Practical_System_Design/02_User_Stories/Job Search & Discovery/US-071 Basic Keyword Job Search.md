# US-071 Basic Keyword Job Search

| Field | Value |
|---|---|
| ID | US-071 |
| Title | Basic Keyword Job Search |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-59, FR-60 |

## Story

As a Job Seeker, I want to search for jobs by a single keyword, so that I can find relevant opportunities quickly.

## Acceptance Criteria

1. **Keyword match**
   - **Given** there are active jobs
   - **When** I search for "accountant"
   - **Then** jobs relevant to that keyword are listed
2. **No results**
   - **Given** no job matches my keyword
   - **When** I search
   - **Then** I am told there are no results and offered advanced search
3. **Only visible jobs**
   - **Given** some jobs are expired, archived or private
   - **When** I search
   - **Then** those jobs are not in the results

## SRS Traceability

- **FR-59** (SHALL): “The system SHALL provide a comprehensive search interface for job seekers to find relevant opportunities.”
- **FR-60** (SHALL): “The search interface SHALL support both basic (search by single keyword) and advanced search modes based on employer-defined attributes.”

## Notes

- Depends on: [US-069 Set Job Posting Visibility](../Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md).
- Needed by: [US-072 Advanced Job Search by Employer-Defined Attributes](../Job%20Search%20%26%20Discovery/US-072%20Advanced%20Job%20Search%20by%20Employer-Defined%20Attributes.md), [US-073 Semantic Job Search](../Job%20Search%20%26%20Discovery/US-073%20Semantic%20Job%20Search.md), [US-074 Filter Jobs by Location, Salary, Type and Sector](../Job%20Search%20%26%20Discovery/US-074%20Filter%20Jobs%20by%20Location%2C%20Salary%2C%20Type%20and%20Sector.md), [US-075 Filter Jobs by Dates and Requirements](../Job%20Search%20%26%20Discovery/US-075%20Filter%20Jobs%20by%20Dates%20and%20Requirements.md), [US-076 Rank and Sort Search Results](../Job%20Search%20%26%20Discovery/US-076%20Rank%20and%20Sort%20Search%20Results.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
