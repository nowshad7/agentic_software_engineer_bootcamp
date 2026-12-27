# US-155 Mark, Delete and Act on Notifications

| Field | Value |
|---|---|
| ID | US-155 |
| Title | Mark, Delete and Act on Notifications |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-155 |

## Story

As a Job Seeker, I want to mark notifications as read, delete them or act on them, so that my notification centre stays tidy and useful.

## Acceptance Criteria

1. **Mark as read**
   - **Given** I have an unread notification
   - **When** I mark it as read
   - **Then** it shows as read and the unread count goes down
2. **Delete**
   - **Given** I have a notification
   - **When** I delete it
   - **Then** it is removed from my notification centre
3. **Take action**
   - **Given** a notification is about a new matching job
   - **When** I choose its action
   - **Then** the job opens

## SRS Traceability

- **FR-155** (SHALL): “The system SHALL provide notification management tools for users to mark as read, delete, or take action on notifications.”

## Notes

- Applies to every signed-in user (job seekers, employers, administrators); the job seeker is the example actor.
- Depends on: [US-151 In-App Notification Centre and History](../Notification/US-151%20In-App%20Notification%20Centre%20and%20History.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
