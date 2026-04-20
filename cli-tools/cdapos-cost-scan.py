#!/usr/bin/env python3
"""cdapos-cost-scan.py — Scan for orphaned/zombie cloud resources.

Usage:
  python3 cli-tools/cdapos-cost-scan.py constitution/projects/my-project/constitution.json
  python3 cli-tools/cdapos-cost-scan.py  # scans all projects
"""

import json
import subprocess
import sys
import glob
from pathlib import Path


def scan_aws_instances(profile: str, project_tag: str) -> list:
    """Find EC2 instances tagged with project but not tracked in constitution."""
    try:
        result = subprocess.run(
            ["aws", "ec2", "describe-instances",
             "--profile", profile,
             "--filters", f"Name=tag:project,Values={project_tag}",
             "--query", "Reservations[].Instances[].{ID:InstanceId,Type:InstanceType,"
                        "State:State.Name,LaunchTime:LaunchTime}",
             "--output", "json"],
            capture_output=True, text=True, timeout=30
        )
        if result.returncode != 0:
            return []
        return json.loads(result.stdout or "[]")
    except (subprocess.TimeoutExpired, FileNotFoundError):
        return []


def find_zombies(constitution_path: str):
    """Compare active_resources in constitution against actual cloud state."""
    constitution = json.loads(Path(constitution_path).read_text())
    cost = constitution.get("cost_optimization", {})
    tracked_ids = {r["id"] for r in cost.get("active_resources", [])}
    project_id = constitution.get("project", {}).get("id", "unknown")
    project_name = constitution.get("project", {}).get("name", "unknown")

    print(f"\n🔍 Scanning: {project_name} (tracked resources: {len(tracked_ids)})")

    # Check for stale tracked resources (no auto-terminate tag)
    stale = []
    for resource in cost.get("active_resources", []):
        tags = resource.get("tags", {})
        if "auto-terminate" not in tags:
            stale.append(resource)

    if stale:
        print(f"   ⚠️  {len(stale)} tracked resources WITHOUT auto-terminate tag:")
        for r in stale:
            print(f"      • {r['id']} ({r.get('type', '?')}) — {r.get('purpose', '?')}")

    # Scan AWS profiles if available
    zombies = []
    profiles = constitution.get("cli_configuration", {}).get("profiles", {})
    for name, profile in profiles.items():
        if profile.get("provider") == "aws" and profile.get("auth_status") == "authenticated":
            print(f"   Scanning AWS profile: {name}...")
            instances = scan_aws_instances(name, project_id)
            for inst in instances:
                if inst.get("State") in ["running", "stopped"] and inst["ID"] not in tracked_ids:
                    zombies.append({
                        "id": inst["ID"],
                        "type": inst.get("Type"),
                        "profile": name,
                        "state": inst.get("State")
                    })

    if zombies:
        print(f"\n   🧟 ZOMBIES FOUND: {len(zombies)} untracked resources!")
        for z in zombies:
            print(f"      • {z['id']} ({z['type']}) on {z['profile']} — {z['state']}")
    elif not stale:
        print("   ✅ No zombie resources found.")

    # Budget status
    budget = cost.get("budget", {})
    daily_spend = budget.get("current_spend_today", 0)
    daily_limit = budget.get("daily_limit", 0)
    if daily_limit > 0:
        pct = (daily_spend / daily_limit) * 100
        icon = "🔴" if pct >= 95 else "🟠" if pct >= 80 else "🟡" if pct >= 50 else "🟢"
        print(f"   {icon} Budget: ${daily_spend:.2f} / ${daily_limit:.2f} ({pct:.0f}%)")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        files = sys.argv[1:]
    else:
        files = glob.glob("constitution/projects/*/constitution.json")

    if not files:
        print("No constitution files found.")
        sys.exit(1)

    for f in files:
        find_zombies(f)

    print(f"\n{'='*50}")
    print("Scan complete.")
