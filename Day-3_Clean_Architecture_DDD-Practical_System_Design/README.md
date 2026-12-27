# Day 3: Clean Architecture + DDD in Practical System Design

Thursday, Nov 26, 2026.
Goal for the day: "I can design a clean system architecture."

## Modules (from the course overview)

1. Why Clean Architecture matters
2. Clean Architecture layers
3. How DDD fits inside Clean Architecture
4. Commands, queries, and events

Hands-on lab: turn the domain model into a clean architectural design with AI.

## Material in this folder

The case study is the same Job Matching Platform SRS as Day 2. Each folder builds on the ones before it.

| Path | What it is |
|---|---|
| `00_Case_Study/Copy of Annex-A-Detailed-Software-Requirements-Specification-SRS.pdf` | The SRS for the AI-Driven Job Matching Platform for Palestine. Functional requirements FR-01 to FR-174, non-functional NFR-01 to NFR-162. |
| `01_Context_Map/` | `Bounded Contexts.md` / `.xlsx` / `.drawio`: 20 Bounded Contexts in 15 Domains (Core, Supporting, Generic), each with its aggregates and ubiquitous language, and the 24-row Context Map of how they relate. |
| `02_User_Stories/` | 174 user stories (125 Must, 49 Should), one folder per Bounded Context, each with Given / When / Then acceptance criteria and SRS traceability. `README.md` is the index. |
| `03_Event_Storming/` | `Event Storming.md` / `.xlsx` and `Event Map.drawio`: 144 domain events, 57 policies, 29 hotspots and 12 end-to-end flows, split across the Bounded Contexts. |
| `04_Technical_Design/` | One `Technical Design.md` per Bounded Context (layers, domain model, commands, events and policies, API, data model, integration, non-functional concerns, build or buy, open questions). `README.md` holds the architecture overview, the shared conventions and the recommended stack. |

## Teaching order for the next batch

1. **Context map:** from the Day 2 domains to Bounded Contexts and how they relate (`01_Context_Map/`).
2. **User stories:** turn the SRS into stories with acceptance criteria, one owner context per story (`02_User_Stories/`).
3. **Event storming:** commands, events and policies across the contexts, the hotspots and the end-to-end flows (`03_Event_Storming/`).
4. **Technical design:** for each Bounded Context, the Clean Architecture layers, the domain model inside them, and its commands, queries and events (`04_Technical_Design/`).

The build pipeline in [Day 4's `Agentic_Setup/`](../Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/Agentic_Setup/README.md) takes this design as its input.
