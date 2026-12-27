# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

This is a learning folder for the BRAC IT Academy "Agentic Software Engineering Bootcamp" (four full days, Nov 12 to Nov 29, 2026, facilitated by Shah Ali Newaj Topu). It holds course material, not a software project. Its purpose is to keep what was learned so it can be taught to the next batches.

## Layout

- `README.md`: the course map and the Day 1 teaching order. Keep it in step with the folders.
- `00_Course_Overview/Agentic_Software_Engineering_Bootcamp_Overview.pdf`: the curriculum slides for all four days, each with modules and a hands-on lab.
- One folder per day, `Day-<n>_<Topic>`. Inside a day, numbered folders follow the teaching order.

Day 1, `Day-1_Paradigm_Shift-From_Coding_to_System_Thinking/`:

- `01_System_Thinking_Practice/Flooded Town Relief Coordination.docx`: a case study that asks for questions data alone cannot answer.
- `02_Requirements_to_Engineering_Intent/System Migration.docx`: a case study on moving from on-premise systems to Google Workspace. It asks for a structured brief (objectives, scope, assumptions, risks, requirements, open questions).
- `03_LLM_Basics-Raw_Model_Context_Memory/OpenAPIPractice/`: a PHP terminal chat client for the OpenAI API. It teaches raw model behavior with and without earlier conversation, the context window, and memory.
- `04_Building_an_Agent-System_Prompt_Skill_Rule/`: `prompt.txt` (the lab prompt) and `FileManagerAgentCli/`, a single-file PHP agent that asks the model for one shell command as JSON and runs it only after the user confirms. It teaches how an agent is built and what a system prompt, skill and rule are.
- `05_MCP/`: notes on the Model Context Protocol (empty so far).

Day 2, `Day-2_Domain-Driven_Design_Foundations/`: the Class 2 slides 1 to 19 as PDF and PPTX (images of the slides) at the top, then `00_Case_Study/` (the Job Matching Platform SRS), `01_Identify_Domains/Domains.xlsx`, `02_Ubiquitous_Language/Ubiquitous Language.xlsx` and `DDD_Overview.md` (strategic design, then tactical design inside one bounded context).

Day 3, `Day-3_Clean_Architecture_DDD-Practical_System_Design/`: `00_Case_Study/` (the same SRS), `01_Context_Map/` (20 Bounded Contexts in 15 Domains), `02_User_Stories/` (174 stories, one folder per Bounded Context), `03_Event_Storming/` (events, policies, hotspots and flows) and `04_Technical_Design/` (one Clean Architecture design per Bounded Context, plus the shared conventions README). The files link to each other by relative path, so a renamed folder breaks links.

Day 4, `Day-4_Agentic_Software_Engineering-With_DDD_and_Clean_Architecture/`: `Agentic_Setup/`, a multi-agent build pipeline for the Day 3 design (the agentic orchestration example). Its `vault-generator/` reads the Day 3 folders by name, two levels up; re-run it after renaming them.

Each day folder with material has a `README.md` of what was learned.

## Working here

- The lab apps are plain PHP 8.4 scripts with the `curl` extension, run with `php <file>.php`. There is no build or test tooling. Do not invent commands for it.
- API keys live in `.env` files and `APIKEY.txt`. Never print, copy, or commit them.
- Treat the PDF and DOCX files as the source material. Read them before answering questions about the curriculum or the case studies.
- Keep dates, facilitator names, and module titles exactly as they appear in the source files.
