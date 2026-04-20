# Quickstart

## Prerequisites
- Python 3.8+ (for validation scripts)
- Git
- A shell (bash/zsh)
- An AI coding assistant (Cursor, Claude Code, Windsurf, Gemini CLI, VS Code + Copilot)

## Setup (5 minutes)

### 1. Clone
```bash
git clone https://github.com/YOUR-ORG/cdapos.git
cd cdapos
```

### 2. Make scripts executable
```bash
chmod +x cli-tools/*.sh
```

### 3. Create your first project
```bash
./cli-tools/cdapos-init.sh "My Awesome App"
```

### 4. Configure your project
Edit `constitution/projects/my-awesome-app/constitution.json`:
- Set `project.purpose` and `project.description`
- Fill in `tech_stack` with your choices
- Add CLI profiles in `cli_configuration.profiles`
- Adjust `cost_optimization.budget.daily_limit`

### 5. Generate IDE rules
```bash
./cli-tools/cdapos-generate-ide-configs.sh constitution/projects/my-awesome-app/constitution.json
```

### 6. Start building
Copy `constitution/templates/init-prompt.md` → paste into your AI assistant.

The AI will read your constitution and either:
- **New project**: Ask you to describe your idea
- **Ongoing project**: Show a status briefing and ask what to work on next

### 7. Validate (optional)
```bash
python3 cli-tools/cdapos-validate.py
```

## What Happens Next

Every time you start a new AI session:
1. Paste the init prompt (same one every time)
2. The AI reads the constitution, inspects codebase, shows status
3. You tell it what to work on
4. It updates the constitution, executes, validates, commits
5. Next session picks up exactly where you left off
