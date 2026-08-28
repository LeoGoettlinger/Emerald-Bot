#!/usr/bin/env python3
"""Deduplication script for FEATURE_OWNERSHIP.md"""
from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

BASE = Path("/home/samplecraft/Documents/Github/Emerald-Bot")
DOC = BASE / "docs/FEATURE_OWNERSHIP.md"
MODULES_DIR = BASE / "emerald/modules"


def parse_feature_ownership():
    """Parse FEATURE_OWNERSHIP.md and extract (feature, module) pairs."""
    if not DOC.exists():
        print(f"ERROR: {DOC} not found")
        return {}

    content = DOC.read_text(encoding="utf-8")
    pairs = []
    current_module = None

    for line in content.splitlines():
        line = line.strip()

        # Detect module headers (### module_name)
        if line.startswith("### ") and not line.startswith("####"):
            current_module = line.replace("### ", "").strip()
            continue

        # Parse table rows
        if line.startswith("|") and current_module:
            parts = [p.strip() for p in line.split("|")]
            # Remove empty first/last elements
            parts = [p for p in parts if p]

            if len(parts) >= 2 and parts[0] and not parts[0].startswith("Feature") and not parts[0].startswith("-"):
                feature = parts[0]
                # Module is either in the second column or derived from the header
                if len(parts) >= 3:
                    module = parts[1]
                    reason = parts[2] if len(parts) > 3 else ""
                else:
                    # 2-column format: | Feature | Reason |
                    module = current_module
                    reason = parts[1] if len(parts) > 1 else ""

                if feature and module and not feature.startswith("-"):
                    pairs.append((feature, module, reason))

    return pairs


def find_duplicates(pairs):
    """Find features appearing in multiple modules."""
    feature_modules = defaultdict(list)
    for feature, module, reason in pairs:
        feature_modules[feature].append(module)

    duplicates = {f: mods for f, mods in feature_modules.items() if len(mods) > 1}
    return duplicates


def find_internal_duplicates(pairs):
    """Find duplicate rows within same module."""
    seen = defaultdict(list)
    for feature, module, reason in pairs:
        key = (feature, module)
        seen[key].append((feature, module, reason))

    internal_dups = {k: v for k, v in seen.items() if len(v) > 1}
    return internal_dups


def count_features_in_code():
    """Count actual feature directories in emerald/modules/."""
    if not MODULES_DIR.exists():
        return {}

    features = {}
    for module_dir in MODULES_DIR.iterdir():
        if module_dir.is_dir() and not module_dir.name.startswith("_"):
            for item in module_dir.iterdir():
                if item.is_dir() and not item.name.startswith("_") and not item.name == "locales":
                    feature_name = item.name
                    if feature_name not in features:
                        features[feature_name] = []
                    features[feature_name].append(module_dir.name)

    return features


def find_code_duplicates(features):
    """Find features in multiple module directories."""
    return {f: mods for f, mods in features.items() if len(mods) > 1}


def main():
    print("=" * 60)
    print("FEATURE DEDUPLICATION REPORT")
    print("=" * 60)

    # Parse doc
    pairs = parse_feature_ownership()
    print(f"\nTotal (feature, module) pairs in doc: {len(pairs)}")

    # Find duplicates in doc
    doc_dups = find_duplicates(pairs)
    print(f"Features in multiple modules (doc): {len(doc_dups)}")
    if doc_dups:
        print("\nDuplicate features in doc:")
        for feature, modules in sorted(doc_dups.items()):
            print(f"  {feature}: {modules}")

    # Find internal duplicates
    internal_dups = find_internal_duplicates(pairs)
    print(f"\nInternal duplicate rows: {len(internal_dups)}")
    if internal_dups:
        print("\nInternal duplicates:")
        for (feature, module), rows in sorted(internal_dups.items()):
            print(f"  {feature} | {module}: {len(rows)} occurrences")

    # Count features in code
    code_features = count_features_in_code()
    print(f"\nTotal unique features in code: {len(code_features)}")

    # Find code duplicates
    code_dups = find_code_duplicates(code_features)
    print(f"Features in multiple modules (code): {len(code_dups)}")
    if code_dups:
        print("\nDuplicate features in code:")
        for feature, modules in sorted(code_dups.items()):
            print(f"  {feature}: {modules}")

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print(f"Doc pairs: {len(pairs)}")
    print(f"Doc duplicates: {len(doc_dups)}")
    print(f"Internal dups: {len(internal_dups)}")
    print(f"Code features: {len(code_features)}")
    print(f"Code duplicates: {len(code_dups)}")

    if doc_dups or internal_dups or code_dups:
        print("\nSTATUS: FAIL - duplicates found")
        return 1
    else:
        print("\nSTATUS: PASS - no duplicates")
        return 0


if __name__ == "__main__":
    exit(main())
