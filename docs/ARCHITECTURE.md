# Architecture

## System Overview

CDAPOS is a file-based governance framework. There is no server, no database,
no SaaS dependency. Everything lives in the Git repository.

```
User → AI Coding Assistant → Reads constitution.json → Executes task
  → Updates constitution.json → Commits to GitHub → Repeat
```

## The Constitution (Single Source of Truth)

`constitution.json` is a structured JSON file containing:
- Project metadata (name, status, health score)
- Constitutional rules (what the AI must always do)
- Tech stack (frameworks, languages, tools)
- CLI profiles (cloud accounts, auth status)
- Cost optimization (budgets, active resources, zombie detection)
- Workflows (phases with tasks, todos, comments, timestamps)
- Agent registry (7 specialized roles)
- Parallel execution rules (what's safe to parallelize)
- Validation gates (pre/post execution checks)
- Design system contract (breakpoints, typography, animation rules)

## Agent Architecture

Seven specialized agent roles, not separate processes. One AI instance
reads the Supervisor prompt and switches roles as needed:

| Agent | Role | Can Modify Constitution |
|-------|------|------------------------|
| Supervisor | Constitution Guardian + Router | ✅ Full access |
| Research | Research + validation | Read-only |
| Architect | System design + ADRs | Architecture section |
| Cloud Resource | Cost-optimized provisioning | Cost section |
| Developer | Code gen + documentation | Task updates |
| UI/UX | Design system enforcement | Design section |
| QA | Testing + visual regression | Test results |

## Session Continuity

When a new AI session starts (new chat, different IDE, different AI):
1. AI reads constitution.json
2. Detects ongoing project (non-empty workflows)
3. Reads all reference files (requirements, decisions, conversations)
4. Inspects codebase (file tree, git log, build health)
5. Presents situational briefing
6. Asks: "What would you like to work on next?"

No context is lost. The constitution carries everything.

## File Structure

```
cdapos/
├── constitution/           # Governance layer
│   ├── schema.json         # Validation schema
│   ├── templates/          # New project templates
│   └── projects/           # One folder per project
├── agents/                 # 7 agent system prompts
├── cli-tools/              # Runnable scripts
├── design-system/          # UI/UX standards
├── docs/                   # Documentation
└── .github/workflows/      # CI/CD
```
