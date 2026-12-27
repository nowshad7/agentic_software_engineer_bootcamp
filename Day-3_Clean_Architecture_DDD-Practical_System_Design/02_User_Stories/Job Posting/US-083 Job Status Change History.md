# US-083 Job Status Change History

| Field | Value |
|---|---|
| ID | US-083 |
| Title | Job Status Change History |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-69 |

## Story

As an Employer, I want a history of every status change on my postings, so that status changes can be audited and reported.

## Acceptance Criteria

1. **Change recorded**
   - **Given** a posting changes status
   - **When** the change is saved
   - **Then** the history records the old status, the new status, who or what made the change and when
2. **Automatic changes recorded**
   - **Given** auto-close expires a posting
   - **When** I open its history
   - **Then** the change is shown as made by the system

## SRS Traceability

- **FR-69** (SHALL): “The system SHALL maintain a history of status changes for audit and reporting purposes.”

## Notes

- Depends on: [US-082 Manage Job Posting Status](../Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md).
- Needed by: [US-051 Oversee Active and Inactive Job Postings](../Administration%20%26%20Moderation/US-051%20Oversee%20Active%20and%20Inactive%20Job%20Postings.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
