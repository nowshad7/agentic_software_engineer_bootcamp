# US-120 API Versioning for Backward Compatibility

| Field | Value |
|---|---|
| ID | US-120 |
| Title | API Versioning for Backward Compatibility |
| Actor | External Job Site |
| Bounded Context | Partner API Access |
| Domain | API Management |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-114 |

## Story

As an External Job Site, I want the API to be versioned, so that my integration keeps working when the API changes.

## Acceptance Criteria

1. **Call a version**
   - **Given** versions 1 and 2 of the API exist
   - **When** I call version 1
   - **Then** I get version 1 behaviour
2. **Breaking change**
   - **Given** a breaking change is needed
   - **When** it is released
   - **Then** it goes into a new version and the old version keeps working

## SRS Traceability

- **FR-114** (SHOULD): “The system SHOULD support API versioning to ensure backward compatibility.”

## Notes

- Open question: how long old versions are supported is not stated.
- Depends on: [US-117 RESTful JSON Integration API](../Partner%20API%20Access/US-117%20RESTful%20JSON%20Integration%20API.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
