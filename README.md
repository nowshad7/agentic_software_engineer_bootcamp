# Agentic Software Engineering Bootcamp

BRAC IT Academy, four full days, Nov 12 to Nov 29, 2026, facilitated by Shah Ali Newaj Topu.
This folder collects what was taught so it can be taught again to the next batches.

The curriculum slides for all four days are in [00_Course_Overview](00_Course_Overview/Agentic_Software_Engineering_Bootcamp_Overview.pdf).
Each day's folder has a README with what was learned that day.

| Day | Date | Topic | Folder |
|---|---|---|---|
| 1 | Thu, Nov 12 | Paradigm Shift: From Coding to System Thinking | [Day-1](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/) |
| 2 | Thu, Nov 19 | Domain-Driven Design Foundations | [Day-2](Day-2_Domain-Driven_Design_Foundations/) |
| 3 | Thu, Nov 26 | Clean Architecture + DDD in Practical System Design | [Day-3](Day-3_Clean_Architecture_DDD-Practical_System_Design/) |
| 4 | Sun, Nov 29 | Agentic Software Engineering with DDD and Clean Architecture | [Day-4](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/) |

## Day 1 teaching order

1. **System thinking practice:** [Flooded Town Relief Coordination](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/01_System_Thinking_Practice/).
   Practice asking questions that data alone cannot answer.
2. **Vague requirements into engineering intent:** [System Migration](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/02_Requirements_to_Engineering_Intent/).
   Turn a vague business scenario into a structured brief: objectives, scope, assumptions, constraints, dependencies, risks, stakeholders, requirements and open questions.
3. **LLM basics:** [OpenAPIPractice](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/03_LLM_Basics-Raw_Model_Context_Memory/OpenAPIPractice/).
   Show how a raw model behaves with and without the previous conversation, what the context window is, and how memory works.
4. **Building an agent:** [FileManagerAgentCli](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/04_Building_an_Agent-System_Prompt_Skill_Rule/FileManagerAgentCli/), built from [prompt.txt](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/04_Building_an_Agent-System_Prompt_Skill_Rule/prompt.txt).
   Explain how an agent is built and what a system prompt, a skill and a rule are.
5. **MCP:** [05_MCP](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/05_MCP/).
   What the Model Context Protocol is.

## Day 2 material

The [Day 2 README](Day-2_Domain-Driven_Design_Foundations/README.md) covers the Class 2 slides 1 to 19 (PDF and PPTX), the Job Matching Platform SRS used as the case study (`00_Case_Study/`), and the teams' domain (`01_Identify_Domains/`) and Ubiquitous Language (`02_Ubiquitous_Language/`) worksheets.

## Day 3 material

The [Day 3 README](Day-3_Clean_Architecture_DDD-Practical_System_Design/README.md) covers the same SRS taken from domain model to clean architecture, in order: the context map (`01_Context_Map/`), the user stories (`02_User_Stories/`), the event storming (`03_Event_Storming/`) and one technical design per Bounded Context (`04_Technical_Design/`).

## Running the lab apps

Both apps need PHP 8.4 with the `curl` extension and an OpenAI key in a `.env` file in the app's folder.
See each app's README.
Never commit `.env` files or `APIKEY.txt`.
