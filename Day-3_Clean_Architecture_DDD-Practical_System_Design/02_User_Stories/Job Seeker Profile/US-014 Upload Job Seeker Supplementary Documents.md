# US-014 Upload Job Seeker Supplementary Documents

| Field | Value |
|---|---|
| ID | US-014 |
| Title | Upload Job Seeker Supplementary Documents |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-12 |

## Story

As a Job Seeker, I want to upload supplementary documents such as certificates, so that employers can see evidence of my qualifications.

## Acceptance Criteria

1. **Upload a certificate**
   - **Given** I am signed in as a job seeker
   - **When** I upload a certificate
   - **Then** it is listed under supplementary documents on my profile
2. **Remove a document**
   - **Given** I have uploaded a document
   - **When** I remove it
   - **Then** it no longer appears on my profile

## SRS Traceability

- **FR-12** (SHALL): “The system SHALL allow the job seeker to upload supplementary documents (i.e. certificate )”

## Notes

- Open question: allowed file formats and size for supplementary documents are not stated; removing is inferred from FR-07.
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
