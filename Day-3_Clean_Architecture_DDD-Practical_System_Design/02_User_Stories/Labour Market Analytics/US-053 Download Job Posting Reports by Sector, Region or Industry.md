# US-053 Download Job Posting Reports by Sector, Region or Industry

| Field | Value |
|---|---|
| ID | US-053 |
| Title | Download Job Posting Reports by Sector, Region or Industry |
| Actor | MoL / PEF Administrator |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-46 |

## Story

As a MoL / PEF Administrator, I want to download reports on job postings by sector, region or industry, so that I can see where jobs are offered.

## Acceptance Criteria

1. **Download by dimension**
   - **Given** there are job postings
   - **When** I request a job posting report by sector, region or industry
   - **Then** the report lists posting counts for each value of the chosen dimension
2. **Download**
   - **Given** the report is shown
   - **When** I download it
   - **Then** I receive a file with the same figures

## SRS Traceability

- **FR-46** (SHALL): “The system SHALL provide comprehensive statistics and reporting features, allowing administrators to download reports on job postings by sector, region, or industry; user registrations; top searches from both job seekers and employers; user interactions with job offers; and overall system metrics.”

## Notes

- Assumption: download formats follow FR-139 (PDF, Excel, CSV).
- Depends on: [US-142 Export Reports as PDF, Excel or CSV](../Report%20Builder/US-142%20Export%20Reports%20as%20PDF%2C%20Excel%20or%20CSV.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
