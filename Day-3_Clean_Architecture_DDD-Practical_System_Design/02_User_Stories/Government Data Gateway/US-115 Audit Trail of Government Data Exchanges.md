# US-115 Audit Trail of Government Data Exchanges

| Field | Value |
|---|---|
| ID | US-115 |
| Title | Audit Trail of Government Data Exchanges |
| Actor | MoL / PEF Administrator |
| Bounded Context | Government Data Gateway |
| Domain | Government Data Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-108 |

## Story

As a MoL / PEF Administrator, I want an audit trail of every data exchange with government systems, so that every use of government data can be traced.

## Acceptance Criteria

1. **Exchange recorded**
   - **Given** the platform sends or receives data from a government system
   - **When** the exchange ends
   - **Then** the audit trail records the system, the purpose, the record concerned, the time and the result
2. **Search**
   - **Given** I am an authorised administrator
   - **When** I search the audit trail by system or date
   - **Then** the matching exchanges are listed

## SRS Traceability

- **FR-108** (SHOULD): “The system SHOULD maintain audit trails of all data exchanges with government systems.”

## Notes

- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).
- Needed by: [US-112 Connect to MoL, PEF and Government Databases](../Government%20Data%20Gateway/US-112%20Connect%20to%20MoL%2C%20PEF%20and%20Government%20Databases.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
