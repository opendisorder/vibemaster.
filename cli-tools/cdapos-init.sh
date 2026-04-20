#!/bin/bash
# cdapos-init.sh — Initialize a new CDAPOS project
# Usage: ./cli-tools/cdapos-init.sh "Project Name"

set -euo pipefail

PROJECT_NAME="${1:?Usage: cdapos-init.sh \"Project Name\"}"
PROJECT_ID=$(echo "$PROJECT_NAME" | tr '[:upper:]' '[:lower:]' | tr ' ' '-' | tr -cd 'a-z0-9-')
PROJECT_DIR="constitution/projects/${PROJECT_ID}"
TEMPLATE="constitution/templates/constitution.template.json"
UUID=$(uuidgen 2>/dev/null || python3 -c 'import uuid; print(uuid.uuid4())')
NOW=$(date -u +"%Y-%m-%dT%H:%M:%SZ")

echo "🏛️  Initializing CDAPOS project: ${PROJECT_NAME}"
echo "   Project ID: ${PROJECT_ID}"

# Prevent overwriting existing projects
if [ -d "$PROJECT_DIR" ]; then
  echo "⚠️  Project directory already exists: ${PROJECT_DIR}"
  echo "   To start fresh, delete it first: rm -rf ${PROJECT_DIR}"
  exit 1
fi

# Create project directory
mkdir -p "${PROJECT_DIR}/references"

# Generate constitution from template
if [ -f "$TEMPLATE" ]; then
  sed -e "s/{{PROJECT_ID}}/${UUID}/g" \
      -e "s/{{PROJECT_NAME}}/${PROJECT_NAME}/g" \
      -e "s/{{CREATED_AT}}/${NOW}/g" \
      -e "s/{{LAST_UPDATED}}/${NOW}/g" \
      "$TEMPLATE" > "${PROJECT_DIR}/constitution.json"
  echo "✅ Constitution created from template"
else
  echo "⚠️  Template not found at ${TEMPLATE}. Creating minimal constitution."
  cat > "${PROJECT_DIR}/constitution.json" << EOF
{
  "version": "2.0.0",
  "project": {
    "id": "${UUID}",
    "name": "${PROJECT_NAME}",
    "status": "planning",
    "health_score": 100,
    "created_at": "${NOW}",
    "last_updated": "${NOW}"
  },
  "constitutional_rules": {
    "primary": "Update this file BEFORE any task execution.",
    "enforcement": "strict",
    "rules": []
  },
  "tech_stack": {},
  "cli_configuration": { "active_profile": null, "require_explicit_selection": true, "profiles": {} },
  "cost_optimization": { "budget": { "daily_limit": 50, "current_spend_today": 0 }, "active_resources": [] },
  "workflows": [],
  "agents": {}
}
EOF
fi

# Create human-readable version
cat > "${PROJECT_DIR}/constitution.md" << EOF
# ${PROJECT_NAME}

**Status**: planning | **Created**: ${NOW}

See \`constitution.json\` for the full source of truth.
EOF

# Copy reference templates
cp constitution/templates/references/requirements.md "${PROJECT_DIR}/references/"
cp constitution/templates/references/decision-log.md "${PROJECT_DIR}/references/"
cp constitution/templates/references/conversation-log.md "${PROJECT_DIR}/references/"

echo ""
echo "📁 Project created at: ${PROJECT_DIR}/"
echo "📜 Constitution: ${PROJECT_DIR}/constitution.json"
echo "📋 References: ${PROJECT_DIR}/references/"
echo ""
echo "Next steps:"
echo "  1. Edit constitution.json to set your tech stack and CLI profiles"
echo "  2. Run: ./cli-tools/cdapos-generate-ide-configs.sh ${PROJECT_DIR}/constitution.json"
echo "  3. Copy constitution/templates/init-prompt.md into your AI coding assistant"
echo "  4. Start building!"
