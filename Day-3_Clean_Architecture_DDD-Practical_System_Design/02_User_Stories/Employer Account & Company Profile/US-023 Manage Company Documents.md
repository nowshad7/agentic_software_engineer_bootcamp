# US-023 Manage Company Documents

| Field | Value |
|---|---|
| ID | US-023 |
| Title | Manage Company Documents |
| Actor | Employer |
| Bounded Context | Employer Account & Company Profile |
| Domain | Employer Management & Verification |
| Domain Type | Supporting |
| Priority | Must |
| SRS | FR-19, FR-21 |

## Story

As an Employer, I want to upload and manage supplementary documents such as my company registration certificate, so that MoL can check my company and my records stay current.

## Acceptance Criteria

1. **Upload a document**
   - **Given** I am signed in as an employer
   - **When** I upload a company registration certificate
   - **Then** it is listed among my company documents
2. **Manage documents**
   - **Given** I have uploaded documents
   - **When** I replace or delete one
   - **Then** the list shows the change
3. **Documents support verification**
   - **Given** MoL is manually verifying my company
   - **When** the reviewer opens my account
   - **Then** my uploaded documents are available to them

## SRS Traceability

- **FR-19** (SHALL): “The system SHALL allow employers to upload company logo, and images to enhance their profile. In addition to documents such as company registration and manage uploaded documents”
- **FR-21** (SHALL): “The system SHALL allow the employer to upload supplementary documents (i.e. company registration certificate)”

## Notes

- Depends on: [US-017 Employer Registration Level 2 Company Details](../Employer%20Account%20%26%20Company%20Profile/US-017%20Employer%20Registration%20Level%202%20Company%20Details.md), [US-019 Manual Employer Verification by MoL](../Employer%20Verification/US-019%20Manual%20Employer%20Verification%20by%20MoL.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
