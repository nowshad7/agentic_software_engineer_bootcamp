# US-037 Integration Usage Statistics

| Field | Value |
|---|---|
| ID | US-037 |
| Title | Integration Usage Statistics |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-33 |

## Story

As an External Job Site, I want periodic or real-time access to usage statistics such as the number of my jobs submitted, matched and viewed, so that I can track the performance of my integration and report on it.

## Acceptance Criteria

1. **View statistics**
   - **Given** I have submitted jobs
   - **When** I open usage statistics
   - **Then** I see the number of jobs submitted, matched and viewed
2. **Choose a period**
   - **Given** I am viewing usage statistics
   - **When** I choose a period
   - **Then** the figures cover that period

## SRS Traceability

- **FR-33** (SHOULD): “The system SHOULD also offer periodic or real-time access to integration usage statistics—such as the number of jobs submitted, matched, and viewed—for transparency, performance tracking, and reporting purposes.”

## Notes

- Open question: whether "periodic" means a scheduled report sent to the partner or a period filter.
- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
