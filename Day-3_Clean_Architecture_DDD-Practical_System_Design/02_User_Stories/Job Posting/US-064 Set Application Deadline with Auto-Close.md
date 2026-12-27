# US-064 Set Application Deadline with Auto-Close

| Field | Value |
|---|---|
| ID | US-064 |
| Title | Set Application Deadline with Auto-Close |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-55 |

## Story

As an Employer, I want to set an application deadline and optionally turn on auto-close, so that the job stops taking applications on time without manual work.

## Acceptance Criteria

1. **Set a deadline**
   - **Given** I am creating a job posting
   - **When** I enter an application deadline
   - **Then** the deadline is shown on the posting
2. **Auto-close on**
   - **Given** a posting has auto-close on
   - **When** its application deadline passes
   - **Then** the posting status changes to expired automatically
3. **Auto-close off**
   - **Given** a posting has auto-close off
   - **When** its application deadline passes
   - **Then** the posting stays active until I change its status
4. **Deadline in the past**
   - **Given** I am creating a job posting
   - **When** I enter a deadline earlier than today
   - **Then** the deadline is refused

## SRS Traceability

- **FR-55** (SHALL): “The system SHALL provide a structured job posting form that allows employers to add new job opportunities with the following fields: Job title, summary, and required skills (with support for file upload or copy/paste input); Contract type (e.g., full-time, part-time, training, project-based); Required education level; Application deadline with an optional auto-close feature; Work format selection (Physical with employment location, Online, or Hybrid); Gender, number of employees, etc; Required languages and proficiency levels; Link to the job if available.; More detailed features on the job post to be provided.”

## Notes

- Assumption: auto-close moves the posting to the expired status (FR-68).
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-082 Manage Job Posting Status](../Job%20Posting/US-082%20Manage%20Job%20Posting%20Status.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
