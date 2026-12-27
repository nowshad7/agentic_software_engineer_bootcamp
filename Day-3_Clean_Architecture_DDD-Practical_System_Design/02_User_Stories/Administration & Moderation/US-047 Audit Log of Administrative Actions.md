# US-047 Audit Log of Administrative Actions

| Field | Value |
|---|---|
| ID | US-047 |
| Title | Audit Log of Administrative Actions |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-41 |

## Story

As a MoL / PEF Administrator, I want an audit log of all administrative actions, so that administrators are accountable and security incidents can be traced.

## Acceptance Criteria

1. **Every action logged**
   - **Given** an administrator performs any administrative action
   - **When** the action completes
   - **Then** the log records who did it, what was done, to which record and when
2. **Log cannot be edited**
   - **Given** I am an administrator
   - **When** I try to edit or delete an audit log entry
   - **Then** the change is refused
3. **Search the log**
   - **Given** I am an authorised administrator
   - **When** I filter the log by administrator, action or date
   - **Then** the matching entries are listed

## SRS Traceability

- **FR-41** (SHALL): “The system SHALL maintain an audit log of all administrative actions for security and accountability.”

## Notes

- Assumption: audit entries are append-only.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-019 Manual Employer Verification by MoL](../Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md), [US-042 Add and Manage Job Seekers, Employers and Job Offerings](../Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md), [US-043 Approve, Ban or Deactivate User Accounts](../Administration%20%26%20Moderation/US-043%20Approve%2C%20Ban%20or%20Deactivate%20User%20Accounts.md), [US-044 Reset User Account Credentials](../Administration%20%26%20Moderation/US-044%20Reset%20User%20Account%20Credentials.md), [US-046 Approve Pending Employer Registrations](../Administration%20%26%20Moderation/US-046%20Approve%20Pending%20Employer%20Registrations.md), [US-048 Define and Update System Settings](../Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md), [US-052 Suspend or Remove Inappropriate Job Offerings](../Administration%20%26%20Moderation/US-052%20Suspend%20or%20Remove%20Inappropriate%20Job%20Offerings.md), [US-087 Minimum Match Threshold](../Matching/US-087%20Minimum%20Match%20Threshold.md), [US-090 Configure Matching Factor Weights](../Matching/US-090%20Configure%20Matching%20Factor%20Weights.md), [US-105 Enable Integration for MoL- and PEF-Recommended Job Sites](../Partner%20Job%20Integration/US-105%20Enable%20Integration%20for%20MoL-%20and%20PEF-Recommended%20Job%20Sites.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
