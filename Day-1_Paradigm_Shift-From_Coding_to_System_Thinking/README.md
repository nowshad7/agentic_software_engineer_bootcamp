# Day 1: Paradigm Shift, From Coding to System Thinking

Thursday, Nov 12, 2026.
Goal for the day: "I can structure a problem."

## Modules (from the course overview)

1. Why software engineering is changing
2. What remains human work
3. Thinking in systems, not screens
4. Converting vague requirements into engineering intent

Hands-on lab: turn a vague business problem into a structured, AI-usable engineering brief.

## Material in this folder

| Path | What it is |
|---|---|
| `Agentic_Software_Development.pdf` / `.pptx` | The "Agentic Software Development Workshop" deck, 78 slides. The slides are images, so their text cannot be searched or edited. |
| `01_System_Thinking_Practice/` | Case study: Flooded Town Relief Coordination. |
| `02_Requirements_to_Engineering_Intent/` | Case study: System Migration, turned into a structured brief. |
| `03_LLM_Basics-Raw_Model_Context_Memory/OpenAPIPractice/` | A PHP terminal chat client: a raw model, its context window, and memory. |
| `04_Building_an_Agent-System_Prompt_Skill_Rule/` | `prompt.txt` and `FileManagerAgentCli/`, a small PHP agent that proposes a shell command and runs it only after you confirm. |
| `05_MCP/` | Notes on the Model Context Protocol (empty so far). |

## What was learned

### Part 1: AI-Native Software Engineering, thinking well when doing is cheap (slides 3 to 33)

- **Thinking:** the mental process of understanding, reasoning, analyzing, evaluating, creating and deciding.
  The deck names five types: abstract, systems, critical, strategic and lateral.
- **Systems thinking:** see the big picture, the relationships, and how a change spreads over time.
  Its core ideas are interconnections, feedback loops (positive loops amplify, negative loops stabilize), delays, emergence and non-linearity.
  Examples: a Dhaka traffic jam, and a "slow API" in an ERP that you can only understand by following the whole loop of request, processing, data, infrastructure and user behavior.
- **Abstract thinking:** move from the specific case to the concept.
  "I need to write code to send SMS" becomes "this is a Notification Service".
- **Critical thinking:** question, analyze and evaluate before you decide.
  Its parts are analysis, evaluation, inference, skepticism and objectivity.
  When someone says "We need microservices", ask why, what the trade-offs are, and whether a modular monolith would do.
- **The age of AI:** doing is getting cheaper, but thinking is becoming more valuable.
  The human role moves up: from writing to judging, from coding to designing, from executing tasks to framing problems, and from doing more work to making better decisions.
  Watch out for "AI slop".
- **LLM basics:** an LLM predicts the next token; it is not a database.
  The deck covers the transformer, attention, embeddings, token-by-token generation and temperature.
  Use it as an assistant, not as a perfect source of truth.

### Part 2: The Last Programmer, the future of software development (slides 34 to 53)

- The course is not a prompt engineering course; the goal is to ship a product from a BRD.
- **The abstraction ladder:** assembly, then high-level languages, then garbage collection.
  Now "code is becoming the new assembly".
- Agents now take a whole ticket.
  A live demo took one ticket through plan, code, tests and a PR to a green pipeline in about 15 minutes.
- **The new role:** architect the intent, encode the constraints, verify the outcomes.
  Building the **harness** (constraints, tests, architecture rules and feedback loops) is the new craft, and verification follows a pyramid.
- What humans keep control of is the model of the domain and the rules of the system:
  - **DDD is the ultimate prompt engineering:** the ubiquitous language, bounded contexts as a strategy for the context window, aggregates and invariants as guardrails, and domain events as contracts.
  - **With Clean Architecture,** "architecture becomes the reviewer".

### Part 3: Inside the Machine, how agentic development actually works (slides 54 to 77)

- **The engine:** tokens are about 4 characters each.
  A raw model cannot remember, touch, know or guarantee anything.
  "The model is an engine. Everything else is the car."
- **Context:** the context window is the model's memory.
  More context is not always better, so context must be engineered.
  `CLAUDE.md` is your first guardrail.
- **From model to agent:** "an agent is a model in a loop with tools".
  The loop is gather context, plan, act through tools, and observe the result.
- **Tools and MCP:** keeping the intent apart from its execution is the safety boundary.
  Tools follow a contract, and permissions act as guardrails.
  MCP is the "USB-C of agentic systems".
- **Memory and skills:** memory works through compaction, files, `CLAUDE.md` with notes, and retrieval.
  On top of that come skills, sub-agents and orchestration.
- **Assembly:** control, continuity, hands, fuel and engine.
  "Together, this is the harness."

## Exercises

- Hands-On 1: from last week's work, find one example of each kind of thinking: understand, reason, analyze, evaluate, create and decide.
- Flooded Town Relief Coordination: write five systems thinking questions, then five abstract thinking questions (the deck has sample answers).
- A discussion: what do we need to be critical about?
- System Migration: turn the vague scenario into a structured brief.
- Build an AI chatbot (`OpenAPIPractice`), then build an agent (`FileManagerAgentCli`).

## Teaching order for the next batch

See the [course README](../README.md#day-1-teaching-order).
