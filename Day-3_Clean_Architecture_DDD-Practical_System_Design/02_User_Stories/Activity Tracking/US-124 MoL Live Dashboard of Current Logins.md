# US-124 MoL Live Dashboard of Current Logins

| Field | Value |
|---|---|
| ID | US-124 |
| Title | MoL Live Dashboard of Current Logins |
| Actor | MoL / PEF Administrator |
| Bounded Context | Activity Tracking |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-119 |

## Story

As a MoL / PEF Administrator, I want a live dashboard of current logins, the number of current logins and last sessions, with links to those users' profiles, so that MoL can see platform use as it happens.

## Acceptance Criteria

1. **Current logins**
   - **Given** users are signed in
   - **When** I open the live dashboard
   - **Then** I see the number of current logins and a list of the signed-in users
2. **Last sessions**
   - **Given** users have signed out
   - **When** I open the live dashboard
   - **Then** I see their last sessions
3. **Profile links**
   - **Given** a user is listed on the dashboard
   - **When** I select them
   - **Then** their profile opens

## SRS Traceability

- **FR-119** (SHOULD): “MOL Life dashboard should include current logins, number of current logins and last sessions, with links to these users profiles”

## Notes

- FR-119 says "MOL Life dashboard"; read as "MoL live dashboard". Its "should" is taken as SHOULD.
- Depends on: [US-061 Access Logs for Security Monitoring](../Identity%20%26%20Access/US-061%20Access%20Logs%20for%20Security%20Monitoring.md), [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
