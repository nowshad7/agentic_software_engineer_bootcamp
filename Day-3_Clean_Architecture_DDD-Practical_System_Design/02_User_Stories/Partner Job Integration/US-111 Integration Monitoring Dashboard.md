# US-111 Integration Monitoring Dashboard

| Field | Value |
|---|---|
| ID | US-111 |
| Title | Integration Monitoring Dashboard |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-103 |

## Story

As a MoL / PEF Administrator, I want a dashboard to monitor integration status and data flow with external job sites, so that I can spot integration problems early.

## Acceptance Criteria

1. **Status per partner**
   - **Given** several partners are integrated
   - **When** I open the integration dashboard
   - **Then** each partner shows its integration status and last synchronisation time
2. **Data flow**
   - **Given** jobs are flowing in and out
   - **When** I view a partner
   - **Then** I see the number of jobs received, exported and failed over time

## SRS Traceability

- **FR-103** (SHOULD): “The system SHOULD provide a dashboard to monitor integration status and data flow with external job sites.”

## Notes

- Depends on: [US-109 Synchronisation Logs and Failure Handling](../Partner%20Job%20Integration/US-109%20Synchronisation%20Logs%20and%20Failure%20Handling.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
