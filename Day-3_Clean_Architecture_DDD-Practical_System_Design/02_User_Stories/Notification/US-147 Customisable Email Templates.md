# US-147 Customisable Email Templates

| Field | Value |
|---|---|
| ID | US-147 |
| Title | Customisable Email Templates |
| Actor | MoL / PEF Administrator |
| Bounded Context | Notification |
| Domain | Notification |
| Domain Type | Generic |
| Priority | Must |
| SRS | FR-144 |

## Story

As a MoL / PEF Administrator, I want to customise email templates with dynamic content, so that emails are consistent, correct and personalised.

## Acceptance Criteria

1. **Edit a template**
   - **Given** I am an authorised administrator
   - **When** I edit an email template and save
   - **Then** emails of that type use the new text
2. **Dynamic content**
   - **Given** a template contains placeholders such as the user's name and the job title
   - **When** an email is sent
   - **Then** the placeholders are replaced with the actual values
3. **Unknown placeholder**
   - **Given** I am editing a template
   - **When** I save it with a placeholder that does not exist
   - **Then** the save is refused and the placeholder is named

## SRS Traceability

- **FR-144** (SHALL): “The system SHALL support customizable email templates with dynamic content.”

## Notes

- Open question: whether templates exist in both Arabic and English.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-146 Email Notifications for Important Events](../Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
