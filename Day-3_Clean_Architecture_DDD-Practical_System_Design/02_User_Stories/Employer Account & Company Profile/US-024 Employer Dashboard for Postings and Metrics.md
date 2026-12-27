# US-024 Employer Dashboard for Postings and Metrics

| Field | Value |
|---|---|
| ID | US-024 |
| Title | Employer Dashboard for Postings and Metrics |
| Actor | Employer |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-20 |

## Story

As an Employer, I want a dashboard where I manage my job postings and track key metrics, so that I can run my recruitment from one place.

## Acceptance Criteria

1. **Postings list**
   - **Given** I have job postings
   - **When** I open my dashboard
   - **Then** each posting is listed with its status (draft, active, paused, expired or archived)
2. **Act on a posting**
   - **Given** I am on my dashboard
   - **When** I choose a posting
   - **Then** I can edit it, change its status or open its matched job seekers
3. **Key metrics**
   - **Given** my postings have activity
   - **When** I open my dashboard
   - **Then** key metrics are shown for each posting

## SRS Traceability

- **FR-20** (SHALL): “The system SHALL provide a dashboard for employers to manage job postings, view matched job seekers, create shortlists of interested or qualified candidates, and track key metrics.”

## Notes

- Open question: the SRS says "key metrics" without naming them; assumed to include views and number of matched job seekers.
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-082 Manage Job Posting Status](../Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
