# US-169 Search Help Content

| Field | Value |
|---|---|
| ID | US-169 |
| Title | Search Help Content |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-169 |

## Story

As a Job Seeker, I want to search help content, so that I find answers quickly.

## Acceptance Criteria

1. **Search**
   - **Given** I am in the help centre
   - **When** I search "reset password"
   - **Then** help items about resetting passwords are listed
2. **No result**
   - **Given** no help item matches
   - **When** I search
   - **Then** I am told nothing was found

## SRS Traceability

- **FR-169** (SHALL): “The system SHALL implement a search function for help content.”

## Notes

- Depends on: [US-167 FAQ and Help Centre by Topic and Role](../Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
