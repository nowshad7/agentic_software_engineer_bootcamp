# US-171 Update Help Content

| Field | Value |
|---|---|
| ID | US-171 |
| Title | Update Help Content |
| Actor | MoL / PEF Administrator |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-171 |

## Story

As a MoL / PEF Administrator, I want to update help content as the system evolves, so that help stays accurate.

## Acceptance Criteria

1. **Edit**
   - **Given** I am an authorised administrator
   - **When** I edit a help item and publish it
   - **Then** users see the updated help
2. **Add**
   - **Given** a new feature is released
   - **When** I add a help item for it with a topic and role
   - **Then** it appears under that topic and role

## SRS Traceability

- **FR-171** (SHALL): “The system SHALL allow administrators to update help content as the system evolves.”

## Notes

- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-167 FAQ and Help Centre by Topic and Role](../Content%20%26%20Help%20Center/US-167%20FAQ%20and%20Help%20Centre%20by%20Topic%20and%20Role.md), [US-174 Videos and Interactive Help Guides](../Content%20%26%20Help%20Center/US-174%20Videos%20and%20Interactive%20Help%20Guides.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
