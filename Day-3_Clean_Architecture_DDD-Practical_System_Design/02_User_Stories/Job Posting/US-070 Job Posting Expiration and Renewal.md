# US-070 Job Posting Expiration and Renewal

| Field | Value |
|---|---|
| ID | US-070 |
| Title | Job Posting Expiration and Renewal |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-58 |

## Story

As an Employer, I want postings to expire and to be able to renew them, so that old jobs do not stay listed and I can reopen a job without re-creating it.

## Acceptance Criteria

1. **Expire**
   - **Given** a posting reaches its expiry
   - **When** the expiry is processed
   - **Then** its status becomes expired
   - **And** it no longer appears to job seekers
2. **Renew**
   - **Given** my posting is expired
   - **When** I renew it with a new deadline
   - **Then** its status returns to active

## SRS Traceability

- **FR-58** (SHALL): “The system SHALL support job posting expiration and renewal processes.”

## Notes

- Open question: whether expiry is the application deadline or a separate listing period.
- Depends on: [US-082 Manage Job Posting Status](../Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
