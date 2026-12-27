# US-030 Clear API Response Codes and Messages

| Field | Value |
|---|---|
| ID | US-030 |
| Title | Clear API Response Codes and Messages |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-27 |

## Story

As an External Job Site, I want clear API response codes with descriptive messages for success, failure, duplicates and validation errors, so that I can tell exactly what happened to each job I send and fix problems quickly.

## Acceptance Criteria

1. **Distinct outcomes**
   - **Given** I submit jobs through the API
   - **When** a job succeeds, fails, is a duplicate or has validation errors
   - **Then** each outcome returns its own response code with a descriptive message
2. **Validation detail**
   - **Given** my job has validation errors
   - **When** the response is returned
   - **Then** the message names each field that failed and why
3. **Responses logged**
   - **Given** the API has returned a response
   - **When** I or MoL look at the logs
   - **Then** the request and its response are recorded

## SRS Traceability

- **FR-27** (SHOULD): “The system SHOULD implement comprehensive error handling and response logging by providing clear API response codes with descriptive messages for success, failure, duplicates, and validation errors.”

## Notes

- Open question: the rule for detecting a duplicate job is not stated.
- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md).
- Needed by: [US-032 Test Integration in a Sandbox](../Partner%20Job%20Integration/US-032%20Test%20Integration%20in%20a%20Sandbox.md), [US-033 View Submission Logs](../Partner%20Job%20Integration/US-033%20View%20Submission%20Logs.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
