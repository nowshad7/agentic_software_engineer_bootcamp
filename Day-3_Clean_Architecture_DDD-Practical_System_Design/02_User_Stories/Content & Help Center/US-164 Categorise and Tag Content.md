# US-164 Categorise and Tag Content

| Field | Value |
|---|---|
| ID | US-164 |
| Title | Categorise and Tag Content |
| Actor | MoL / PEF Administrator |
| Bounded Context | Content & Help Center |
| Domain | Content Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-164 |

## Story

As a MoL / PEF Administrator, I want to categorise and tag content, so that content is organised and easy to find.

## Acceptance Criteria

1. **Categorise**
   - **Given** I am writing an article
   - **When** I choose a category and add tags
   - **Then** they are saved with the article
2. **Browse by category**
   - **Given** articles have categories
   - **When** a user opens a category
   - **Then** only articles in that category are listed

## SRS Traceability

- **FR-164** (SHALL): “The system SHALL provide content categorization and tagging for organization.”

## Notes

- Depends on: [US-162 Publish News Articles and Announcements](../Content%20%26%20Help%20Center/US-162%20Publish%20News%20Articles%20and%20Announcements.md).
- Needed by: [US-165 Relevant News on My Dashboard](../Content%20%26%20Help%20Center/US-165%20Relevant%20News%20on%20My%20Dashboard.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
