# US-035 Synchronise Job Updates by Job ID

| Field | Value |
|---|---|
| ID | US-035 |
| Title | Synchronise Job Updates by Job ID |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-31, FR-98 |

## Story

As an External Job Site, I want to update a job I sent, using its assigned job ID, for deadline extensions, description edits, or early closure, deletion or deactivation, so that the platform always shows the same job details as my site.

## Acceptance Criteria

1. **Extend a deadline**
   - **Given** I pushed a job and hold its job ID
   - **When** I send a deadline extension for that job ID
   - **Then** the job on the platform shows the new deadline
2. **Edit a description**
   - **Given** I pushed a job and hold its job ID
   - **When** I send an edited description
   - **Then** the platform shows the new description
3. **Close early**
   - **Given** I pushed a job and hold its job ID
   - **When** I send an early closure, deletion or deactivation
   - **Then** the job is no longer shown to job seekers
4. **Unknown or foreign job ID**
   - **Given** I send an update
   - **When** the job ID does not exist or belongs to another partner
   - **Then** the update is refused with an error response

## SRS Traceability

- **FR-31** (SHOULD): “The system SHOULD support job synchronization of updates via the API, enabling external job sites to modify job details—such as deadline extensions, description edits, or early closure/deletion/deactivation—using the assigned job ID.”
- **FR-98** (SHOULD): “The system SHOULD provide APIs for real-time job data synchronization with external job sites.”

## Notes

- Assumption: a partner can update only jobs it created.
- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md).
- Needed by: [US-036 Partner Sync Dashboard](../Partner%20Job%20Integration/US-036%20Partner%20Sync%20Dashboard.md), [US-040 Job-Level Audit Trail of Partner Changes](../Partner%20Job%20Integration/US-040%20Job-Level%20Audit%20Trail%20of%20Partner%20Changes.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
