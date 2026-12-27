# US-105 Enable Integration for MoL- and PEF-Recommended Job Sites

| Field | Value |
|---|---|
| ID | US-105 |
| Title | Enable Integration for MoL- and PEF-Recommended Job Sites |
| Actor | MoL / PEF Administrator |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-97 |

## Story

As a MoL / PEF Administrator, I want to enable integration only with external job sites recommended by MoL and PEF, so that the platform receives jobs from trusted sources.

## Acceptance Criteria

1. **Approve a recommended site**
   - **Given** MoL or PEF has recommended a job site
   - **When** I approve its partner registration
   - **Then** the site can receive API credentials and start integrating
2. **Site not recommended**
   - **Given** a job site registers without a MoL or PEF recommendation
   - **When** I review the registration
   - **Then** I can reject it and the site gets no API credentials
3. **Recorded**
   - **Given** I approved or rejected a site
   - **When** I open the admin audit log
   - **Then** the decision is recorded

## SRS Traceability

- **FR-97** (SHALL): “The system SHALL support integration with external job sites based on recommendations by MoL and PEF.”

## Notes

- Assumption: the recommendation is recorded as an administrator approval of the partner registration (FR-22).
- Depends on: [US-026 External Job Site Registration and Onboarding](../Partner%20Job%20Integration/US-026%20External%20Job%20Site%20Registration%20and%20Onboarding.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
