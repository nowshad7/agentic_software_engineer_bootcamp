# US-079 Prompt Guest to Register or Log In

| Field | Value |
|---|---|
| ID | US-079 |
| Title | Prompt Guest to Register or Log In |
| Actor | Guest |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | SRS 4.1 (5) Guest User |

## Story

As a Guest, I want to be asked to register or log in when I try to apply for a job, save a listing or subscribe to notifications, so that I understand what I need to do to use those features.

## Acceptance Criteria

1. **Save a listing**
   - **Given** I am a guest
   - **When** I press the favourite (heart) button on a job
   - **Then** I am asked to register or log in
   - **And** the job is not saved
2. **Subscribe to notifications**
   - **Given** I am a guest
   - **When** I try to save a search with notifications
   - **Then** I am asked to register or log in
3. **Apply**
   - **Given** I am a guest
   - **When** I try to apply for a job
   - **Then** I am asked to register or log in

## SRS Traceability

- **SRS 4.1 (5) Guest User**: “The system SHALL prompt guest users to register or log in when they attempt to apply for a job, save listings, or subscribe to notifications.”
- No FR number: this statement is in section 4.1 (User Interfaces), not Section 3. Related FRs: FR-64, FR-65.

## Notes

- Open question: Section 3 has no requirement for applying to a job; confirm the application flow.
- Depends on: [US-078 Guest Browsing of Job Listings](../Job%20Search%20%26%20Discovery/US-078%20Guest%20Browsing%20of%20Job%20Listings.md), [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md), [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
