# US-068 Edit Job Details and Extend Deadline

| Field | Value |
|---|---|
| ID | US-068 |
| Title | Edit Job Details and Extend Deadline |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-57 |

## Story

As an Employer, I want to edit job details and extend the application deadline, so that my posting stays accurate and open as long as I need.

## Acceptance Criteria

1. **Edit details**
   - **Given** I have a posting
   - **When** I change its details and save
   - **Then** job seekers see the changed details
2. **Extend the deadline**
   - **Given** my posting has a deadline
   - **When** I move the deadline later
   - **Then** the new deadline applies and auto-close follows it
3. **Change recorded**
   - **Given** I edited a posting
   - **When** an administrator views it
   - **Then** the change appears in its history

## SRS Traceability

- **FR-57** (SHALL): “The system SHALL allow employers to manage their job postings by editing job details, extending application deadlines, and set job posting visibility (public, private, or targeted) posts when necessary.”

## Notes

- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-051 Oversee Active and Inactive Job Postings](../Administration%20%26%20Moderation/US-051%20Oversee%20Active%20and%20Inactive%20Job%20Postings.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
