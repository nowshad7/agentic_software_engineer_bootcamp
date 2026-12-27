# US-162 Publish News Articles and Announcements

| Field | Value |
|---|---|
| ID | US-162 |
| Title | Publish News Articles and Announcements |
| Actor | MoL / PEF Administrator |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-161, FR-162 |

## Story

As a MoL / PEF Administrator, I want a content management system to create, edit and publish articles and announcements, so that users get news and updates from MoL and PEF.

## Acceptance Criteria

1. **Create and publish**
   - **Given** I am an authorised administrator
   - **When** I write an article and publish it
   - **Then** it is visible to users
2. **Edit**
   - **Given** an article is published
   - **When** I edit it and save
   - **Then** users see the edited version
3. **Draft**
   - **Given** I am writing an article
   - **When** I save it without publishing
   - **Then** it is not visible to users

## SRS Traceability

- **FR-161** (SHALL): “The system SHALL provide a content management system (CMS) for publishing news and updates.”
- **FR-162** (SHALL): “The system SHALL allow administrators to create, edit, and publish articles and announcements.”

## Notes

- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-163 Rich Text, Images and Embedded Media in Content](../Content%20%26%20Help%20Center/US-163%20Rich%20Text%2C%20Images%20and%20Embedded%20Media%20in%20Content.md), [US-164 Categorise and Tag Content](../Content%20%26%20Help%20Center/US-164%20Categorise%20and%20Tag%20Content.md), [US-166 Search the News Archive](../Content%20%26%20Help%20Center/US-166%20Search%20the%20News%20Archive.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
