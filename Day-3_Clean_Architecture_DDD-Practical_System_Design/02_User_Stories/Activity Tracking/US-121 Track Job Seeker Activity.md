# US-121 Track Job Seeker Activity

| Field | Value |
|---|---|
| ID | US-121 |
| Title | Track Job Seeker Activity |
| Actor | MoL / PEF Administrator |
| Bounded Context | Activity Tracking |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-115, FR-116 |

## Story

As a MoL / PEF Administrator, I want job seeker activities recorded: profile views, job searches, applications and interactions, so that activity can be analysed and reported.

## Acceptance Criteria

1. **Recorded events**
   - **Given** a job seeker views a profile, searches, applies or interacts with a job
   - **When** the action completes
   - **Then** an activity record is stored with the job seeker, the activity type, the item concerned and the time
2. **Available for reporting**
   - **Given** activity has been recorded
   - **When** I run an activity report
   - **Then** the recorded activities are counted in it

## SRS Traceability

- **FR-115** (SHALL): “The system SHALL track and record user activities for analysis and reporting.”
- **FR-116** (SHALL): “The system SHALL monitor job seeker activities including profile views, job searches, applications, and interactions.”

## Notes

- Assumption: the recorded fields; FR-116 lists the activity types only.
- Depends on: [US-055 Sign In with Username and Password](../Identity%20%26%20Access/US-055%20Sign%20In%20with%20Username%20and%20Password.md).
- Needed by: [US-054 Download Registration, Search, Interaction and System Reports](../Labour%20Market%20Analytics/US-054%20Download%20Registration%2C%20Search%2C%20Interaction%20and%20System%20Reports.md), [US-095 Personalised Job Recommendations](../Recommendation/US-095%20Personalised%20Job%20Recommendations.md), [US-096 Collaborative Filtering Recommendations](../Recommendation/US-096%20Collaborative%20Filtering%20Recommendations.md), [US-097 Content-Based Job Recommendations](../Recommendation/US-097%20Content-Based%20Job%20Recommendations.md), [US-125 Employment Statistics and Key Metrics](../Labour%20Market%20Analytics/US-125%20Employment%20Statistics%20and%20Key%20Metrics.md), [US-133 Matching Algorithm Performance Metrics](../System%20Performance%20Monitoring/US-133%20Matching%20Algorithm%20Performance%20Metrics.md), [US-134 System Usage Patterns](../System%20Performance%20Monitoring/US-134%20System%20Usage%20Patterns.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
