# US-081 Save Searches with New-Job Alerts

| Field | Value |
|---|---|
| ID | US-081 |
| Title | Save Searches with New-Job Alerts |
| Actor | Job Seeker |
| Bounded Context | Job Search & Discovery |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-65, FR-66 |

## Story

As a Job Seeker, I want to save my custom search filters and choose to be notified of new matching jobs, so that I do not have to repeat the same search and I hear about new jobs early.

## Acceptance Criteria

1. **Save a search**
   - **Given** I have run a search with filters
   - **When** I save it with a name
   - **Then** it is listed in my saved searches
2. **Rerun**
   - **Given** I have a saved search
   - **When** I open it
   - **Then** the search runs again with the same filters
3. **Notify on new jobs**
   - **Given** notifications are on for a saved search
   - **When** a new job matching it is published
   - **Then** I am notified through my chosen notification channel

## SRS Traceability

- **FR-65** (SHALL): “The system SHALL support saved searches with notification options for new matching jobs.”
- **FR-66** (SHALL): “The system SHALL allow job seekers to bookmark and save jobs by adding them to an “Interested List ”, and to save custom search filters for future use.”

## Notes

- Depends on: [US-074 Filter Jobs by Location, Salary, Type and Sector](../Job%20Search%20%26%20Discovery/US-074%20Filter%20Jobs%20by%20Location%2C%20Salary%2C%20Type%20and%20Sector.md), [US-148 Email Notification Preferences and Digest](../Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md), [US-154 In-App Notification Preferences](../Notification/US-154%20In-App%20Notification%20Preferences.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
