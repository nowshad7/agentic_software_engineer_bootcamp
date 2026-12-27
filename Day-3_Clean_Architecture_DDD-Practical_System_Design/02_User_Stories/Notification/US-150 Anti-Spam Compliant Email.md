# US-150 Anti-Spam Compliant Email

| Field | Value |
|---|---|
| ID | US-150 |
| Title | Anti-Spam Compliant Email |
| Actor | Job Seeker |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-148 |

## Story

As a Job Seeker, I want the platform's emails to follow anti-spam regulations and best practices, so that I only receive wanted email and can stop it easily.

## Acceptance Criteria

1. **Unsubscribe**
   - **Given** I receive a non-essential notification email
   - **When** I use its unsubscribe link
   - **Then** I receive no more emails of that type
2. **Identified sender**
   - **Given** I receive a platform email
   - **When** I read it
   - **Then** it clearly identifies the platform as the sender

## SRS Traceability

- **FR-148** (SHALL): “The system SHALL comply with anti-spam regulations and best practices.”

## Notes

- Assumption: unsubscribe links and sender identification are the best practices meant; the SRS names no regulation.
- Depends on: [US-148 Email Notification Preferences and Digest](../Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
