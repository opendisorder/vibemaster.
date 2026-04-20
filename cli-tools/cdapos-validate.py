#!/usr/bin/env python3
"""cdapos-validate.py — Validate constitution.json against schema rules.

Usage:
  python3 cli-tools/cdapos-validate.py constitution/projects/my-project/constitution.json
  python3 cli-tools/cdapos-validate.py  # validates all projects
"""

import json
import sys
import hashlib
import glob
from pathlib import Path


def validate(constitution_path: str) -> bool:
    errors = []
    warnings = []

    # Load file
    path = Path(constitution_path)
    try:
        raw = path.read_text()
        constitution = json.loads(raw)
    except json.JSONDecodeError as e:
        print(f"❌ CRITICAL: Invalid JSON in {constitution_path}: {e}")
        return False
    except FileNotFoundError:
        print(f"❌ File not found: {constitution_path}")
        return False

    print(f"\n🔍 Validating: {constitution_path}")

    # Required top-level keys
    required_keys = ["version", "project", "constitutional_rules", "workflows",
                     "agents", "cost_optimization"]
    for key in required_keys:
        if key not in constitution:
            errors.append(f"Missing required key: {key}")

    # Project validation
    project = constitution.get("project", {})
    for field in ["id", "name", "status", "created_at"]:
        if not project.get(field):
            errors.append(f"project.{field} is empty or missing")

    valid_statuses = ["planning", "development", "testing", "staging", "production", "maintenance"]
    if project.get("status") and project["status"] not in valid_statuses:
        errors.append(f"project.status '{project['status']}' not valid. Must be: {valid_statuses}")

    # Budget validation
    budget = constitution.get("cost_optimization", {}).get("budget", {})
    daily_limit = budget.get("daily_limit", float("inf"))
    daily_spend = budget.get("current_spend_today", 0)

    if daily_spend > daily_limit:
        errors.append(f"⚠️  BUDGET EXCEEDED: ${daily_spend:.2f} > ${daily_limit:.2f} daily limit")
    elif daily_limit > 0 and daily_spend / daily_limit >= 0.8:
        warnings.append(f"Budget at {daily_spend/daily_limit*100:.0f}%: ${daily_spend:.2f} / ${daily_limit:.2f}")

    # Workflow validation
    for wf in constitution.get("workflows", []):
        if not wf.get("id"):
            errors.append(f"Workflow missing id: {wf.get('phase', 'unknown')}")
        for task in wf.get("tasks", []):
            tid = task.get("id", "unknown")
            if task.get("status") == "in_progress" and not task.get("started_at"):
                errors.append(f"Task {tid} is in_progress but has no started_at")
            if task.get("status") == "completed" and not task.get("completed_at"):
                errors.append(f"Task {tid} is completed but has no completed_at")

    # Active resources must have tags
    for resource in constitution.get("cost_optimization", {}).get("active_resources", []):
        tags = resource.get("tags", {})
        for required_tag in ["project", "owner", "cost-center"]:
            if required_tag not in tags:
                errors.append(f"Resource {resource.get('id', '?')} missing tag: {required_tag}")

    # Report
    if warnings:
        for w in warnings:
            print(f"   ⚠️  {w}")

    if errors:
        print(f"   ❌ FAILED ({len(errors)} errors):")
        for err in errors:
            print(f"      • {err}")
        return False
    else:
        content_hash = hashlib.sha256(raw.encode()).hexdigest()[:16]
        print(f"   ✅ Valid. Hash: sha256:{content_hash}")
        return True


if __name__ == "__main__":
    if len(sys.argv) > 1:
        files = sys.argv[1:]
    else:
        files = glob.glob("constitution/projects/*/constitution.json")

    if not files:
        print("No constitution files found.")
        print("Usage: python3 cli-tools/cdapos-validate.py [path/to/constitution.json]")
        sys.exit(1)

    results = [validate(f) for f in files]
    print(f"\n{'='*50}")
    print(f"Results: {sum(results)}/{len(results)} valid")
    sys.exit(0 if all(results) else 1)
