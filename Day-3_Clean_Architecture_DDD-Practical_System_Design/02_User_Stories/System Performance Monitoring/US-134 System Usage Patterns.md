# US-134 System Usage Patterns

| Field | Value |
|---|---|
| ID | US-134 |
| Title | System Usage Patterns |
| Actor | MoL / PEF Administrator |
| Bounded Context | System Performance Monitoring |
| Domain | Platform Monitoring |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-130 |

## Story

As a MoL / PEF Administrator, I want system usage patterns monitored, including peak times, popular features and user engagement, so that capacity and improvements go where users need them.

## Acceptance Criteria

1. **Peak times**
   - **Given** usage has been recorded
   - **When** I open usage patterns
   - **Then** I see usage by hour and day with the peaks marked
2. **Popular features and engagement**
   - **Given** usage has been recorded
   - **When** I open usage patterns
   - **Then** I see the most used features and user engagement figures

## SRS Traceability

- **FR-130** (SHOULD): “The system SHOULD monitor system usage patterns including peak times, popular features, and user engagement.”

## Notes

- Depends on: [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md), [US-122 Track Employer Activity](../Activity%20Tracking/US-122%20Track%20Employer%20Activity.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
