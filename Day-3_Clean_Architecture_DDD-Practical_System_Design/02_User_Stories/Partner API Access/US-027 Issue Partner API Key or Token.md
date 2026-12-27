# US-027 Issue Partner API Key or Token

| Field | Value |
|---|---|
| ID | US-027 |
| Title | Issue Partner API Key or Token |
| Actor | External Job Site |
| Bounded Context | Partner API Access |
| Domain | API Management |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-23 |

## Story

As an External Job Site, I want to receive a unique API key or token for my job site, so that my integration can access the platform securely.

## Acceptance Criteria

1. **Key issued**
   - **Given** my partner registration is accepted
   - **When** credentials are issued
   - **Then** I receive an API key or token that belongs only to my job site
2. **Call without a valid key**
   - **Given** I call the partner API
   - **When** the key or token is missing, unknown or expired
   - **Then** the call is refused with an authentication error

## SRS Traceability

- **FR-23** (SHOULD): “The system SHOULD issue a unique API key or token to each partner for secure access, with support for optional IP whitelisting, usage limits, and token expiration management to ensure controlled and secure integration.”

## Notes

- Depends on: [US-026 External Job Site Registration and Onboarding](../Partner%20Job%20Integration/US-026%20External%20Job%20Site%20Registration%20and%20Onboarding.md).
- Needed by: [US-028 Control Partner Access with IP Whitelist, Usage Limits and Expiry](../Partner%20API%20Access/US-028%20Control%20Partner%20Access%20with%20IP%20Whitelist%2C%20Usage%20Limits%20and%20Expiry.md), [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md), [US-117 RESTful JSON Integration API](../Partner%20API%20Access/US-117%20RESTful%20JSON%20Integration%20API.md), [US-119 OAuth 2.0 API Authentication](../Partner%20API%20Access/US-119%20OAuth%202.0%20API%20Authentication.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
