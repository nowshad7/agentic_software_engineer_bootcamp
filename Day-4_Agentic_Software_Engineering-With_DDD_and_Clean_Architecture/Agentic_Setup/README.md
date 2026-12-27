# Agentic Setup

A multi-agent build pipeline for the Day 3 design: the AI-Driven Job Matching
Platform, 20 Bounded Contexts built as a modular monolith (plus the AI
services) with tests written first and checked by scripts.

| Path | What it is |
|---|---|
| `BUILD_ORCHESTRATOR.md` | The playbook the main Claude Code session follows |
| `.claude/agents/` | The 8 agents it dispatches (planner, platform-engineer, architect, test-designer, test-auditor, builder, code-reviewer, integration-engineer) |
| `Project Setup/` | `PROJECT_ROOT`: the project being built. The agents write `build/`, `src/`, `tests/` and `scripts/` here |
| `Project Setup/Vault/Handover_Packages/` | `00-Shared-Foundations.md` and `BC-01` … `BC-20`, one package per Bounded Context |
| `Project Setup/Vault/Stories/` | `Context_Map.md`, `Event_Catalog.md`, `BC_Mapping.md`, `Stories_Index.md` and the 174 `US-*.md` stories |
| `vault-generator/` | Builds the Vault from `../../Day-3_Clean_Architecture_DDD-Practical_System_Design/` |

## Regenerate the Vault

After the Day 3 material changes, run from this folder:

```bash
python3 -I vault-generator/generate_vault.py
```

It overwrites the generated Vault and checks itself: 20 packages with all
sections, every acceptance criterion placed, every error-code override still
matching a real endpoint.

## Run the build

1. Confirm the Target Stack in `Project Setup/Vault/Handover_Packages/00-Shared-Foundations.md` §1
   (filled from the Day 3 recommendation) and install its toolchain: JDK 21, Gradle,
   Python 3.12 with uv, Docker.
2. Start Claude Code in this folder (`claude`) and check `/agents` lists all 8.
3. Say: "Read `BUILD_ORCHESTRATOR.md` and run the build." It starts at Phase 0
   and stops at each human gate (G0, G1, G2, after each wave) for your decisions.
