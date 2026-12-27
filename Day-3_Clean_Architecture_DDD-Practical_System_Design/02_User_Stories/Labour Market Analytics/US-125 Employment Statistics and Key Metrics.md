# US-125 Employment Statistics and Key Metrics

| Field | Value |
|---|---|
| ID | US-125 |
| Title | Employment Statistics and Key Metrics |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-120, FR-121 |

## Story

As a Government Official, I want employment statistics from platform data, including job posting trends, application rates, hiring rates and time-to-fill, so that I can base labour market policy on evidence.

## Acceptance Criteria

1. **Key metrics**
   - **Given** the platform has posting and application data
   - **When** I open employment statistics
   - **Then** I see job posting trends, application rates, hiring rates and time-to-fill
2. **Period**
   - **Given** I am viewing employment statistics
   - **When** I choose a period
   - **Then** the metrics are recalculated for that period

## SRS Traceability

- **FR-120** (SHOULD): “The system SHOULD generate employment statistics and labor market insights from platform data.”
- **FR-121** (SHOULD): “The system SHOULD track key metrics including job posting trends, application rates, hiring rates, and time-to-fill.”

## Notes

- Open question: hiring rate and time-to-fill need a hire event; Section 3 has no requirement to record hires.
- Depends on: [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md), [US-122 Track Employer Activity](../Activity%20Tracking/US-122%20Track%20Employer%20Activity.md).
- Needed by: [US-126 Industry Demand and Supply Analytics](../Labour%20Market%20Analytics/US-126%20Industry%20Demand%20and%20Supply%20Analytics.md), [US-128 Geographic Distribution of Jobs and Candidates](../Labour%20Market%20Analytics/US-128%20Geographic%20Distribution%20of%20Jobs%20and%20Candidates.md), [US-129 Salary Range Analytics](../Labour%20Market%20Analytics/US-129%20Salary%20Range%20Analytics.md), [US-130 Employment Outcomes and Career Progression](../Labour%20Market%20Analytics/US-130%20Employment%20Outcomes%20and%20Career%20Progression.md), [US-131 Periodic Labour Market Reports](../Labour%20Market%20Analytics/US-131%20Periodic%20Labour%20Market%20Reports.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
