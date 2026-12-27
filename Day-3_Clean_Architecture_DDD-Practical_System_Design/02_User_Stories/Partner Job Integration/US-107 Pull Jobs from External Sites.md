# US-107 Pull Jobs from External Sites

| Field | Value |
|---|---|
| ID | US-107 |
| Title | Pull Jobs from External Sites |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-100 |

## Story

As a MoL / PEF Administrator, I want to import jobs from external sites with a pull integration, so that jobs from partners that cannot push still reach job seekers.

## Acceptance Criteria

1. **Configure pull**
   - **Given** a partner exposes its jobs for import
   - **When** I configure a pull source for it
   - **Then** the source is saved with its address and mapping
2. **Import**
   - **Given** a pull source is configured
   - **When** an import runs
   - **Then** new jobs are imported and tagged with their source
   - **And** updated jobs are updated
   - **And** the run is written to the sync log

## SRS Traceability

- **FR-100** (SHOULD): “The system SHOULD support both pull (importing jobs from external sites) and push (exporting jobs to external sites) integration models.”

## Notes

- Depends on: [US-106 Transform Partner Jobs to the Platform Standard](../Partner%20Job%20Integration/US-106%20Transform%20Partner%20Jobs%20to%20the%20Platform%20Standard.md), [US-034 Tag Partner Jobs with Source and Backlink](../Partner%20Job%20Integration/US-034%20Tag%20Partner%20Jobs%20with%20Source%20and%20Backlink.md).
- Needed by: [US-109 Synchronisation Logs and Failure Handling](../Partner%20Job%20Integration/US-109%20Synchronisation%20Logs%20and%20Failure%20Handling.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
