# US-078 Guest Browsing of Job Listings

| Field | Value |
|---|---|
| ID | US-078 |
| Title | Guest Browsing of Job Listings |
| Actor | Guest |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | SRS 4.1 (5) Guest User |

## Story

As a Guest, I want to browse available job listings with basic filters (location, sector and date posted) without registering, so that I can see what the platform offers before I sign up.

## Acceptance Criteria

1. **Browse**
   - **Given** I am not signed in
   - **When** I open the job listings
   - **Then** public active jobs are listed
2. **Basic filters**
   - **Given** I am browsing as a guest
   - **When** I filter by location, sector or date posted
   - **Then** the list is filtered accordingly
3. **Only public jobs**
   - **Given** some jobs are private or targeted
   - **When** I browse as a guest
   - **Then** those jobs are not shown

## SRS Traceability

- **SRS 4.1 (5) Guest User**: “The system SHALL allow unregistered (guest) users to browse available job listings using basic filters such as location, sector, and date posted.”
- No FR number: this statement is in section 4.1 (User Interfaces), not Section 3. Related FRs: FR-59, FR-62.

## Notes

- Depends on: [US-069 Set Job Posting Visibility](../Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md).
- Needed by: [US-079 Prompt Guest to Register or Log In](../Job%20Search%20%26%20Discovery/US-079%20Prompt%20Guest%20to%20Register%20or%20Log%20In.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
