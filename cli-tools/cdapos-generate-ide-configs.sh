#!/bin/bash
# cdapos-generate-ide-configs.sh — Generate IDE rule files from constitution.json
# Usage: ./cli-tools/cdapos-generate-ide-configs.sh path/to/constitution.json

set -euo pipefail

CONSTITUTION="${1:?Usage: cdapos-generate-ide-configs.sh path/to/constitution.json}"

if [ ! -f "$CONSTITUTION" ]; then
  echo "❌ Constitution not found: $CONSTITUTION"
  exit 1
fi

# Extract key values using python (portable across macOS/Linux)
PROJECT_NAME=$(python3 -c "import json; print(json.load(open('$CONSTITUTION'))['project']['name'])")
PROJECT_PURPOSE=$(python3 -c "import json; print(json.load(open('$CONSTITUTION'))['project'].get('purpose',''))" 2>/dev/null || echo "")
PROJECT_STATUS=$(python3 -c "import json; print(json.load(open('$CONSTITUTION'))['project']['status'])")

echo "🔧 Generating IDE configs for: ${PROJECT_NAME}"

# Generate the shared rules content
cat > .cursorrules << RULES
# CDAPOS Project: ${PROJECT_NAME}
# Purpose: ${PROJECT_PURPOSE}
# Status: ${PROJECT_STATUS}
# Auto-generated — do not edit manually. Regenerate with:
#   ./cli-tools/cdapos-generate-ide-configs.sh ${CONSTITUTION}

## Constitutional Rules
- Read and update constitution.json BEFORE any task execution
- Never assume CLI accounts — always ask which profile to use
- Daily budget limits are hard stops — halt if exceeded
- All cloud resources must be tagged: project, owner, cost-center
- Screenshots required after UI changes: 375px mobile + 1440px desktop

## Session Start (CRITICAL)
- On every new session: read constitution.json, all reference files, scan codebase
- For ongoing projects: present a situational briefing before asking for work
- Never ask user to re-explain the project — read the constitution

## Coding Standards
- TypeScript strict mode, no \`any\` without justification
- One component per file, max 200 lines
- Every file: top comment with purpose + dependencies
- Error boundaries around async data-fetching components
- Mobile-first responsive design (min-width media queries)
- Use pre-built UI components (shadcn/ui) before custom code

## Design System
- Breakpoints: 375px → 768px → 1024px → 1440px
- Typography: Inter (primary), JetBrains Mono (code)
- Spacing: 4px base scale
- Animations: 150ms micro, 300ms normal, cubic-bezier(0.4, 0, 0.2, 1)

## Anti-Patterns (NEVER)
- Never use overflow:hidden on body
- Never set fixed heights on text containers
- Never use absolute pixel widths on layout containers
- Never truncate text mid-word
- Never commit .env files
- Never deploy to production without staging first

## Testing (before marking complete)
- Build passes (exit 0)
- Lint passes (exit 0)
- Type check passes (exit 0)
- New code has unit tests

## Agent System
Read full agent prompts from agents/*/system-prompt.md:
- Supervisor: Constitution Guardian (primary role)
- Research: Validated research with source hierarchy
- Architect: System design with ADRs
- Cloud Resource: Cost-optimized provisioning
- Developer: Production-grade code generation
- UI/UX: Design system enforcement
- QA: 5-level testing hierarchy
RULES

# Copy to all IDE formats
cp .cursorrules .windsurfrules
cp .cursorrules CLAUDE.md
cp .cursorrules AGENTS.md
mkdir -p .github
cp .cursorrules .github/copilot-instructions.md

echo "✅ Generated:"
echo "   .cursorrules"
echo "   .windsurfrules"
echo "   CLAUDE.md"
echo "   AGENTS.md"
echo "   .github/copilot-instructions.md"
