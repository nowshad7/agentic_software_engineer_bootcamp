# Agentic Software Engineering Bootcamp

BRAC IT Academy, four full days, Nov 12 to Nov 29, 2026, facilitated by Shah Ali Newaj Topu.
This folder collects what was taught so it can be taught again to the next batches.

The course climbs one skill ladder, one skill a day: structure a problem, model the business domain, design a clean architecture, then build with AI inside those domain and architecture limits.
Each day has a hands-on lab, a folder with its material and a README of what was learned that day.

The curriculum slides for all four days are in [00_Course_Overview](00_Course_Overview/Agentic_Software_Engineering_Bootcamp_Overview.pdf).

## Course map

| Day | Date | Topic | Outcome |
|---|---|---|---|
| 1 | Thu,&nbsp;Nov&nbsp;12 | [Paradigm Shift: From Coding to System Thinking](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/) | "I can structure a problem." |
| 2 | Thu,&nbsp;Nov&nbsp;19 | [Domain-Driven Design Foundations](Day-2_Domain-Driven_Design_Foundations/) | "I can model a business domain." |
| 3 | Thu,&nbsp;Nov&nbsp;26 | [Clean Architecture + DDD in Practical System Design](Day-3_Clean_Architecture_DDD-Practical_System_Design/) | "I can design a clean system architecture." |
| 4 | Sun,&nbsp;Nov&nbsp;29 | [Agentic Software Engineering With DDD and Clean Architecture](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/) | "I can use AI to build within architecture and domain limits." |

## Documents

The Job Matching Platform SRS is the case study for Days 2 and 3. Day 4 builds the platform's modules with agents.

### Course

- [Curriculum overview](00_Course_Overview/Agentic_Software_Engineering_Bootcamp_Overview.pdf): the slides for all four days, with modules and hands-on labs.
- [DDD overview](Day-2_Domain-Driven_Design_Foundations/DDD_Overview.md): strategic design (domain, bounded contexts, context map and event map), then tactical design inside one bounded context.

### Day 1: Paradigm shift

- [Day 1 README](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/README.md): the modules, the exercises and what was learned.
- [Workshop deck (PDF)](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/Agentic_Software_Development.pdf) and [PPTX](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/Agentic_Software_Development.pptx): 78 slides, as images.
- The case studies, the chat client and the agent are listed in the [Day 1 teaching order](#day-1-teaching-order) below.

### Day 2: Domain-Driven Design foundations

- [Day 2 README](Day-2_Domain-Driven_Design_Foundations/README.md): the modules, the key terms and what was learned.
- [Class 2 slides 1 to 19](Day-2_Domain-Driven_Design_Foundations/AI%20Assisted%20Development%20BootCamp%20Class%202%20-%20Slides%201-19.pdf) ([PPTX](Day-2_Domain-Driven_Design_Foundations/AI%20Assisted%20Development%20BootCamp%20Class%202%20-%20Slides%201-19.pptx)): images of the slides.
- [Case study: the Job Matching SRS](Day-2_Domain-Driven_Design_Foundations/00_Case_Study/Copy%20of%20Annex-A-Detailed-Software-Requirements-Specification-SRS.pdf).
- [Domains worksheet](Day-2_Domain-Driven_Design_Foundations/01_Identify_Domains/Domains.xlsx): Hands-On 1, the core, supporting and generic subdomains.
- [Ubiquitous Language worksheet](Day-2_Domain-Driven_Design_Foundations/02_Ubiquitous_Language/Ubiquitous%20Language.xlsx): the domain glossary.

### Day 3: Clean architecture and DDD

- [Day 3 README](Day-3_Clean_Architecture_DDD-Practical_System_Design/README.md): the modules and what was learned, in teaching order.
- [Case study: the same Job Matching SRS](Day-3_Clean_Architecture_DDD-Practical_System_Design/00_Case_Study/Copy%20of%20Annex-A-Detailed-Software-Requirements-Specification-SRS.pdf).
- [Context map](Day-3_Clean_Architecture_DDD-Practical_System_Design/01_Context_Map/Bounded%20Contexts.md): 20 bounded contexts in 15 domains and the 24-row context map ([.xlsx](Day-3_Clean_Architecture_DDD-Practical_System_Design/01_Context_Map/Bounded%20Contexts.xlsx), [.drawio](Day-3_Clean_Architecture_DDD-Practical_System_Design/01_Context_Map/Bounded%20Contexts.drawio)).
- [User stories index](Day-3_Clean_Architecture_DDD-Practical_System_Design/02_User_Stories/README.md): 174 stories, one folder per bounded context.
- [Event Storming](Day-3_Clean_Architecture_DDD-Practical_System_Design/03_Event_Storming/Event%20Storming.md) ([.xlsx](Day-3_Clean_Architecture_DDD-Practical_System_Design/03_Event_Storming/Event%20Storming.xlsx)) and [Event Map.drawio](Day-3_Clean_Architecture_DDD-Practical_System_Design/03_Event_Storming/Event%20Map.drawio).
- [Technical design overview](Day-3_Clean_Architecture_DDD-Practical_System_Design/04_Technical_Design/README.md): the architecture, the shared conventions and one design per bounded context.

### Day 4: Agentic software engineering

- [Day 4 README](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/README.md): the modules, the agent flow and what was learned.
- [Agentic_Setup README](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/Agentic_Setup/README.md): the multi-agent build pipeline for the Day 3 design.
- [BUILD_ORCHESTRATOR.md](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/Agentic_Setup/BUILD_ORCHESTRATOR.md): the orchestrator's playbook.
- [Agent definitions](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/Agentic_Setup/.claude/agents/): the 8 agents it dispatches.
- [Vault generator](Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/Agentic_Setup/vault-generator/generate_vault.py): builds the pipeline's inputs from the Day 3 design.

## Day 1 teaching order

1. **System thinking practice:** [Flooded Town Relief Coordination](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/01_System_Thinking_Practice/).
   Practice asking questions that data alone cannot answer.
2. **Vague requirements into engineering intent:** [System Migration](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/02_Requirements_to_Engineering_Intent/).
   Turn a vague business scenario into a structured brief: objectives, scope, assumptions, constraints, dependencies, risks, stakeholders, requirements and open questions.
3. **LLM basics:** [OpenAPIPractice](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/03_LLM_Basics-Raw_Model_Context_Memory/OpenAPIPractice/).
   Show how a raw model behaves with and without the previous conversation, what the context window is, and how memory works.
4. **Building an agent:** [FileManagerAgentCli](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/04_Building_an_Agent-System_Prompt_Skill_Rule/FileManagerAgentCli/), built from [prompt.txt](Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/04_Building_an_Agent-System_Prompt_Skill_Rule/prompt.txt).
   Explain how an agent is built and what a system prompt, a skill and a rule are.
5. **MCP:** `05_MCP/` (empty so far).
   What the Model Context Protocol is.

## Running the lab apps

Both apps need PHP 8.4 with the `curl` extension and an OpenAI key in a `.env` file in the app's folder.
See each app's README.
Never commit `.env` files or `APIKEY.txt`.
