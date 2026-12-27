# US-013 Share Public Profile URL and QR Code

| Field | Value |
|---|---|
| ID | US-013 |
| Title | Share Public Profile URL and QR Code |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-11 |

## Story

As a Job Seeker, I want to activate a shareable public profile URL and QR code, so that I can share my profile outside the platform, for example on a printed CV.

## Acceptance Criteria

1. **Activate**
   - **Given** I have not activated a public profile
   - **When** I activate it
   - **Then** a unique public profile URL is generated
   - **And** a QR code that opens that URL is generated
2. **Not activated**
   - **Given** I have not activated a public profile
   - **When** anyone opens a guessed public profile URL for me
   - **Then** no profile is shown
3. **Deactivate**
   - **Given** my public profile URL is active
   - **When** I deactivate it
   - **Then** the URL and QR code no longer show my profile

## SRS Traceability

- **FR-11** (SHALL): “The system SHALL generate a shareable public profile URL/QR Code for each job seeker, if activated by the user.”

## Notes

- Open question: how the public URL relates to a private profile visibility setting (FR-10).
- Depends on: [US-011 Set Profile Visibility](../Job%20Seeker%20Profile/US-011%20Set%20Profile%20Visibility.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
