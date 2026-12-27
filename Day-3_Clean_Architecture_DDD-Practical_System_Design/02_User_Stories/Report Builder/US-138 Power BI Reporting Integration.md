# US-138 Power BI Reporting Integration

| Field | Value |
|---|---|
| ID | US-138 |
| Title | Power BI Reporting Integration |
| Actor | MoL / PEF Administrator |
| Bounded Context | Report Builder |
| Domain | Reporting & BI Tooling |
| Domain Type | Generic |
| Priority | Should |
| SRS | FR-135 |

## Story

As a MoL / PEF Administrator, I want a flexible reporting framework that integrates with existing reporting tools such as Microsoft Power BI, so that MoL and PEF can build custom reports in the tools they already use.

## Acceptance Criteria

1. **Connect Power BI**
   - **Given** I have Power BI
   - **When** I connect it to the platform's reporting data
   - **Then** the reporting datasets are available in Power BI
2. **Access respected**
   - **Given** a Power BI user has a limited role
   - **When** they open platform data
   - **Then** they see only the data their role allows

## SRS Traceability

- **FR-135** (SHOULD): “The system SHOULD provide a flexible reporting framework for generating custom reports through seamless integration with existing and available reporting tools such as Microsoft Power BI.”

## Notes

- Open question: the integration method (direct dataset, API, export) is not stated.
- Depends on: [US-145 Role-Based Report Access](../Report%20Builder/US-145%20Role-Based%20Report%20Access.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
