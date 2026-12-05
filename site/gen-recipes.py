#!/usr/bin/env python3
"""Generate site/recipes-data.soil from the canonical data/recipes.json."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "data/recipes.json").read_text())
out = ROOT / "site/recipes-data.soil"


def q(value):
    return json.dumps(str(value), ensure_ascii=False)


def string_list(values):
    return "(list " + " ".join(q(v) for v in values) + ")"


def record(pairs):
    return "(list " + " ".join(f"(list :{key} {value if isinstance(value, int) else q(value)})" for key, value in pairs) + ")"


def link_list(links):
    if not links:
        return "(list)"
    return "(list " + " ".join(record([("label", link["label"]), ("url", link["url"])]) for link in links) + ")"


lines = [
    "; SPDX-License-Identifier: MIT OR Apache-2.0",
    "; GENERATED from data/recipes.json by site/gen-recipes.py. Do not edit.",
    "",
    "(defun recipe-maturity-counts ()",
    "  " + record([(m, sum(1 for r in data['recipes'] if r['maturity'] == m)) for m in ("verified", "experimental", "concept")]) + ")",
    "",
    "(defun recipe-catalog ()",
    "  (list",
]
for recipe in data["recipes"]:
    lines.extend([
        "    (list",
        f"      (list :slug {q(recipe['slug'])})",
        f"      (list :title {q(recipe['title'])})",
        f"      (list :maturity {q(recipe['maturity'])})",
        f"      (list :summary {q(recipe['summary'])})",
        f"      (list :tags {string_list(recipe['tags'])})",
        f"      (list :evidence {string_list(recipe['evidence'])})",
        f"      (list :caveat {q(recipe['caveat'])})",
        f"      (list :links {link_list(recipe['links'])})",
        f"      (list :command {q(recipe.get('command', ''))}))",
    ])
lines.extend(["  ))", ""])
out.write_text("\n".join(lines))
print(f"wrote {out.relative_to(ROOT)} ({len(data['recipes'])} recipes)")
