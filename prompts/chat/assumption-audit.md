---
name: assumption-audit
surface: chat
category: thinking
summary: List what a plan quietly assumes, how sure we are of each, and which one would hurt most if wrong.
use_when: Use before you commit to a plan, budget or schedule that others will be held to.
inputs:
  - The plan, pasted or uploaded
writes: none
outputs: A ranked table of assumptions with evidence, confidence and the cheapest way to test each.
---

# Audit the assumptions in a plan

## Prompt

```text
Read the plan below and list every assumption it depends on, stated or not.

For each assumption, give:
- The assumption, in one sentence.
- Where the plan relies on it (quote or section).
- Evidence in the plan that it holds, or "none given".
- Confidence: high, medium or low, and why.
- What breaks if it is wrong.
- The cheapest way to test it this week.

Rank them by damage if wrong, worst first. Then name the one assumption
I should test before anything else, and why.

Plan:
PASTE PLAN
```

## Before you run it

- Paste the plan as written for its readers, not a summary of it.

## What you get

The assumptions made visible, ranked, with a first test to run.

## Boundaries

It judges the plan from the text only. It does not know your history or your people.
