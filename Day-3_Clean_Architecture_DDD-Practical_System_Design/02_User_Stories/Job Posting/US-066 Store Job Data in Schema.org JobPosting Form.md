# US-066 Store Job Data in Schema.org JobPosting Form

| Field | Value |
|---|---|
| ID | US-066 |
| Title | Store Job Data in Schema.org JobPosting Form |
| Actor | System |
| Bounded Context | Job Posting |
| Domain | Job Posting & Discovery |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-56 |

## Story

As the System, I want to make sure all job posting input data complies with the Schema.org JobPosting standard, so that job data is semantically compatible and structurally sound for matching and exchange.

## Acceptance Criteria

1. **Compliant job**
   - **Given** an employer or partner submits a job
   - **When** the job is saved
   - **Then** its data can be expressed as a valid Schema.org JobPosting
2. **Non-compliant input**
   - **Given** a job's data cannot be mapped to Schema.org JobPosting
   - **When** it is submitted
   - **Then** it is refused with the fields that do not comply

## SRS Traceability

- **FR-56** (SHALL): “The system SHALL support standardized job categories, skills, and qualifications to facilitate accurate matching. For this requirement, the system SHALL ensure that all input data complies with the Schema.org JobPosting standard for semantic compatibility and structured data integrity.”

## Notes

- Applies to employer-created and partner-submitted jobs alike.
- Depends on: [US-062 Create Job Posting with Title, Summary and Skills](../Job%20Posting/US-062%20Create%20Job%20Posting%20with%20Title%2C%20Summary%20and%20Skills.md).
- Needed by: [US-031 Configure Data Mapping to the Standard Schema](../Partner%20Job%20Integration/US-031%20Configure%20Data%20Mapping%20to%20the%20Standard%20Schema.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
