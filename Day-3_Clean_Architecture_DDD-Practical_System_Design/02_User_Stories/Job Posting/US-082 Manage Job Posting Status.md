# US-082 Manage Job Posting Status

| Field | Value |
|---|---|
| ID | US-082 |
| Title | Manage Job Posting Status |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-67, FR-68 |

## Story

As an Employer, I want tools to move my postings between the statuses draft, active, paused, expired and archived, so that each job is shown only while I want it to be.

## Acceptance Criteria

1. **Supported statuses**
   - **Given** I manage a posting
   - **When** I view its status options
   - **Then** the statuses are draft, active, paused, expired and archived
2. **Pause**
   - **Given** my posting is active
   - **When** I pause it
   - **Then** it is hidden from job seekers until I make it active again
3. **Archive**
   - **Given** my posting is expired
   - **When** I archive it
   - **Then** it leaves my working list but stays available for reporting

## SRS Traceability

- **FR-67** (SHALL): “The system SHALL provide employers with tools to manage the status of job postings.”
- **FR-68** (SHALL): “The system SHALL support the following job posting statuses: draft, active, paused, expired, and archived.”

## Notes

- Open question: the allowed transitions between statuses are not stated.
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md).
- Needed by: [US-024 Employer Dashboard for Postings and Metrics](../Employer%20Account%20%26%20Company%20Profile/US-024%20Employer%20Dashboard%20for%20Postings%20and%20Metrics.md), [US-064 Set Application Deadline with Auto-Close](../Job%20Posting/US-064%20Set%20Application%20Deadline%20with%20Auto-Close.md), [US-070 Job Posting Expiration and Renewal](../Job%20Posting/US-070%20Job%20Posting%20Expiration%20and%20Renewal.md), [US-083 Job Status Change History](../Job%20Posting/US-083%20Job%20Status%20Change%20History.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
