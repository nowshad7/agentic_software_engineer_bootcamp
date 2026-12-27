# US-090 Configure Matching Factor Weights

| Field | Value |
|---|---|
| ID | US-090 |
| Title | Configure Matching Factor Weights |
| Actor | MoL / PEF Administrator |
| Bounded Context | Matching |
| Domain | AI Job Matching & Recommendation |
| Domain Type | Core |
| Priority | Must |
| SRS | FR-78 |

## Story

As a MoL / PEF Administrator, I want to configure the matching parameters that set the importance of each factor, so that matching reflects labour market priorities.

## Acceptance Criteria

1. **Change a weight**
   - **Given** I am an authorised administrator
   - **When** I increase the weight of skill overlap
   - **Then** skill overlap counts more in the next match calculation
2. **Weights saved and audited**
   - **Given** I changed the weights
   - **When** I save
   - **Then** the new weights take effect
   - **And** the change is written to the admin audit log

## SRS Traceability

- **FR-78** (SHALL): “The system SHALL allow configuration of matching parameters to adjust the importance of different factors.”

## Notes

- Assumption: the factors are the FR-71 criteria. Open question: whether weights must sum to 100%.
- Depends on: [US-084 Calculate Match Score](../Matching/US-084%20Calculate%20Match%20Score.md), [US-047 Audit Log of Administrative Actions](../Administration%20%26%20Moderation/US-047%20Audit%20Log%20of%20Administrative%20Actions.md).

_Source: Annex A - Detailed Software Requirements Specification (SRS), AI-Driven Job Matching Platform for Palestine, Section 3. Bounded Context and Domain from `01_Context_Map/Bounded Contexts.xlsx`. Story index: `../README.md`._
