# US-033 View Submission Logs

| Field | Value |
|---|---|
| ID | US-033 |
| Title | View Submission Logs |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-28 |

## Story

As an External Job Site, I want to view logs of my job submissions, so that I can monitor and troubleshoot my integration.

## Acceptance Criteria

1. **See my submissions**
   - **Given** I have submitted jobs
   - **When** I open the submission logs
   - **Then** each submission is listed with time, job ID if any, response code and message
2. **Only my own logs**
   - **Given** other partners also submit jobs
   - **When** I open the submission logs
   - **Then** I see only submissions made with my credentials

## SRS Traceability

- **FR-28** (SHOULD): “The system SHOULD grant external platforms access to view submission logs for monitoring and troubleshooting purposes.”

## Notes

- Assumption: partners see only their own logs.
- Depends on: [US-030 Clear API Response Codes and Messages](../Partner%20Job%20Integration/US-030%20Clear%20API%20Response%20Codes%20and%20Messages.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
