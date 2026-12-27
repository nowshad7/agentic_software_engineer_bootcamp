# US-052 Suspend or Remove Inappropriate Job Offerings

| Field | Value |
|---|---|
| ID | US-052 |
| Title | Suspend or Remove Inappropriate Job Offerings |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-45 |

## Story

As a MoL / PEF Administrator, I want to suspend or remove job offerings that are inappropriate or violate platform policies, so that job seekers are protected from harmful or misleading offers.

## Acceptance Criteria

1. **Suspend**
   - **Given** a job offering violates platform policies
   - **When** I suspend it with a reason
   - **Then** it is no longer shown to job seekers
   - **And** the employer is notified with the reason
2. **Remove**
   - **Given** a job offering is inappropriate
   - **When** I remove it with a reason
   - **Then** it is removed from the platform
3. **Audit**
   - **Given** I suspended or removed an offering
   - **When** I open the admin audit log
   - **Then** the action and reason are recorded

## SRS Traceability

- **FR-45** (SHALL): “The system SHALL allow administrators to oversee job offerings by viewing active and inactive postings, changes in posts, and to suspend or remove job offerings that are deemed inappropriate or violate platform policies.”

## Notes

- Open question: FR-68 statuses do not include suspended; confirm how a suspended posting is represented.
- Depends on: [US-051 Oversee Active and Inactive Job Postings](../Administration%20%26%20Moderation/US-051%20Oversee%20Active%20and%20Inactive%20Job%20Postings.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md), [US-146 Email Notifications for Important Events](../Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
