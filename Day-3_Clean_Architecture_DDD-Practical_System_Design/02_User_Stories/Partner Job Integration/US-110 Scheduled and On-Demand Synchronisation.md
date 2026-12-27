# US-110 Scheduled and On-Demand Synchronisation

| Field | Value |
|---|---|
| ID | US-110 |
| Title | Scheduled and On-Demand Synchronisation |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-102 |

## Story

As a MoL / PEF Administrator, I want to run synchronisation with external sites on a schedule or on demand, so that partner jobs stay current without manual work and I can refresh at once when needed.

## Acceptance Criteria

1. **Schedule**
   - **Given** a partner integration is set up
   - **When** I set a synchronisation schedule
   - **Then** synchronisation runs at the scheduled times
2. **On demand**
   - **Given** a partner integration is set up
   - **When** I start synchronisation now
   - **Then** it runs straight away and is logged

## SRS Traceability

- **FR-102** (SHOULD): “The system SHOULD support scheduled and on-demand synchronization options.”

## Notes

- Depends on: [US-109 Synchronisation Logs and Failure Handling](../Partner%20Job%20Integration/US-109%20Synchronisation%20Logs%20and%20Failure%20Handling.md).
- Needed by: [US-108 Push Platform Jobs to External Sites](../Partner%20Job%20Integration/US-108%20Push%20Platform%20Jobs%20to%20External%20Sites.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
