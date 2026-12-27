# US-021 Company Profile Page

| Field | Value |
|---|---|
| ID | US-021 |
| Title | Company Profile Page |
| Actor | Job Seeker |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-18 |

## Story

As a Job Seeker, I want to open a company profile page that shows the employer's information, job openings and company background, so that I can learn about an employer before I apply.

## Acceptance Criteria

1. **View the page**
   - **Given** an employer has completed registration
   - **When** I open its company profile page
   - **Then** I see its information, its current job openings and its company background
2. **Only open jobs**
   - **Given** the employer has active and expired postings
   - **When** I view the job openings on its profile
   - **Then** only postings that are active and visible to me are listed

## SRS Traceability

- **FR-18** (SHALL): “The system SHALL provide a company profile page that showcases the employer's information, job openings, and company background.”

## Notes

- Assumption: private and targeted postings (FR-57) are hidden from job seekers they are not meant for.
- Depends on: [US-017 Employer Registration Level 2 Company Details](../Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md), [US-069 Set Job Posting Visibility](../Job%20Posting/US-069%20Set%20Job%20Posting%20Visibility.md).
- Needed by: [US-022 Upload Company Logo and Images](../Employer%20Account%20%26%20Company%20Profile/US-022%20Upload%20Company%20Logo%20and%20Images.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
