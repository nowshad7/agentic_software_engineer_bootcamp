# US-059 Role-Based Access Control

| Field | Value |
|---|---|
| ID | US-059 |
| Title | Role-Based Access Control |
| Actor | MoL / PEF Administrator |
| Bounded Context | Identity & Access |
| Domain | Identity & Access Management |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-51 |

## Story

As a MoL / PEF Administrator, I want to assign roles that restrict access to features and data, so that each user sees and does only what their role allows.

## Acceptance Criteria

1. **Role grants access**
   - **Given** a user has a role that includes a feature
   - **When** they open that feature
   - **Then** access is allowed
2. **Role denies access**
   - **Given** a user's role does not include a feature or data set
   - **When** they try to open it
   - **Then** access is refused
3. **Assign roles**
   - **Given** I am an authorised administrator
   - **When** I change a user's role
   - **Then** their access follows the new role from their next request

## SRS Traceability

- **FR-51** (SHALL): “The system SHALL implement role-based access control to restrict access to features and data based on user roles.”

## Notes

- Roles in the SRS user classes: job seeker, employer, external job site, administrator (MoL / PEF) and government official.
- Needed by: [US-041 Administrator User Management Interface](../Administration%20%26%20Moderation/US-041%20Administrator%20User%20Management%20Interface.md), [US-042 Add and Manage Job Seekers, Employers and Job Offerings](../Administration%20%26%20Moderation/US-042%20Add%20and%20Manage%20Job%20Seekers%2C%20Employers%20and%20Job%20Offerings.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md), [US-048 Define and Update System Settings](../Administration%20%26%20Moderation/US-048%20Define%20and%20Update%20System%20Settings.md), [US-049 Manage Static Reference Files](../Skills%20%26%20Occupation%20Taxonomy/US-049%20Manage%20Static%20Reference%20Files.md), [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md), [US-061 Access Logs for Security Monitoring](../Identity%20%26%20Access/US-061%20Access%20Logs%20for%20Security%20Monitoring.md), [US-101 Search the Candidate Database](../Recommendation/US-101%20Search%20the%20Candidate%20Database.md), [US-115 Audit Trail of Government Data Exchanges](../Government%20Data%20Gateway/US-115%20Audit%20Trail%20of%20Government%20Data%20Exchanges.md), [US-116 Privacy-Compliant Use of Government Data](../Government%20Data%20Gateway/US-116%20Privacy-Compliant%20Use%20of%20Government%20Data.md), [US-124 MoL Live Dashboard of Current Logins](../Activity%20Tracking/US-124%20MoL%20Live%20Dashboard%20of%20Current%20Logins.md), [US-132 Technical Performance Metrics](../System%20Performance%20Monitoring/US-132%20Technical%20Performance%20Metrics.md), [US-135 System Health Dashboard](../System%20Performance%20Monitoring/US-135%20System%20Health%20Dashboard.md), [US-145 Role-Based Report Access](../Report%20Builder/US-145%20Role-Based%20Report%20Access.md), [US-147 Customisable Email Templates](../Notification/US-147%20Customisable%20Email%20Templates.md), [US-149 Email Notification Log](../Notification/US-149%20Email%20Notification%20Log.md), [US-160 Track and Log SMS Delivery](../Notification/US-160%20Track%20and%20Log%20SMS%20Delivery.md), [US-162 Publish News Articles and Announcements](../Content%20%26%20Help%20Center/US-162%20Publish%20News%20Articles%20and%20Announcements.md), [US-171 Update Help Content](../Content%20%26%20Help%20Center/US-171%20Update%20Help%20Content.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
