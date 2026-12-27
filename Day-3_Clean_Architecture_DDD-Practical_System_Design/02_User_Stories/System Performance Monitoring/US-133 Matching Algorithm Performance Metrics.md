# US-133 Matching Algorithm Performance Metrics

| Field | Value |
|---|---|
| ID | US-133 |
| Title | Matching Algorithm Performance Metrics |
| Actor | MoL / PEF Administrator |
| Bounded Context | System Performance Monitoring |
| Domain | Platform Monitoring |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-129 |

## Story

As a MoL / PEF Administrator, I want matching algorithm performance tracked: accuracy, precision, recall and user satisfaction, so that we can tell whether matching is getting better or worse.

## Acceptance Criteria

1. **Quality metrics**
   - **Given** matches have been shown and users have acted on them
   - **When** I open matching performance
   - **Then** I see accuracy, precision and recall
2. **User satisfaction**
   - **Given** users have rated or acted on matches
   - **When** I open matching performance
   - **Then** I see a user satisfaction measure

## SRS Traceability

- **FR-129** (SHOULD): “The system SHOULD track matching algorithm performance including accuracy, precision, recall, and user satisfaction.”

## Notes

- Open question: what counts as a correct match (for example a saved job or a hire) must be defined to compute precision and recall.
- Depends on: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-121 Track Job Seeker Activity](../Activity%20Tracking/US-121%20Track%20Job%20Seeker%20Activity.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
