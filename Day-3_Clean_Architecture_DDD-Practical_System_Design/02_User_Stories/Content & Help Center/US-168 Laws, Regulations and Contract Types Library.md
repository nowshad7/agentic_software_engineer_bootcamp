# US-168 Laws, Regulations and Contract Types Library

| Field | Value |
|---|---|
| ID | US-168 |
| Title | Laws, Regulations and Contract Types Library |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-167 |

## Story

As a Job Seeker, I want a list of labour laws, regulations and contract type regulations, so that I understand my rights and the terms of the jobs I apply for.

## Acceptance Criteria

1. **Browse**
   - **Given** I open the help centre
   - **When** I open laws and regulations
   - **Then** the list of laws, regulations and contract type regulations is shown
2. **Contract types**
   - **Given** a job posting shows a contract type
   - **When** I open the regulations for that contract type
   - **Then** the related regulation is shown

## SRS Traceability

- **FR-167** (SHALL): “The system SHALL provide a comprehensive FAQ and help center. In addition, list of laws, regulations and contract types regulations.”

## Notes

- Assumption: linking from a job's contract type to its regulation is inferred. Useful to employers too.
- Depends on: [US-167 FAQ and Help Centre by Topic and Role](../Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md), [US-063 Set Contract Type, Education Level and Work Format](../Job%20Posting/US-063%20Set%20Contract%20Type%2C%20Education%20Level%20and%20Work%20Format.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
