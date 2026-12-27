# US-042 Add and Manage Job Seekers, Employers and Job Offerings

| Field | Value |
|---|---|
| ID | US-042 |
| Title | Add and Manage Job Seekers, Employers and Job Offerings |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-38 |

## Story

As a MoL / PEF Administrator, I want to add and manage job seekers, employers and job offerings myself, so that I can register people and jobs on their behalf, for example at an employment office.

## Acceptance Criteria

1. **Add a job seeker**
   - **Given** I am an authorised administrator
   - **When** I add a job seeker with the Level 1 data
   - **Then** the account is created and follows the normal activation
2. **Add an employer**
   - **Given** I am an authorised administrator
   - **When** I add an employer with the Level 1 data
   - **Then** the employer account is created
3. **Add a job offering**
   - **Given** I am an authorised administrator
   - **When** I create a job offering for an employer
   - **Then** it is created under that employer with draft status
4. **Unauthorised administrator**
   - **Given** my role does not allow managing core entities
   - **When** I try to add one
   - **Then** the action is refused

## SRS Traceability

- **FR-38** (SHALL): “The system SHALL allow authorized administrators to add and manage core entities on the platform, including job seekers, employers, and job offerings (opportunities).”

## Notes

- Assumption: administrator-created records follow the same validation and activation as self-service ones.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md), [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md), [US-015 Employer Registration Level 1 Company Identity](../Employer%20Account%20%26%20Company%20Profile/US-015%20Employer%20Registration%20Level%201%20Company%20Identity.md), [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
