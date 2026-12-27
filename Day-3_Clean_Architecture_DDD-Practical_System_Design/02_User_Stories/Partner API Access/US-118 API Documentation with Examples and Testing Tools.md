# US-118 API Documentation with Examples and Testing Tools

| Field | Value |
|---|---|
| ID | US-118 |
| Title | API Documentation with Examples and Testing Tools |
| Actor | External Job Site |
| Bounded Context | Partner API Access |
| Domain | API Management |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-112 |

## Story

As an External Job Site, I want detailed API documentation with examples and testing tools, so that I can build and test my integration on my own.

## Acceptance Criteria

1. **Examples**
   - **Given** I open the API documentation
   - **When** I look at an operation
   - **Then** I see an example request and response
2. **Try it**
   - **Given** I am in the API documentation
   - **When** I try an operation with my sandbox credentials
   - **Then** I see the live response

## SRS Traceability

- **FR-112** (SHOULD): “The system SHOULD provide detailed API documentation with examples and testing tools.”

## Notes

- Depends on: [US-117 RESTful JSON Integration API](../Partner%20API%20Access/US-117%20RESTful%20JSON%20Integration%20API.md), [US-032 Test Integration in a Sandbox](../Partner%20Job%20Integration/US-032%20Test%20Integration%20in%20a%20Sandbox.md).
- Needed by: [US-038 Access API Schema and Validation Rules](../Partner%20Job%20Integration/US-038%20Access%20API%20Schema%20and%20Validation%20Rules.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
