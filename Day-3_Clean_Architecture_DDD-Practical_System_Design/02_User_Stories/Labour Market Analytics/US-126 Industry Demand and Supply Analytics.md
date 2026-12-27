# US-126 Industry Demand and Supply Analytics

| Field | Value |
|---|---|
| ID | US-126 |
| Title | Industry Demand and Supply Analytics |
| Actor | Government Official |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-122 |

## Story

As a Government Official, I want industry-specific analytics on job market demand and supply, so that I can see which industries lack workers and which lack jobs.

## Acceptance Criteria

1. **Per industry**
   - **Given** there are jobs and job seekers on the platform
   - **When** I open demand and supply analytics
   - **Then** for each industry I see the number of open jobs and the number of job seekers interested in it
2. **Pick an industry**
   - **Given** I am viewing the analytics
   - **When** I choose an industry
   - **Then** its demand and supply are shown over time

## SRS Traceability

- **FR-122** (SHOULD): “The system SHOULD provide industry-specific analytics on job market demand and supply.”

## Notes

- Depends on: [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
