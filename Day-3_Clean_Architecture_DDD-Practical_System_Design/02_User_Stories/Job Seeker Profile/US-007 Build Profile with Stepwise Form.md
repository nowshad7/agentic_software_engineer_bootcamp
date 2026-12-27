# US-007 Build Profile with Stepwise Form

| Field | Value |
|---|---|
| ID | US-007 |
| Title | Build Profile with Stepwise Form |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-06 |

## Story

As a Job Seeker, I want to build my profile through a staged, stepwise form with popup prompts for education, experience, skills and preferences, so that I can complete my profile one small step at a time.

## Acceptance Criteria

1. **Sections and fields**
   - **Given** I open the profile builder
   - **When** I move through the steps
   - **Then** Education asks for degree and institution
   - **And** Experience asks for company, role and duration
   - **And** Skills asks me to mark each skill primary or secondary and soft or hard
   - **And** Preferences asks for job type, desired salary and preferred location
2. **Popup prompt**
   - **Given** I reach a section I have not filled
   - **When** the section opens
   - **Then** a popup prompt explains what to enter in that section
3. **Resume later**
   - **Given** I completed the Education step only
   - **When** I leave and come back
   - **Then** the builder resumes at the next unfinished step with my saved data

## SRS Traceability

- **FR-06** (SHALL): “The system SHALL allow job seekers to build their profiles using a staged, stepwise form with popup prompts for the following sections: Education: Degree, institution; Experience: Company, role, duration; Skills: Primary/secondary; soft/hard; Preferences: Job type, desired salary, preferred location”

## Notes

- Assumption: progress is saved step by step; the SRS says staged and stepwise but not how progress is kept.
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md).
- Needed by: [US-008 Edit Profile at Any Time](../Job%20Seeker%20Profile/US-008%20Edit%20Profile%20at%20Any%20Time.md), [US-009 Profile Completion Recommendation](../Job%20Seeker%20Profile/US-009%20Profile%20Completion%20Recommendation.md), [US-010 Set Job Preferences](../Job%20Seeker%20Profile/US-010%20Set%20Job%20Preferences.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
