# US-153 Weekly Job Recommendations

| Field | Value |
|---|---|
| ID | US-153 |
| Title | Weekly Job Recommendations |
| Actor | Job Seeker |
| Bounded Context | Recommendation |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-151 |

## Story

As a Job Seeker, I want weekly job recommendations based on my search history and profile information, so that I hear about suitable jobs regularly even when I do not log in.

## Acceptance Criteria

1. **Weekly**
   - **Given** I have a profile and search history
   - **When** the weekly run happens
   - **Then** I receive job recommendations based on my search history and profile
2. **Nothing new**
   - **Given** no new suitable jobs exist this week
   - **When** the weekly run happens
   - **Then** no empty recommendation is sent
3. **Opt out**
   - **Given** I turned off weekly recommendations
   - **When** the weekly run happens
   - **Then** nothing is sent to me

## SRS Traceability

- **FR-151** (SHALL): “The system SHALL provide weekly job recommendations to job seekers based on their search history and profile information.”

## Notes

- FR-151 is listed under In-App Notifications; the Bounded Contexts file places its content in Recommendation and its delivery in Notification.
- Assumption: not sending an empty week and allowing opt-out.
- Depends on: [US-095 Personalised Job Recommendations](../Recommendation/US-095%20Personalised%20Job%20Recommendations.md), [US-154 In-App Notification Preferences](../Notification/US-154%20In-App%20Notification%20Preferences.md), [US-148 Email Notification Preferences and Digest](../Notification/US-148%20Email%20Notification%20Preferences%20and%20Digest.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
