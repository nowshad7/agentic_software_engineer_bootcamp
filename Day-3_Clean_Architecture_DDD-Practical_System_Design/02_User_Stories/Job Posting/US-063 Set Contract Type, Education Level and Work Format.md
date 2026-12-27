# US-063 Set Contract Type, Education Level and Work Format

| Field | Value |
|---|---|
| ID | US-063 |
| Title | Set Contract Type, Education Level and Work Format |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-55 |

## Story

As an Employer, I want to set the contract type, required education level and work format of a job, so that job seekers know the terms and only suitable candidates are matched.

## Acceptance Criteria

1. **Contract type**
   - **Given** I am creating a job posting
   - **When** I choose the contract type
   - **Then** I can choose full-time, part-time, training or project-based
2. **Education level**
   - **Given** I am creating a job posting
   - **When** I choose the required education level
   - **Then** it is chosen from the standard education levels
3. **Physical work format needs a location**
   - **Given** I choose the work format Physical
   - **When** I save without an employment location
   - **Then** the save is refused until I enter the employment location
4. **Online or Hybrid**
   - **Given** I choose the work format Online or Hybrid
   - **When** I save
   - **Then** the posting is saved with that work format

## SRS Traceability

- **FR-55** (SHALL): “The system SHALL provide a structured job posting form that allows employers to add new job opportunities with the following fields: Job title, summary, and required skills (with support for file upload or copy/paste input); Contract type (e.g., full-time, part-time, training, project-based); Required education level; Application deadline with an optional auto-close feature; Work format selection (Physical with employment location, Online, or Hybrid); Gender, number of employees, etc; Required languages and proficiency levels; Link to the job if available.; More detailed features on the job post to be provided.”

## Notes

- Assumption: the contract type list is the SRS example list ("e.g.") and can be extended by administrators.
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md), [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md).
- Needed by: [US-072 Advanced Job Search by Employer-Defined Attributes](../Job%20Search%20%26%20Discovery/US-072%20Advanced%20Job%20Search%20by%20Employer-Defined%20Attributes.md), [US-168 Laws, Regulations and Contract Types Library](../Content%20%26%20Help%20Center/US-168%20Laws%2C%20Regulations%20and%20Contract%20Types%20Library.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
