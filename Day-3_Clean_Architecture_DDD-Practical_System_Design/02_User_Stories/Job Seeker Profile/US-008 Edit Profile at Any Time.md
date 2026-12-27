# US-008 Edit Profile at Any Time

| Field | Value |
|---|---|
| ID | US-008 |
| Title | Edit Profile at Any Time |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-07 |

## Story

As a Job Seeker, I want to edit and update any part of my profile at any time, so that my profile always reflects my current situation.

## Acceptance Criteria

1. **Edit a section**
   - **Given** I have a saved profile
   - **When** I change a section and save
   - **Then** the change shows on my profile straight away
2. **Same validation as entry**
   - **Given** I am editing my profile
   - **When** I clear a required field and save
   - **Then** the save is refused and the field is named
3. **Matching uses the new data**
   - **Given** I added a new skill
   - **When** match scores are next calculated
   - **Then** the new skill is part of my job seeker data used by matching

## SRS Traceability

- **FR-07** (SHALL): “The system SHALL allow job seekers to edit and update their profiles at any time.”

## Notes

- Assumption: profile changes feed the next match calculation; timing (immediate or batch) is open.
- Depends on: [US-007 Build Profile with Stepwise Form](../Job%20Seeker%20Profile/US-007%20Build%20Profile%20with%20Stepwise%20Form.md), [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
