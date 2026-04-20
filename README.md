# 🏛️ CDAPOS — Constitution-Driven AI Project Orchestration System

> A governance-first, cost-aware framework for shipping production-grade software with AI coding assistants.

[![Constitution Validation](https://img.shields.io/badge/Constitution-Validated-brightgreen)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

## What is CDAPOS?

CDAPOS gives you the power of a world-class development team by turning any AI coding assistant into a governed, cost-aware, context-preserving engineering partner.

**It works with any IDE** — Cursor, Windsurf, Claude Code, VS Code + Copilot, Gemini CLI.
**It works with any cloud** — AWS, Azure, GCP, Oracle, DigitalOcean.
**It works with any AI model** — Claude, GPT, Gemini, Llama, etc.

### What It Solves

| Problem | Solution |
|---------|----------|
| Context loss between AI sessions | Constitution JSON carries all state |
| Zombie cloud resources | Cost Guardian auto-terminates orphans |
| Half-completed tasks | Pre/post validation gates on every task |
| Wrong-account deployments | CLI profiles locked per-project |
| Broken layouts and bad UX | Design System Contract enforces standards |
| No single source of truth | One JSON file governs everything |

## Quickstart (5 minutes)

### 1. Clone

```bash
git clone https://github.com/YOUR-ORG/cdapos.git
cd cdapos
```

### 2. Create a Project

```bash
chmod +x cli-tools/*.sh
./cli-tools/cdapos-init.sh "My Project Name"
```

This creates `constitution/projects/my-project-name/constitution.json` — your project's source of truth.

### 3. Generate IDE Rules

```bash
./cli-tools/cdapos-generate-ide-configs.sh constitution/projects/my-project-name/constitution.json
```

This generates `.cursorrules`, `.windsurfrules`, `CLAUDE.md`, `AGENTS.md`, and `.github/copilot-instructions.md`.

### 4. Start Building

Copy the contents of `constitution/templates/init-prompt.md` and paste it into your AI coding assistant. The AI will:

- **New project?** → Ask you to describe your idea, build a plan, get approval, execute.
- **Ongoing project?** → Read the constitution, inspect the codebase, show a status briefing, ask what to work on next.

## How It Works

```
You paste init prompt → AI reads constitution.json → AI presents status
→ You give a task → AI updates constitution → AI executes → AI validates
→ AI marks complete → Constitution committed to GitHub → Repeat
```

The constitution is the unbreakable chain. No task runs without updating it first. No resource is created without tagging it. No budget is exceeded without halting.

## Project Structure

```
cdapos/
├── constitution/           # Project constitutions
│   ├── schema.json         # JSON Schema for validation
│   ├── templates/          # Blank templates
│   └── projects/           # One folder per project
├── agents/                 # Agent system prompts (7 agents)
├── cli-tools/              # Runnable scripts
├── design-system/          # UI/UX standards
├── docs/                   # Documentation
└── .github/workflows/      # CI/CD automation
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full system design.

## License

MIT — use it, fork it, ship with it.
