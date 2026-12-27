# US-109 Synchronisation Logs and Failure Handling

| Field | Value |
|---|---|
| ID | US-109 |
| Title | Synchronisation Logs and Failure Handling |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-101 |

## Story

As a MoL / PEF Administrator, I want synchronisation logs with error handling for failed integrations, so that I can see what failed and fix it.

## Acceptance Criteria

1. **Run logged**
   - **Given** a synchronisation runs
   - **When** it ends
   - **Then** the log records the partner, time, number of jobs processed, succeeded and failed
2. **Failure detail**
   - **Given** a job failed to synchronise
   - **When** I open the log entry
   - **Then** I see the error for that job
3. **Failure does not stop the run**
   - **Given** one job in a batch fails
   - **When** the synchronisation continues
   - **Then** the other jobs are still processed

## SRS Traceability

- **FR-101** (SHOULD): “The system SHOULD maintain synchronization logs and provide error handling for failed integrations.”

## Notes

- Assumption: one failed job does not stop the batch.
- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-107 Pull Jobs from External Sites](../Partner%20Job%20Integration/US-107%20Pull%20Jobs%20from%20External%20Sites.md).
- Needed by: [US-110 Scheduled and On-Demand Synchronisation](../Partner%20Job%20Integration/US-110%20Scheduled%20and%20On-Demand%20Synchronisation.md), [US-111 Integration Monitoring Dashboard](../Partner%20Job%20Integration/US-111%20Integration%20Monitoring%20Dashboard.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
