# US-050 Manage Skills, Occupations and Training Taxonomies

| Field | Value |
|---|---|
| ID | US-050 |
| Title | Manage Skills, Occupations and Training Taxonomies |
| Actor | MoL / PEF Administrator |
| Bounded Context | Skills & Occupation Taxonomy |
| Domain | Skills & Occupation Taxonomy |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-44 |

## Story

As a MoL / PEF Administrator, I want to manage the system taxonomies: the skills list, occupations catalogue, training programmes and other platform constants or reference values, so that profiles, job postings and matching code their data against one shared vocabulary.

## Acceptance Criteria

1. **Add a skill**
   - **Given** I am an authorised administrator
   - **When** I add a skill with its Arabic and English names
   - **Then** it can be chosen in profiles and job postings
2. **Manage the occupations catalogue**
   - **Given** I am an authorised administrator
   - **When** I edit an occupation
   - **Then** the change shows wherever that occupation is used
3. **Duplicate entry**
   - **Given** a skill already exists
   - **When** I add a skill with the same name
   - **Then** the duplicate is refused

## SRS Traceability

- **FR-44** (SHALL): “The system SHALL allow authorized administrators to manage system taxonomies such as the skills list, occupations catalog, training programs, and other platform constants or reference values.”

## Notes

- Assumption: entries carry Arabic and English names, based on FR-81 (Arabic and English focus).
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-003 Job Seeker Onboarding Level 2 Professional Details](../Job%20Seeker%20Profile/US-003%20Job%20Seeker%20Onboarding%20Level%202%20Professional%20Details.md), [US-017 Employer Registration Level 2 Company Details](../Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md), [US-063 Set Contract Type, Education Level and Work Format](../Job%20Posting/US-063%20Set%20Contract%20Type%2C%20Education%20Level%20and%20Work%20Format.md), [US-067 Use Standard Job Categories, Skills and Qualifications](../Skills%20%26%20Occupation%20Taxonomy/US-067%20Use%20Standard%20Job%20Categories%2C%20Skills%20and%20Qualifications.md), [US-086 Analyse Job Descriptions for Key Attributes](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-086%20Analyse%20Job%20Descriptions%20for%20Key%20Attributes.md), [US-092 Standardise Skills from CVs](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-092%20Standardise%20Skills%20from%20CVs.md), [US-106 Transform Partner Jobs to the Platform Standard](../Partner%20Job%20Integration/US-106%20Transform%20Partner%20Jobs%20to%20the%20Platform%20Standard.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
