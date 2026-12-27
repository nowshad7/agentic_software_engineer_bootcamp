# US-108 Push Platform Jobs to External Sites

| Field | Value |
|---|---|
| ID | US-108 |
| Title | Push Platform Jobs to External Sites |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-100 |

## Story

As an External Job Site, I want platform jobs to be exported to my site with a push integration, so that my users see the platform's jobs too.

## Acceptance Criteria

1. **Export**
   - **Given** my site is set up to receive exported jobs
   - **When** an export runs
   - **Then** eligible platform jobs are sent to my site
2. **Only public jobs**
   - **Given** some platform jobs are private or targeted
   - **When** an export runs
   - **Then** those jobs are not exported

## SRS Traceability

- **FR-100** (SHOULD): “The system SHOULD support both pull (importing jobs from external sites) and push (exporting jobs to external sites) integration models.”

## Notes

- Open question: which jobs are eligible for export and whether employers can opt out are not stated.
- Depends on: [US-026 External Job Site Registration and Onboarding](../Partner%20Job%20Integration/US-026%20External%20Job%20Site%20Registration%20and%20Onboarding.md), [US-069 Set Job Posting Visibility](../Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md), [US-110 Scheduled and On-Demand Synchronisation](../Partner%20Job%20Integration/US-110%20Scheduled%20and%20On-Demand%20Synchronisation.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
