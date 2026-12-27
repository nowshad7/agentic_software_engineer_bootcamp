# US-054 Download Registration, Search, Interaction and System Reports

| Field | Value |
|---|---|
| ID | US-054 |
| Title | Download Registration, Search, Interaction and System Reports |
| Actor | MoL / PEF Administrator |
| Bounded Context | Labour Market Analytics |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-46 |

## Story

As a MoL / PEF Administrator, I want to download reports on user registrations, top searches from job seekers and employers, user interactions with job offers, and overall system metrics, so that I can report how the platform is being used.

## Acceptance Criteria

1. **Registrations**
   - **Given** users have registered
   - **When** I request the user registrations report
   - **Then** it shows job seeker and employer registrations over the chosen period
2. **Top searches**
   - **Given** job seekers and employers have searched
   - **When** I request the top searches report
   - **Then** it lists the most frequent searches separately for job seekers and employers
3. **Interactions and system metrics**
   - **Given** users have interacted with job offers
   - **When** I request the interactions and system metrics report
   - **Then** it shows interactions with job offers and the overall system metrics

## SRS Traceability

- **FR-46** (SHALL): “The system SHALL provide comprehensive statistics and reporting features, allowing administrators to download reports on job postings by sector, region, or industry; user registrations; top searches from both job seekers and employers; user interactions with job offers; and overall system metrics.”

## Notes

- Depends on: [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md), [US-122 Track Employer Activity](../Activity%20Tracking/US-122%20Track%20Employer%20Activity.md), [US-142 Export Reports as PDF, Excel or CSV](../Report%20Builder/US-142%20Export%20Reports%20as%20PDF%2C%20Excel%20or%20CSV.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
