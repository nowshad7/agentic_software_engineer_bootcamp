# US-028 Control Partner Access with IP Whitelist, Usage Limits and Expiry

| Field | Value |
|---|---|
| ID | US-028 |
| Title | Control Partner Access with IP Whitelist, Usage Limits and Expiry |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner API Access |
| Domain | API Management |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-23 |

## Story

As a MoL / PEF Administrator, I want to set optional IP whitelisting, usage limits and token expiration for each partner key, so that partner integrations stay controlled and secure.

## Acceptance Criteria

1. **IP whitelist**
   - **Given** a partner key has an IP whitelist
   - **When** a call with that key comes from an IP address not on the list
   - **Then** the call is refused
2. **Usage limit**
   - **Given** a partner key has a usage limit
   - **When** the partner exceeds it
   - **Then** further calls are refused with a message that the limit is reached
3. **Token expiry**
   - **Given** a partner token has an expiry date
   - **When** the date passes
   - **Then** calls with that token are refused until a new token is issued
4. **Controls are optional**
   - **Given** a partner key has no IP whitelist
   - **When** a call comes from any IP address with a valid key
   - **Then** the call is accepted

## SRS Traceability

- **FR-23** (SHOULD): “The system SHOULD issue a unique API key or token to each partner for secure access, with support for optional IP whitelisting, usage limits, and token expiration management to ensure controlled and secure integration.”

## Notes

- Open question: the usage limit period (per minute, day or month) is not stated.
- Depends on: [US-027 Issue Partner API Key or Token](../Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
