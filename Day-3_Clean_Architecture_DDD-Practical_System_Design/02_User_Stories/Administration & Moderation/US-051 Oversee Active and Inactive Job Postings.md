# US-051 Oversee Active and Inactive Job Postings

| Field | Value |
|---|---|
| ID | US-051 |
| Title | Oversee Active and Inactive Job Postings |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-45 |

## Story

As a MoL / PEF Administrator, I want to view active and inactive job postings and the changes made to them, so that I can oversee what is published on the platform.

## Acceptance Criteria

1. **Filter by state**
   - **Given** there are active and inactive postings
   - **When** I filter postings by active or inactive
   - **Then** the matching postings are listed
2. **See changes**
   - **Given** a posting has been edited
   - **When** I open it
   - **Then** I see its change history

## SRS Traceability

- **FR-45** (SHALL): “The system SHALL allow administrators to oversee job offerings by viewing active and inactive postings, changes in posts, and to suspend or remove job offerings that are deemed inappropriate or violate platform policies.”

## Notes

- Depends on: [US-083 Job Status Change History](../Job%20Posting/US-083%20Job%20Status%20Change%20History.md).
- Needed by: [US-052 Suspend or Remove Inappropriate Job Offerings](../Administration%20%26%20Moderation/US-052%20Suspend%20or%20Remove%20Inappropriate%20Job%20Offerings.md), [US-068 Edit Job Details and Extend Deadline](../Job%20Posting/US-068%20Edit%20Job%20Details%20and%20Extend%20Deadline.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
