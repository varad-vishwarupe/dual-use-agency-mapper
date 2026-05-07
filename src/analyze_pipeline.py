"""
analyze_pipeline.py

Validates the pipeline.json data structure and reports gap statistics
across the actor pipeline.

Usage:
    python src/analyze_pipeline.py [path/to/pipeline.json]

Default: data/pipeline.json

Standard library only.
"""

import argparse
import json
import sys
from pathlib import Path


REQUIRED_ACTOR_FIELDS = [
    "id", "name", "stage", "description",
    "epistemic_distance", "agency",
    "current_governance_weight", "agency_aware_governance_weight",
    "primary_decisions", "real_constraints",
]


def validate(data: dict) -> list:
    """Return list of validation errors. Empty list = valid."""
    errors = []

    for top_field in ["title", "actors", "key_observations"]:
        if top_field not in data:
            errors.append(f"Missing top-level field: {top_field}")

    if "actors" in data:
        for i, actor in enumerate(data["actors"]):
            for field in REQUIRED_ACTOR_FIELDS:
                if field not in actor:
                    errors.append(f"Actor {i} ({actor.get('name', '?')}) missing field: {field}")
                    continue
            for metric in ["epistemic_distance", "agency",
                           "current_governance_weight", "agency_aware_governance_weight"]:
                if metric in actor:
                    val = actor[metric]
                    if not isinstance(val, (int, float)) or val < 0 or val > 1:
                        errors.append(f"Actor {actor.get('name', '?')}: {metric} must be in [0, 1], got {val}")

        # Stages should be sequential
        stages = [a.get("stage") for a in data["actors"] if "stage" in a]
        if stages != sorted(stages):
            errors.append("Actor stages are not in ascending order")

    return errors


def gap_summary(data: dict) -> dict:
    """Compute responsibility-gap and responsibility-void statistics."""
    actors = data["actors"]
    summary = {
        "total_actors": len(actors),
        "responsibility_burdens": [],
        "responsibility_voids": [],
        "well_aligned": [],
    }

    for a in actors:
        gap = a["agency_aware_governance_weight"] - a["current_governance_weight"]
        entry = {
            "name": a["name"],
            "stage": a["stage"],
            "gap": round(gap, 3),
            "agency": a["agency"],
            "current_weight": a["current_governance_weight"],
        }
        if gap < -0.15:
            summary["responsibility_burdens"].append(entry)
        elif gap > 0.15:
            summary["responsibility_voids"].append(entry)
        else:
            summary["well_aligned"].append(entry)

    return summary


def print_report(data: dict):
    print("=" * 70)
    print(f"Pipeline: {data.get('title', '?')}")
    print(f"Source: {data.get('source_paper', '?')}")
    print(f"Version: {data.get('version', '?')}")
    print("=" * 70)
    print()

    errors = validate(data)
    if errors:
        print("[VALIDATION ERRORS]")
        for e in errors:
            print(f"  - {e}")
        print()
        return

    print("[OK] Validation passed")
    print()

    # Per-actor profile table
    print("Actor profiles:")
    print(f"  {'Stage':<6}{'Name':<28}{'Distance':>10}{'Agency':>9}{'CurGov':>9}{'AwareGov':>10}{'Gap':>8}")
    print(f"  {'-' * 80}")
    for a in data["actors"]:
        gap = a["agency_aware_governance_weight"] - a["current_governance_weight"]
        print(f"  {a['stage']:<6}{a['name'][:26]:<28}"
              f"{a['epistemic_distance']:>10.2f}"
              f"{a['agency']:>9.2f}"
              f"{a['current_governance_weight']:>9.2f}"
              f"{a['agency_aware_governance_weight']:>10.2f}"
              f"{gap:>+8.2f}")
    print()

    summary = gap_summary(data)
    print(f"Responsibility burdens (current_gov >> agency):")
    if not summary["responsibility_burdens"]:
        print("  (none)")
    for b in summary["responsibility_burdens"]:
        print(f"  Stage {b['stage']} {b['name']}: gap = {b['gap']}")
    print()

    print(f"Responsibility voids (agency >> current_gov):")
    if not summary["responsibility_voids"]:
        print("  (none)")
    for v in summary["responsibility_voids"]:
        print(f"  Stage {v['stage']} {v['name']}: gap = +{v['gap']}")
    print()

    print(f"Well-aligned actors:")
    if not summary["well_aligned"]:
        print("  (none)")
    for w in summary["well_aligned"]:
        print(f"  Stage {w['stage']} {w['name']}")
    print()

    print(f"Key observations: {len(data.get('key_observations', []))}")
    for obs in data.get("key_observations", []):
        print(f"  - {obs['title']}")
    print()


def main():
    parser = argparse.ArgumentParser(description="Validate and analyse dual-use pipeline data.")
    parser.add_argument("path", nargs="?", default="data/pipeline.json",
                        help="Path to pipeline.json (default: data/pipeline.json)")
    args = parser.parse_args()

    p = Path(args.path)
    if not p.exists():
        print(f"ERROR: {p} not found", file=sys.stderr)
        sys.exit(2)

    with open(p) as f:
        data = json.load(f)

    print_report(data)


if __name__ == "__main__":
    main()
