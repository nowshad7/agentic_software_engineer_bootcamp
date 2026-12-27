# US-041 Administrator User Management Interface

| Field | Value |
|---|---|
| ID | US-041 |
| Title | Administrator User Management Interface |
| Actor | MoL / PEF Administrator |
| Bounded Context | Administration & Moderation |
| Domain | Platform Administration |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-37, FR-39 |

## Story

As a MoL / PEF Administrator, I want a comprehensive user management interface where I can view user accounts and monitor their statuses, so that I can oversee everyone who uses the platform.

## Acceptance Criteria

1. **List users**
   - **Given** I am signed in as an administrator
   - **When** I open user management
   - **Then** I see job seeker and employer accounts with their status
2. **Find a user**
   - **Given** I am in user management
   - **When** I search by name, email or mobile number
   - **Then** matching accounts are listed
3. **Access control**
   - **Given** I am signed in without an administrator role
   - **When** I try to open user management
   - **Then** access is refused

## SRS Traceability

- **FR-37** (SHALL): “The system SHALL provide a comprehensive user management interface for administrators.”
- **FR-39** (SHALL): “The system SHALL provide user management capabilities for administrators, including the ability to view, approve, ban, or deactivate user accounts, reset account credentials, and monitor account statuses.”

## Notes

- Assumption: search by name, email or mobile number; the SRS does not list search fields.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-043 Approve, Ban or Deactivate User Accounts](../Administration%20%26%20Moderation/US-043%20Approve%2C%20Ban%20or%20Deactivate%20User%20Accounts.md), [US-044 Reset User Account Credentials](../Administration%20%26%20Moderation/US-044%20Reset%20User%20Account%20Credentials.md), [US-045 Assist Users with Account Recovery and Technical Issues](../Administration%20%26%20Moderation/US-045%20Assist%20Users%20with%20Account%20Recovery%20and%20Technical%20Issues.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
