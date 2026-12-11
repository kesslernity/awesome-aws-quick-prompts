#!/usr/bin/env python3
"""Prove each rule in check.py fires on a broken file and stays quiet on a good one.

Builds a throwaway copy of one good prompt, breaks it one way per case,
and checks that check_prompt reports the expected problem. Standard library only.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check

GOOD = """---
name: sample
surface: chat
category: test
summary: A sample.
use_when: Use when testing.
inputs:
  - Something
writes: none
outputs: Text.
---

# Sample

## Prompt

```text
Summarise this. Do not send it to anyone.
Create a table of the main points.
```

## Before you run it

- Nothing.

## What you get

Text.

## Boundaries

It reads only.
"""

FLOW_PROMPT = "Build a flow called X.\nThe flow only reads.\nShow me the steps before you build it."

CASES = [
    # (label, folder, stem, text, expected substring or None for clean)
    ("clean baseline", "chat", "sample", GOOD, None),
    ("negative control: create a table is not a write", "chat", "sample", GOOD, None),
    ("missing field", "chat", "sample", GOOD.replace("category: test\n", ""), "category is missing"),
    ("name mismatch", "chat", "other", GOOD, "does not match the file name"),
    ("surface mismatch", "spaces", "sample", GOOD, "does not match its folder"),
    ("unknown folder", "misc", "sample", GOOD.replace("surface: chat", "surface: misc"), "is not one of"),
    ("writes without section", "chat", "sample", GOOD.replace("writes: none", "writes: email"), "no '## What it writes'"),
    ("missing section", "chat", "sample", GOOD.replace("## Boundaries", "## Limits"), "missing section"),
    ("sections out of order", "chat", "sample",
        GOOD.replace("## What you get\n\nText.\n\n## Boundaries\n\nIt reads only.\n",
                     "## Boundaries\n\nIt reads only.\n\n## What you get\n\nText.\n"), "out of order"),
    ("two text blocks", "chat", "sample", GOOD + "\n```text\nmore\n```\n", "expected one"),
    ("write verb", "chat", "sample", GOOD.replace("Create a table", "Send the table to the team"), "write verb"),
    ("write verb, other form", "chat", "sample", GOOD.replace("Create a table", "Post the points in the channel"), "write verb"),
    ("flow without only reads", "flows", "sample",
        GOOD.replace("surface: chat", "surface: flows").replace("category: test", "category: flow-building").replace(
            "Summarise this. Do not send it to anyone.\nCreate a table of the main points.",
            FLOW_PROMPT.replace("The flow only reads.", "The flow reads.")), "only reads"),
    ("flow without step review", "flows", "sample",
        GOOD.replace("surface: chat", "surface: flows").replace("category: test", "category: flow-building").replace(
            "Summarise this. Do not send it to anyone.\nCreate a table of the main points.",
            FLOW_PROMPT.replace("before you build it", "after")), "before you build it"),
    ("good flow", "flows", "sample",
        GOOD.replace("surface: chat", "surface: flows").replace("category: test", "category: flow-building").replace(
            "Summarise this. Do not send it to anyone.\nCreate a table of the main points.", FLOW_PROMPT), None),
    ("create aimed at a record", "chat", "sample", GOOD.replace("Create a table of the main points.", "Create a ticket for each point."), "write verb"),
    ("update across a wrapped line", "chat", "sample", GOOD.replace("Create a table of the main points.", "Then update\nthe record in the tracker."), "write verb"),
    ("negative control: negation on the wrapped line", "chat", "sample", GOOD.replace("Create a table of the main points.", "It must not email anyone or\nupdate any system."), None),
    ("build a flow outside flows", "chat", "sample",
        GOOD.replace("Create a table of the main points.", "Build a flow that reads this."), "only a flows prompt"),
]


def main():
    bad = 0
    for label, folder, stem, text, expect in CASES:
        fm, body = check.front_matter(text)
        found = check.check_prompt(f"prompts/{folder}/{stem}.md", folder, stem, fm, body)
        if expect is None and found:
            print(f"FAIL {label}: expected clean, got {found}"); bad += 1
        elif expect is not None and not any(expect in f for f in found):
            print(f"FAIL {label}: expected {expect!r}, got {found}"); bad += 1
    # dash rule
    tmp = os.path.join(check.ROOT, "tools", "_dash_probe.md")
    open(tmp, "w", encoding="utf-8").write("a " + chr(0x2014) + " b\n")
    try:
        if not any("_dash_probe" in p for p in check.check_dashes()):
            print("FAIL dash rule: em dash not caught"); bad += 1
    finally:
        os.remove(tmp)
    print(f"{len(CASES) + 1} cases, {bad} problems")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
