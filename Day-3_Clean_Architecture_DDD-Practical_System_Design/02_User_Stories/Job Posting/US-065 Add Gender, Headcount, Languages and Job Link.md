# US-065 Add Gender, Headcount, Languages and Job Link

| Field | Value |
|---|---|
| ID | US-065 |
| Title | Add Gender, Headcount, Languages and Job Link |
| Actor | Employer |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-55 |

## Story

As an Employer, I want to add gender, number of employees, required languages with proficiency levels, and a link to the job if available, so that the posting states every requirement and points to any original advert.

## Acceptance Criteria

1. **Languages with proficiency**
   - **Given** I am creating a job posting
   - **When** I add Arabic and English as required languages
   - **Then** I must give a proficiency level for each
2. **Gender and headcount**
   - **Given** I am creating a job posting
   - **When** I set gender and the number of employees needed
   - **Then** they are saved on the posting
3. **Job link**
   - **Given** the job is also advertised elsewhere
   - **When** I add a link to it
   - **Then** the link is shown on the posting

## SRS Traceability

- **FR-55** (SHALL): “The system SHALL provide a structured job posting form that allows employers to add new job opportunities with the following fields: Job title, summary, and required skills (with support for file upload or copy/paste input); Contract type (e.g., full-time, part-time, training, project-based); Required education level; Application deadline with an optional auto-close feature; Work format selection (Physical with employment location, Online, or Hybrid); Gender, number of employees, etc; Required languages and proficiency levels; Link to the job if available.; More detailed features on the job post to be provided.”

## Notes

- Open question: FR-55 says "more detailed features on the job post to be provided"; further fields are pending from MoL and PEF.
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
