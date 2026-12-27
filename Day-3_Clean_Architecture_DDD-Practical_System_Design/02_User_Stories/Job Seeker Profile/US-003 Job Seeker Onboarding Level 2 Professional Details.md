# US-003 Job Seeker Onboarding Level 2 Professional Details

| Field | Value |
|---|---|
| ID | US-003 |
| Title | Job Seeker Onboarding Level 2 Professional Details |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-03 |

## Story

As a Job Seeker, I want to add my education, work experience, skills, training, certificates, recent salary, current address and permanent address or residence (onboarding Level 2), so that the platform has the professional details it needs to match me with jobs.

## Acceptance Criteria

1. **Enter the Level 2 data**
   - **Given** my account is active and Level 1 is complete
   - **When** I fill in education, work experience, skills, training, certificates, current address and permanent address/residence and save
   - **Then** Level 2 is marked complete
   - **And** the details appear on my profile
2. **Recent salary is optional**
   - **Given** I am on the Level 2 step
   - **When** I save it without a recent salary
   - **Then** the step saves without an error
3. **Skills come from the taxonomy**
   - **Given** I am adding skills
   - **When** I type a skill name
   - **Then** matching entries from the skills list are suggested in Arabic or English

## SRS Traceability

- **FR-03** (SHALL): “The system SHALL collect the following information from job seekers through a multi-level onboarding process (via mobile/email): Level 1: First and last name, email, mobile number, password, gender; Level 2: Education, work experience, skills, training, certificates, recent salary (optional), current address, permanent address/residence; Level 3 (optional): Social media links (e.g., LinkedIn, IEEE, X), personal statement, bio”

## Notes

- Assumption: every Level 2 field other than recent salary is required to mark Level 2 complete; the SRS marks only salary optional.
- Assumption: skill and training suggestions come from the skills list and training programmes taxonomy (FR-44).
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md), [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md).
- Needed by: [US-004 Job Seeker Onboarding Level 3 Social Links and Bio](../Job%20Seeker%20Profile/US-004%20Job%20Seeker%20Onboarding%20Level%203%20Social%20Links%20and%20Bio.md), [US-113 Verify Educational Credentials](../Government%20Data%20Gateway/US-113%20Verify%20Educational%20Credentials.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
