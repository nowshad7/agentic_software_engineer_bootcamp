# US-172 Rate Help Content

| Field | Value |
|---|---|
| ID | US-172 |
| Title | Rate Help Content |
| Actor | Job Seeker |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-172 |

## Story

As a Job Seeker, I want to give feedback on whether a help item helped me, so that help content is improved where it falls short.

## Acceptance Criteria

1. **Give feedback**
   - **Given** I read a help item
   - **When** I mark it helpful or not helpful
   - **Then** my feedback is recorded
2. **Administrators see results**
   - **Given** users have given feedback
   - **When** an administrator opens help feedback
   - **Then** each item shows its feedback counts

## SRS Traceability

- **FR-172** (SHALL): “The system SHALL collect user feedback on help content effectiveness.”

## Notes

- Depends on: [US-167 FAQ and Help Centre by Topic and Role](../Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
