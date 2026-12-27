# US-034 Tag Partner Jobs with Source and Backlink

| Field | Value |
|---|---|
| ID | US-034 |
| Title | Tag Partner Jobs with Source and Backlink |
| Actor | System |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-30 |

## Story

As the System, I want to tag each job post from an external site with the source platform name and a backlink to the original advertisement, so that job seekers and MoL know where each job came from and can reach the original.

## Acceptance Criteria

1. **Tag on import**
   - **Given** a job arrives from samplejobsite.ps
   - **When** it is saved on the platform
   - **Then** it is tagged "Source: samplejobsite.ps"
   - **And** it holds a backlink to the original advertisement
2. **Backlink works**
   - **Given** a tagged partner job is published
   - **When** a job seeker follows the backlink
   - **Then** the original job advertisement opens on the source site

## SRS Traceability

- **FR-30** (SHALL): “The system SHALL automatically tag each job post with the name of the source platform (e.g., “Source: samplejobsite.ps”) and include a backlink to the original job advertisement.”

## Notes

- Open question: what happens when a partner job has no original advertisement URL; FR-30 assumes one exists.
- Depends on: [US-029 Push a Job via the Push API](../Partner%20Job%20Integration/US-029%20Push%20a%20Job%20via%20the%20Push%20API.md).
- Needed by: [US-039 Configure Source Attribution Visibility](../Partner%20Job%20Integration/US-039%20Configure%20Source%20Attribution%20Visibility.md), [US-107 Pull Jobs from External Sites](../Partner%20Job%20Integration/US-107%20Pull%20Jobs%20from%20External%20Sites.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
