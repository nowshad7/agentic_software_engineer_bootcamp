# US-005 Upload CV

| Field | Value |
|---|---|
| ID | US-005 |
| Title | Upload CV |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-04 |

## Story

As a Job Seeker, I want to upload my resume/CV as a PDF, DOCX or TXT file, so that I can share my full CV and let the platform read it.

## Acceptance Criteria

1. **Upload a supported format**
   - **Given** I am signed in as a job seeker
   - **When** I upload a CV file in PDF, DOCX or TXT format
   - **Then** the file is stored against my profile
   - **And** it is offered to the AI engine for parsing
2. **Unsupported format**
   - **Given** I am signed in as a job seeker
   - **When** I upload a CV in any other format
   - **Then** the upload is refused
   - **And** the message lists PDF, DOCX and TXT as the accepted formats
3. **Replace the CV**
   - **Given** I already have a CV on my profile
   - **When** I upload a new CV
   - **Then** the new file becomes my current CV

## SRS Traceability

- **FR-04** (SHALL): “The system SHALL support resume/CV upload in common formats (PDF, DOCX, TXT).”

## Notes

- Assumption: one current CV per job seeker; replacing it is inferred from FR-07 (edit at any time).
- Open question: maximum file size is not stated.
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md).
- Needed by: [US-006 Auto-Fill Profile from CV](../Document%20Intelligence%20%28CV%20%26%20Job%20Ad%20Analysis%29/US-006%20Auto-Fill%20Profile%20from%20CV.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
