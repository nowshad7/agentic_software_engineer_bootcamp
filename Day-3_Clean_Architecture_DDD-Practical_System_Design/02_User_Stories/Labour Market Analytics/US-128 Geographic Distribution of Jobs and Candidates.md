# US-128 Geographic Distribution of Jobs and Candidates

| Field | Value |
|---|---|
| ID | US-128 |
| Title | Geographic Distribution of Jobs and Candidates |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-124 |

## Story

As a Government Official, I want geographic distribution reports for jobs and candidates, so that I can see regional imbalances.

## Acceptance Criteria

1. **By location**
   - **Given** jobs and candidates have locations
   - **When** I generate the geographic distribution report
   - **Then** it shows the number of jobs and candidates per location
2. **Filter**
   - **Given** I am viewing the report
   - **When** I filter by sector
   - **Then** the distribution shows only that sector

## SRS Traceability

- **FR-124** (SHOULD): “The system SHOULD generate geographic distribution reports for jobs and candidates.”

## Notes

- Depends on: [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
