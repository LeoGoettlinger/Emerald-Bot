#!/usr/bin/env python3
"""Coverage check: verify all features are assigned and implemented."""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

BASE = Path("/home/samplecraft/Documents/Github/Emerald-Bot")
MAPPING = BASE / "docs/MAPPING.md"
OWNERSHIP = BASE / "docs/FEATURE_OWNERSHIP.md"
MODULES_DIR = BASE / "emerald/modules"
SOURCES_DIR = BASE / "sources"


def parse_mapping():
    """Parse MAPPING.md to get all source cogs."""
    cogs = []
    if not MAPPING.exists():
        return cogs
    content = MAPPING.read_text(encoding="utf-8")
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("|") and not line.startswith("| Source") and not line.startswith("|---"):
            parts = [p.strip() for p in line.split("|")]
            parts = [p for p in parts if p]
            if len(parts) >= 3:
                cog = parts[0]
                if cog and "/" in cog:
                    cogs.append(cog)
    return cogs


def parse_ownership():
    """Parse FEATURE_OWNERSHIP.md to get assigned features."""
    features = {}
    if not OWNERSHIP.exists():
        return features
    content = OWNERSHIP.read_text(encoding="utf-8")
    current_module = None
    for line in content.splitlines():
        line = line.strip()
        if line.startswith("### ") and not line.startswith("####"):
            current_module = line.replace("### ", "").strip()
            continue
        if line.startswith("|") and current_module:
            parts = [p.strip() for p in line.split("|")]
            parts = [p for p in parts if p]
            if len(parts) >= 2 and parts[0] and not parts[0].startswith("Feature") and not parts[0].startswith("-"):
                feature = parts[0]
                if feature not in features:
                    features[feature] = current_module
    return features


def scan_code():
    """Scan emerald/modules/ for actual feature directories."""
    features = {}
    if not MODULES_DIR.exists():
        return features
    for module_dir in MODULES_DIR.iterdir():
        if module_dir.is_dir() and not module_dir.name.startswith("_"):
            for item in module_dir.iterdir():
                if item.is_dir() and not item.name.startswith("_") and not item.name == "locales":
                    feature_name = item.name
                    if feature_name not in features:
                        features[feature_name] = []
                    features[feature_name].append(module_dir.name)
    return features


def scan_sources():
    """Scan sources/ for all available cogs."""
    cogs = []
    if not SOURCES_DIR.exists():
        return cogs
    for repo_dir in SOURCES_DIR.iterdir():
        if repo_dir.is_dir():
            for cog_dir in repo_dir.iterdir():
                if cog_dir.is_dir() and (cog_dir / "info.json").exists():
                    cogs.append(f"{repo_dir.name}/{cog_dir.name}")
    return cogs


def main():
    print("=" * 70)
    print("FEATURE COVERAGE CHECK")
    print("=" * 70)

    mapping_cogs = parse_mapping()
    ownership_features = parse_ownership()
    code_features = scan_code()
    source_cogs = scan_sources()

    print(f"\nSource cogs in MAPPING.md: {len(mapping_cogs)}")
    print(f"Features in FEATURE_OWNERSHIP.md: {len(ownership_features)}")
    print(f"Features in code: {len(code_features)}")
    print(f"Source cogs available: {len(source_cogs)}")

    # Features in ownership but not in code
    paper_only = {f: m for f, m in ownership_features.items() if f not in code_features}
    print(f"\n(a) Features in FEATURE_OWNERSHIP but NOT in code: {len(paper_only)}")
    for f, m in sorted(paper_only.items()):
        print(f"  {f} (assigned to {m})")

    # Features in code but not in ownership
    undocumented = {f: mods for f, mods in code_features.items() if f not in ownership_features}
    print(f"\n(b) Features in code but NOT in FEATURE_OWNERSHIP: {len(undocumented)}")
    for f, mods in sorted(undocumented.items()):
        print(f"  {f} (in modules: {mods})")

    # Check for known missing features
    known_features = [
        "mafiagame", "russianroulettegame", "splitorstealgame", "rolloutgame",
        "connect4", "plaguegame", "typeracer", "ratings", "petpet", "bingo",
        "cah", "crabrave", "elements", "tarot", "roleplay", "recipes",
        "passwordsgenerator", "ctxvar", "editfile", "phenutils", "github",
        "ghissues", "pfpimgen", "covidgraph", "googletrends", "autoping",
        "fakeidentities", "teams", "onepiecebounties", "onepiecegame",
        "cleverbot", "notsobot", "kofitracker"
    ]

    print(f"\n(c) Known missing features check:")
    missing = []
    for f in known_features:
        if f not in code_features:
            missing.append(f)
            print(f"  MISSING: {f}")
        elif f not in ownership_features:
            print(f"  UNDOCUMENTED: {f} (in code but not in ownership)")
        else:
            print(f"  OK: {f} (in {ownership_features[f]})")

    print(f"\nTotal missing from code: {len(missing)}")

    if paper_only or undocumented or missing:
        print("\nSTATUS: FAIL - coverage gaps found")
        return 1
    else:
        print("\nSTATUS: PASS - full coverage")
        return 0


if __name__ == "__main__":
    exit(main())
