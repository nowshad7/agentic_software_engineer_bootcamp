# US-049 Manage Static Reference Files

| Field | Value |
|---|---|
| ID | US-049 |
| Title | Manage Static Reference Files |
| Actor | MoL / PEF Administrator |
| Bounded Context | Skills & Occupation Taxonomy |
| Domain | Skills & Occupation Taxonomy |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-43 |

## Story

As a MoL / PEF Administrator, I want to view and manage static reference files such as skills, jobs, trainings and related datasets, so that every part of the platform uses the same up-to-date reference data.

## Acceptance Criteria

1. **View a reference file**
   - **Given** I am an authorised administrator
   - **When** I open the skills reference file
   - **Then** I see its entries
2. **Update a reference file**
   - **Given** I am an authorised administrator
   - **When** I add, edit or retire an entry and save
   - **Then** the change is available to profiles, job postings and matching
3. **Retired entries**
   - **Given** an entry is used by existing profiles or jobs
   - **When** I retire it
   - **Then** existing records keep it but it is no longer offered for new input

## SRS Traceability

- **FR-43** (SHALL): “The system SHALL allow authorized administrators to view and manage static reference files, including skills, jobs, trainings, and other related datasets.”

## Notes

- Assumption: entries are retired, not deleted, when in use.
- Depends on: [US-059 Role-Based Access Control](../Identity%20%26%20Access/US-059%20Role-Based%20Access%20Control.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
