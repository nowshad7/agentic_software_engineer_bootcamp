# US-039 Configure Source Attribution Visibility

| Field | Value |
|---|---|
| ID | US-039 |
| Title | Configure Source Attribution Visibility |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-35 |

## Story

As an External Job Site, I want to choose whether my source attribution appears publicly on job postings or only in the admin panel and system logs, so that my brand is shown the way I prefer.

## Acceptance Criteria

1. **Public attribution**
   - **Given** I set attribution to public
   - **When** a job seeker views one of my jobs
   - **Then** the source platform name is shown on the posting
2. **Admin-only attribution**
   - **Given** I set attribution to admin only
   - **When** a job seeker views one of my jobs
   - **Then** the source platform name is not shown
   - **And** it is still visible in the admin panel and system logs

## SRS Traceability

- **FR-35** (SHOULD): “The system SHOULD provide an option for source platforms to configure whether their attribution (e.g., source platform name) appears publicly on job postings or is only visible within the admin panel and system logs.”

## Notes

- Open question: FR-30 (SHALL) requires a source tag and backlink on each job; confirm whether admin-only attribution also hides the backlink.
- Depends on: [US-034 Tag Partner Jobs with Source and Backlink](../Partner%20Job%20Integration/US-034%20Tag%20Partner%20Jobs%20with%20Source%20and%20Backlink.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
