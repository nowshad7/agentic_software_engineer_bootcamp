# US-036 Partner Sync Dashboard

| Field | Value |
|---|---|
| ID | US-036 |
| Title | Partner Sync Dashboard |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-32 |

## Story

As an External Job Site, I want an optional sync dashboard (a lightweight web page or endpoint) showing the status of the jobs I posted via the API, so that I can see which jobs are synced, failed, pending or archived.

## Acceptance Criteria

1. **Status indicators**
   - **Given** I have pushed jobs
   - **When** I open the sync dashboard
   - **Then** each job shows one of the indicators synced, failed, pending or archived
2. **Endpoint form**
   - **Given** I prefer machine access
   - **When** I call the sync status endpoint
   - **Then** I get the same statuses as the web dashboard

## SRS Traceability

- **FR-32** (SHOULD): “The system SHOULD provide an optional sync dashboard—a lightweight web interface or endpoint—that allows partners to review the status of jobs posted via the API, including indicators for synced, failed, pending, and archived records.”

## Notes

- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-035 Synchronise Job Updates by Job ID](../Partner%20Job%20Integration/US-035%20Synchronise%20Job%20Updates%20by%20Job%20ID.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
