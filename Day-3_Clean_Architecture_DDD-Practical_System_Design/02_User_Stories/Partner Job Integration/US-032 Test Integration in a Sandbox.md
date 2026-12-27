# US-032 Test Integration in a Sandbox

| Field | Value |
|---|---|
| ID | US-032 |
| Title | Test Integration in a Sandbox |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-26 |

## Story

As an External Job Site, I want a testing environment to validate my integration, so that I can fix problems before my jobs go live.

## Acceptance Criteria

1. **Sandbox submission**
   - **Given** I have sandbox credentials
   - **When** I push a job to the testing environment
   - **Then** it is validated by the same rules as production
   - **And** it is never shown to job seekers
2. **Test results**
   - **Given** I have pushed test jobs
   - **When** I look at the results
   - **Then** I see the same response codes and messages production would return

## SRS Traceability

- **FR-26** (SHOULD): “The system SHOULD provide a testing environment for external job sites to validate their integration.”

## Notes

- Assumption: the sandbox uses the same validation rules as production.
- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-030 Clear API Response Codes and Messages](../Partner%20Job%20Integration/US-030%20Clear%20API%20Response%20Codes%20and%20Messages.md).
- Needed by: [US-118 API Documentation with Examples and Testing Tools](../Partner%20API%20Access/US-118%20API%20Documentation%20with%20Examples%20and%20Testing%20Tools.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
