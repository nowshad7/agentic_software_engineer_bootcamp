# US-123 Retention Policy for Activity Logs

| Field | Value |
|---|---|
| ID | US-123 |
| Title | Retention Policy for Activity Logs |
| Actor | MoL / PEF Administrator |
| Bounded Context | Activity Tracking |
| Domain | Labour Market Intelligence |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-118 |

## Story

As a MoL / PEF Administrator, I want data retention policies applied to activity logs in line with regulations, so that the platform keeps activity data only as long as the law allows.

## Acceptance Criteria

1. **Set retention**
   - **Given** I am an authorised administrator
   - **When** I set the retention period for activity logs
   - **Then** the period is saved
2. **Apply retention**
   - **Given** activity records are older than the retention period
   - **When** the retention job runs
   - **Then** those records are deleted or anonymised

## SRS Traceability

- **FR-118** (SHALL): “The system SHALL implement data retention policies for activity logs in compliance with regulations.”

## Notes

- Open question: the retention period and whether old records are deleted or anonymised depend on the applicable regulations.
- Depends on: [US-048 Define and Update System Settings](../Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md).
- Needed by: [US-012 Request Account Deactivation or Deletion](../Job%20Seeker%20Profile/US-012%20Request%20Account%20Deactivation%20or%20Deletion.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
