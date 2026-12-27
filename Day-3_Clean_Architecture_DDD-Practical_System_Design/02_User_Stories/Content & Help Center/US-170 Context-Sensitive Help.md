# US-170 Context-Sensitive Help

| Field | Value |
|---|---|
| ID | US-170 |
| Title | Context-Sensitive Help |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-170 |

## Story

As a Job Seeker, I want help that relates to the page I am on, so that I get help without leaving my task.

## Acceptance Criteria

1. **Help on a page**
   - **Given** I am on the CV upload page
   - **When** I open help
   - **Then** help about uploading a CV is shown
2. **Field help**
   - **Given** I am filling the job preferences form
   - **When** I open help next to a field
   - **Then** an explanation of that field is shown

## SRS Traceability

- **FR-170** (SHALL): “The system SHALL provide context-sensitive help throughout the platform.”

## Notes

- Depends on: [US-167 FAQ and Help Centre by Topic and Role](../Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
