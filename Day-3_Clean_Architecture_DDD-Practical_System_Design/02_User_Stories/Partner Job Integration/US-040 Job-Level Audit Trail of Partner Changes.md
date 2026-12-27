# US-040 Job-Level Audit Trail of Partner Changes

| Field | Value |
|---|---|
| ID | US-040 |
| Title | Job-Level Audit Trail of Partner Changes |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-36 |

## Story

As a MoL / PEF Administrator, I want to see, for each job, which external job site created or modified it, in the MoL admin dashboard, so that I have traceability and accountability for partner jobs.

## Acceptance Criteria

1. **Creation recorded**
   - **Given** a partner pushed a job
   - **When** I open that job in the MoL admin dashboard
   - **Then** I see which external job site created it and when
2. **Changes recorded**
   - **Given** a partner updated the job
   - **When** I open the job's audit trail
   - **Then** each change shows the external job site, the time and what changed

## SRS Traceability

- **FR-36** (SHOULD): “The system SHOULD maintain an audit trail at the job level, recording which external job site created or modified each posting, and display this information within the MoL admin dashboard for traceability and accountability.”

## Notes

- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-035 Synchronise Job Updates by Job ID](../Partner%20Job%20Integration/US-035%20Synchronise%20Job%20Updates%20by%20Job%20ID.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
