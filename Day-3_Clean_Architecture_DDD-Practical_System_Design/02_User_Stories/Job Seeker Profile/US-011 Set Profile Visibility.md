# US-011 Set Profile Visibility

| Field | Value |
|---|---|
| ID | US-011 |
| Title | Set Profile Visibility |
| Actor | Job Seeker |
| Bounded Context | Job Seeker Profile |
| Domain | Job Seeker Profile |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-10 |

## Story

As a Job Seeker, I want to set my profile visibility to public or private, so that I control who can see my profile.

## Acceptance Criteria

1. **Set private**
   - **Given** my profile is public
   - **When** I set it to private
   - **Then** employers can no longer find or open my profile through candidate search or recommendations
2. **Set public**
   - **Given** my profile is private
   - **When** I set it to public
   - **Then** my profile can appear to employers in candidate search and recommendations
3. **Setting is remembered**
   - **Given** I have chosen a visibility
   - **When** I sign in again
   - **Then** the same visibility is shown and applied

## SRS Traceability

- **FR-10** (SHALL): “The system SHALL provide privacy controls that allow job seekers to set visibility preferences for their profile (public or private), and request account deactivation or deletion.”

## Notes

- Assumption: private hides the profile from employer search and recommendations; the SRS says only "public or private".
- Open question: whether a private profile is still matched for my own job recommendations (assumed yes).
- Depends on: [US-001 Job Seeker Self-Registration](../Job%20Seeker%20Profile/US-001%20Job%20Seeker%20Self-Registration.md).
- Needed by: [US-013 Share Public Profile URL and QR Code](../Job%20Seeker%20Profile/US-013%20Share%20Public%20Profile%20URL%20and%20QR%20Code.md), [US-102 Respect Candidate Privacy in Recommendations](../Recommendation/US-102%20Respect%20Candidate%20Privacy%20in%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
