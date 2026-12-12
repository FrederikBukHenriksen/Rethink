#!/usr/bin/env python3
"""Flyt søgelisten over til den forenklede form (2026-12-12).

- `colorsAllowed` / `colorsRejected` bliver til fritekstfeltet `requirements`.
- `platforms` fjernes: alle rækker søges på alle platforme.

Input: output fra `db_list targets` gemt som JSON-linjer ({"id", "data", "version"}).
Output: JSON med `ops` til `db_write` (højst 50 pr. kald), med `ifVersion`.
Rækker, der allerede har `requirements`, får kun de gamle felter fjernet.

    python3 -I tools/migrate_targets.py targets.jsonl > ops.json
"""
import json
import sys


def requirements_from_colors(d):
    parts = []
    allowed = [c for c in d.get("colorsAllowed") or [] if str(c).strip()]
    rejected = [c for c in d.get("colorsRejected") or [] if str(c).strip()]
    if allowed:
        parts.append("Farve: " + " eller ".join(allowed) + ".")
    if rejected:
        parts.append("Må ikke være " + " eller ".join(rejected) + ".")
    return " ".join(parts)


def ops_for(doc):
    d = doc["data"]
    patch = {}
    if not isinstance(d.get("requirements"), str):
        patch["requirements"] = requirements_from_colors(d)
    for k in ("colorsAllowed", "colorsRejected", "platforms"):
        if k in d:
            patch[k] = {"__delete__": True}
    if not patch:
        return None
    return {"op": "update", "path": "targets/" + doc["id"], "ifVersion": doc["version"], "data": patch}


def main(path):
    docs = [json.loads(line) for line in open(path, encoding="utf-8") if line.strip()]
    ops = [o for o in (ops_for(d) for d in docs) if o]
    batches = [ops[i:i + 50] for i in range(0, len(ops), 50)]
    json.dump({"batches": batches}, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(sys.argv[1])
