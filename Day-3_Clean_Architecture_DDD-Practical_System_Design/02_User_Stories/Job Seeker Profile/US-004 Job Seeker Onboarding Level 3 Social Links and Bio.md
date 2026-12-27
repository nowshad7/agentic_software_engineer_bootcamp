# US-004 Job Seeker Onboarding Level 3 Social Links and Bio

| Field | Value |
|---|---|
| ID | US-004 |
| Title | Job Seeker Onboarding Level 3 Social Links and Bio |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-03 |

## Story

As a Job Seeker, I want to optionally add social media links (for example LinkedIn, IEEE, X), a personal statement and a bio (onboarding Level 3), so that employers see more of who I am beyond my formal record.

## Acceptance Criteria

1. **Level 3 can be skipped**
   - **Given** Levels 1 and 2 are complete
   - **When** I skip Level 3
   - **Then** my profile is saved and usable for matching without Level 3 data
2. **Add Level 3 data**
   - **Given** I am on the Level 3 step
   - **When** I add a LinkedIn, IEEE or X link, a personal statement and a bio and save
   - **Then** they are shown on my profile
3. **Invalid social link**
   - **Given** I am on the Level 3 step
   - **When** I enter a social media link that is not a valid web address
   - **Then** the link is refused and I am asked to correct it

## SRS Traceability

- **FR-03** (SHALL): “The system SHALL collect the following information from job seekers through a multi-level onboarding process (via mobile/email): Level 1: First and last name, email, mobile number, password, gender; Level 2: Education, work experience, skills, training, certificates, recent salary (optional), current address, permanent address/residence; Level 3 (optional): Social media links (e.g., LinkedIn, IEEE, X), personal statement, bio”

## Notes

- Assumption: social links are validated as web addresses; the SRS does not say.
- Depends on: [US-003 Job Seeker Onboarding Level 2 Professional Details](../Job%20Seeker%20Profile/US-003%20Job%20Seeker%20Onboarding%20Level%202%20Professional%20Details.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
