# US-029 Push a Job via the Push API

| Field | Value |
|---|---|
| ID | US-029 |
| Title | Push a Job via the Push API |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-24, FR-29 |

## Story

As an External Job Site, I want to submit job opportunities directly through a secure RESTful Push API and get a unique job ID back, so that my jobs reach the platform without manual re-entry and I can keep my records in sync.

## Acceptance Criteria

1. **Successful push**
   - **Given** I hold a valid API key and send a job that passes validation
   - **When** I push it to the Push API over a secure connection
   - **Then** the job is accepted
   - **And** the response contains a unique job ID for that job
2. **Job is tagged**
   - **Given** my job has been accepted
   - **When** it is published
   - **Then** it carries my source platform name and a backlink to my original advertisement
3. **Invalid job**
   - **Given** I push a job with a missing required field
   - **When** the API validates it
   - **Then** the job is rejected with a validation error response

## SRS Traceability

- **FR-24** (SHOULD): “The system SHOULD support job posting via a secure RESTful Push API, allowing external platforms to submit job opportunities directly to the job matching system.”
- **FR-29** (SHOULD): “The system SHOULD return a unique job ID as a confirmation response after a job is successfully pushed via the API, enabling accurate record-keeping and integration synchronization for external systems.”

## Notes

- Depends on: [US-027 Issue Partner API Key or Token](../Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md), [US-031 Configure Data Mapping to the Standard Schema](../Partner%20Job%20Integration/US-031%20Configure%20Data%20Mapping%20to%20the%20Standard%20Schema.md).
- Needed by: [US-030 Clear API Response Codes and Messages](../Partner%20Job%20Integration/US-030%20Clear%20API%20Response%20Codes%20and%20Messages.md), [US-032 Test Integration in a Sandbox](../Partner%20Job%20Integration/US-032%20Test%20Integration%20in%20a%20Sandbox.md), [US-034 Tag Partner Jobs with Source and Backlink](../Partner%20Job%20Integration/US-034%20Tag%20Partner%20Jobs%20with%20Source%20and%20Backlink.md), [US-035 Synchronise Job Updates by Job ID](../Partner%20Job%20Integration/US-035%20Synchronise%20Job%20Updates%20by%20Job%20ID.md), [US-036 Partner Sync Dashboard](../Partner%20Job%20Integration/US-036%20Partner%20Sync%20Dashboard.md), [US-037 Integration Usage Statistics](../Partner%20Job%20Integration/US-037%20Integration%20Usage%20Statistics.md), [US-040 Job-Level Audit Trail of Partner Changes](../Partner%20Job%20Integration/US-040%20Job-Level%20Audit%20Trail%20of%20Partner%20Changes.md), [US-109 Synchronisation Logs and Failure Handling](../Partner%20Job%20Integration/US-109%20Synchronisation%20Logs%20and%20Failure%20Handling.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
