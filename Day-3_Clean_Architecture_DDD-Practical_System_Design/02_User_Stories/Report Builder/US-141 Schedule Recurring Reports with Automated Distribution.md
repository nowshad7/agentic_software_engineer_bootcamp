# US-141 Schedule Recurring Reports with Automated Distribution

| Field | Value |
|---|---|
| ID | US-141 |
| Title | Schedule Recurring Reports with Automated Distribution |
| Actor | MoL / PEF Administrator |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-138 |

## Story

As a MoL / PEF Administrator, I want to schedule recurring reports that are distributed automatically, so that stakeholders receive reports on time without manual work.

## Acceptance Criteria

1. **Schedule**
   - **Given** a report exists
   - **When** I schedule it weekly with a distribution list
   - **Then** the schedule is saved
2. **Automatic distribution**
   - **Given** a schedule is due
   - **When** it runs
   - **Then** the report is generated and sent to everyone on the distribution list

## SRS Traceability

- **FR-138** (SHOULD): “The system SHOULD allow scheduling of recurring reports with automated distribution.”

## Notes

- Assumption: distribution is by email, using the Notification context.
- Depends on: [US-139 Report Templates with Parameters](../Report%20Builder/US-139%20Report%20Templates%20with%20Parameters.md), [US-142 Export Reports as PDF, Excel or CSV](../Report%20Builder/US-142%20Export%20Reports%20as%20PDF%2C%20Excel%20or%20CSV.md), [US-146 Email Notifications for Important Events](../Notification/US-146%20Email%20Notifications%20for%20Important%20Events.md).
- Needed by: [US-131 Periodic Labour Market Reports](../Labour%20Market%20Analytics/US-131%20Periodic%20Labour%20Market%20Reports.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
