# US-130 Employment Outcomes and Career Progression

| Field | Value |
|---|---|
| ID | US-130 |
| Title | Employment Outcomes and Career Progression |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-126 |

## Story

As a Government Official, I want employment outcomes and career progression tracked where data is available, so that I can measure whether the platform helps people into work.

## Acceptance Criteria

1. **Outcomes**
   - **Given** outcome data exists for job seekers
   - **When** I open employment outcomes
   - **Then** I see how many found work and in which sectors
2. **Progression**
   - **Given** a job seeker's work experience changes over time
   - **When** I view career progression
   - **Then** the changes are reflected in progression figures
3. **No data**
   - **Given** no outcome data exists for a group
   - **When** I view it
   - **Then** it shows that data is not available

## SRS Traceability

- **FR-126** (SHOULD): “The system SHOULD track employment outcomes and career progression where data is available.”

## Notes

- Open question: the source of outcome data (job seeker profile updates, MoL or PEF records) is not stated.
- Depends on: [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md), [US-112 Connect to MoL, PEF and Government Databases](../Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
