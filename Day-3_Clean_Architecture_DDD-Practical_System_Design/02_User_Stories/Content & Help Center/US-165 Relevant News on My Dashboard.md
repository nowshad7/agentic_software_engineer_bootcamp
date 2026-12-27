# US-165 Relevant News on My Dashboard

| Field | Value |
|---|---|
| ID | US-165 |
| Title | Relevant News on My Dashboard |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-165 |

## Story

As a Job Seeker, I want relevant news and updates on my dashboard based on my profile, so that I see news that concerns me.

## Acceptance Criteria

1. **Relevant news**
   - **Given** articles are tagged by sector
   - **When** I open my dashboard and my profile is in the IT sector
   - **Then** IT-related news is shown
2. **Role-relevant**
   - **Given** an announcement targets employers only
   - **When** I open my job seeker dashboard
   - **Then** the announcement is not shown

## SRS Traceability

- **FR-165** (SHALL): “The system SHALL display relevant news and updates on user dashboards based on their profile.”

## Notes

- Assumption: relevance uses tags and the user's profile and role; the SRS does not say how.
- Depends on: [US-164 Categorise and Tag Content](../Content%20%26%20Help%20Center/US-164%20Categorise%20and%20Tag%20Content.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
