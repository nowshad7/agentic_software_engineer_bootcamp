# US-135 System Health Dashboard

| Field | Value |
|---|---|
| ID | US-135 |
| Title | System Health Dashboard |
| Actor | MoL / PEF Administrator |
| Bounded Context | System Performance Monitoring |
| Domain | Platform Monitoring |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-132 |

## Story

As a MoL / PEF Administrator, I want dashboards to monitor system health and performance, so that I can see the state of the platform at a glance.

## Acceptance Criteria

1. **Health at a glance**
   - **Given** I am an authorised administrator
   - **When** I open the health dashboard
   - **Then** I see current health and performance for the main components
2. **Restricted**
   - **Given** a user is not an administrator
   - **When** they try to open the health dashboard
   - **Then** access is refused

## SRS Traceability

- **FR-132** (SHOULD): “The system SHOULD provide dashboards for administrators to monitor system health and performance.”

## Notes

- Depends on: [US-132 Technical Performance Metrics](../System%20Performance%20Monitoring/US-132%20Technical%20Performance%20Metrics.md), [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
