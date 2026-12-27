# US-067 Use Standard Job Categories, Skills and Qualifications

| Field | Value |
|---|---|
| ID | US-067 |
| Title | Use Standard Job Categories, Skills and Qualifications |
| Actor | Employer |
| Bounded Context | Skills & Occupation Taxonomy |
| Domain | Skills & Occupation Taxonomy |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-56 |

## Story

As an Employer, I want to choose the job category, skills and qualifications from standardised lists, so that my job is matched accurately with job seekers who use the same terms.

## Acceptance Criteria

1. **Pick from standard lists**
   - **Given** I am creating a job posting
   - **When** I choose the job category, skills and qualifications
   - **Then** I pick them from the standardised lists
2. **Non-standard term**
   - **Given** I type a skill that is not in the standard list
   - **When** I save
   - **Then** I am offered the closest standard skills to choose from

## SRS Traceability

- **FR-56** (SHALL): “The system SHALL support standardized job categories, skills, and qualifications to facilitate accurate matching. For this requirement, the system SHALL ensure that all input data complies with the Schema.org JobPosting standard for semantic compatibility and structured data integrity.”

## Notes

- FR-56 sits in both Job Posting and Skills & Occupation Taxonomy (see Bounded Contexts notes).
- Depends on: [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md).
- Needed by: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
