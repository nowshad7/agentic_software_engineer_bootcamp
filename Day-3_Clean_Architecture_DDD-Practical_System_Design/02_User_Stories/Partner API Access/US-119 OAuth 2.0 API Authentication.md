# US-119 OAuth 2.0 API Authentication

| Field | Value |
|---|---|
| ID | US-119 |
| Title | OAuth 2.0 API Authentication |
| Actor | External Job Site |
| Bounded Context | Partner API Access |
| Domain | API Management |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-113 |

## Story

As an External Job Site, I want to authenticate and be authorised with OAuth 2.0, so that my access follows an established security standard.

## Acceptance Criteria

1. **Get a token**
   - **Given** I hold partner client credentials
   - **When** I request an access token through OAuth 2.0
   - **Then** I receive a token with an expiry
2. **Use the token**
   - **Given** I hold a valid token
   - **When** I call the API with it
   - **Then** the call is authorised for my partner scope only
3. **Expired token**
   - **Given** my token has expired
   - **When** I call the API with it
   - **Then** the call is refused

## SRS Traceability

- **FR-113** (SHOULD): “The system SHOULD implement OAuth 2.0 for API authentication and authorization.”

## Notes

- Open question: which OAuth 2.0 grant type partners use (client credentials assumed).
- Depends on: [US-027 Issue Partner API Key or Token](../Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
