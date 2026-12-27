# US-106 Transform Partner Jobs to the Platform Standard

| Field | Value |
|---|---|
| ID | US-106 |
| Title | Transform Partner Jobs to the Platform Standard |
| Actor | System |
| Bounded Context | Partner Job Integration |
| Domain | External Job Source Integration |
| Domain Type | Supporting |
| Priority | Should |
| SRS | FR-99 |

## Story

As the System, I want to map and transform job postings from different external sources into the platform's standard job format, so that jobs from every source can be searched and matched the same way.

## Acceptance Criteria

1. **Apply the partner mapping**
   - **Given** a partner has a saved data mapping
   - **When** one of its jobs arrives
   - **Then** the job is transformed into the platform's standard fields using that mapping
2. **Standard values**
   - **Given** a partner sends "Full Time" as contract type
   - **When** the job is transformed
   - **Then** it is stored as the standard contract type full-time
3. **Cannot transform**
   - **Given** a value has no mapping to a standard value
   - **When** the job is transformed
   - **Then** the job is rejected or held with an error in the sync log

## SRS Traceability

- **FR-99** (SHOULD): “The system SHOULD implement data mapping and transformation to standardize job postings from different sources.”

## Notes

- Open question: whether a job with an unmappable value is rejected or held for review.
- Depends on: [US-031 Configure Data Mapping to the Standard Schema](../Partner%20Job%20Integration/US-031%20Configure%20Data%20Mapping%20to%20the%20Standard%20Schema.md), [US-050 Manage Skills, Occupations and Training Taxonomies](../Skills%20%26%20Occupation%20Taxonomy/US-050%20Manage%20Skills%2C%20Occupations%20and%20Training%20Taxonomies.md).
- Needed by: [US-107 Pull Jobs from External Sites](../Partner%20Job%20Integration/US-107%20Pull%20Jobs%20from%20External%20Sites.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
