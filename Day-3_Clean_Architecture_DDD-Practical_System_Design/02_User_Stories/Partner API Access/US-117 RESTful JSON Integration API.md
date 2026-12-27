# US-117 RESTful JSON Integration API

| Field | Value |
|---|---|
| ID | US-117 |
| Title | RESTful JSON Integration API |
| Actor | External Job Site |
| Bounded Context | Partner API Access |
| Domain | API Management |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-110, FR-111 |

## Story

As an External Job Site, I want a comprehensive RESTful API with JSON data as the main way to integrate, so that I can integrate with standard tools.

## Acceptance Criteria

1. **JSON in and out**
   - **Given** I call the API
   - **When** I send a JSON request
   - **Then** the response is JSON
2. **Resource-oriented**
   - **Given** I integrate with the API
   - **When** I create, read, update or close a job
   - **Then** each operation uses the matching REST method on a job resource
3. **Wrong content type**
   - **Given** I call the API
   - **When** I send a non-JSON body
   - **Then** the request is refused with an error

## SRS Traceability

- **FR-110** (SHOULD): “The system SHOULD provide a comprehensive API framework for integration with external systems.”
- **FR-111** (SHOULD): “The system SHOULD implement RESTful APIs with JSON data format as the primary integration method.”

## Notes

- Depends on: [US-027 Issue Partner API Key or Token](../Partner%20API%20Access/US-027%20Issue%20Partner%20API%20Key%20or%20Token.md).
- Needed by: [US-118 API Documentation with Examples and Testing Tools](../Partner%20API%20Access/US-118%20API%20Documentation%20with%20Examples%20and%20Testing%20Tools.md), [US-120 API Versioning for Backward Compatibility](../Partner%20API%20Access/US-120%20API%20Versioning%20for%20Backward%20Compatibility.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
