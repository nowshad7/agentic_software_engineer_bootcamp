# US-038 Access API Schema and Validation Rules

| Field | Value |
|---|---|
| ID | US-038 |
| Title | Access API Schema and Validation Rules |
| Actor | External Job Site |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-34 |

## Story

As an External Job Site, I want access to the up-to-date API schema (for example through Swagger) and the detailed field validation rules, so that my job postings are correctly formatted and structured.

## Acceptance Criteria

1. **Schema published**
   - **Given** I am a partner
   - **When** I open the API documentation
   - **Then** I see the current schema with every field, its type and its validation rules
2. **Schema is current**
   - **Given** the API schema has changed
   - **When** I open the documentation
   - **Then** it shows the changed schema

## SRS Traceability

- **FR-34** (SHOULD): “The system SHOULD provide access to the up-to-date API schema (e.g., via Swagger) and detailed field validation rules to ensure proper formatting and structure of job postings submitted through the API.”

## Notes

- Depends on: [US-118 API Documentation with Examples and Testing Tools](../Partner%20API%20Access/US-118%20API%20Documentation%20with%20Examples%20and%20Testing%20Tools.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
