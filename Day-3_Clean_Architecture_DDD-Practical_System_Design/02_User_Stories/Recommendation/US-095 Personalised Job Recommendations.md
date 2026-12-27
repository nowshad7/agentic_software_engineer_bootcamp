# US-095 Personalised Job Recommendations

| Field | Value |
|---|---|
| ID | US-095 |
| Title | Personalised Job Recommendations |
| Actor | Job Seeker |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-85, FR-89 |

## Story

As a Job Seeker, I want personalised job recommendations based on my profile, preferences and platform activity, taking location, salary expectations and work arrangement into account, so that I find jobs that suit me without searching.

## Acceptance Criteria

1. **Profile and preferences**
   - **Given** my profile and preferences are saved
   - **When** I open my recommendations
   - **Then** the recommended jobs fit my profile and preferences
2. **Location, salary and work arrangement**
   - **Given** I prefer Online work in Hebron with a minimum salary
   - **When** recommendations are generated
   - **Then** jobs that clash with my location, salary expectation or work arrangement rank lower or are left out
3. **Activity counts**
   - **Given** I have viewed and saved several accounting jobs
   - **When** recommendations are next generated
   - **Then** similar jobs are recommended

## SRS Traceability

- **FR-85** (SHALL): “The system SHALL provide personalized job recommendations for job seekers based on their profile, preferences, and platform activity.”
- **FR-89** (SHALL): “The system SHALL consider location, salary expectations, and work arrangement preferences in recommendations.”

## Notes

- Depends on: [US-088 Ranked Matching Jobs for Job Seeker](../Matching/US-088%20Ranked%20Matching%20Jobs%20for%20Job%20Seeker.md), [US-010 Set Job Preferences](../Job%20Seeker%20Profile/US-010%20Set%20Job%20Preferences.md), [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md).
- Needed by: [US-009 Profile Completion Recommendation](../Job%20Seeker%20Profile/US-009%20Profile%20Completion%20Recommendation.md), [US-077 Recommended Jobs on Login](../Recommendation/US-077%20Recommended%20Jobs%20on%20Login.md), [US-096 Collaborative Filtering Recommendations](../Recommendation/US-096%20Collaborative%20Filtering%20Recommendations.md), [US-153 Weekly Job Recommendations](../Recommendation/US-153%20Weekly%20Job%20Recommendations.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
