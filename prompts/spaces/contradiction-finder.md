---
name: contradiction-finder
surface: spaces
category: knowledge
summary: Find places where documents in a space give different values, rules or dates for the same thing.
use_when: Use before an audit, a handover, or before grounding an agent on a space.
inputs:
  - The space, attached
  - "Optional: topics to focus on"
writes: none
outputs: A table of contradictions with both quotes, document names, dates, and which one looks current.
---

# Find where documents disagree

## Prompt

```text
Using only the attached space, find places where documents disagree.
Focus on: TOPICS, or everything if blank.

Look for different values, limits, dates, owners, steps or definitions
for the same thing.

For each contradiction:
- What it is about.
- Quote from document A, with name, section and date.
- Quote from document B, with name, section and date.
- Which looks more current, and why, or "cannot tell".

Then list the five contradictions most likely to cause a wrong decision.
Do not resolve them. Report them.
```

## Before you run it

- Big spaces produce long lists. Name two or three topics on the first run.

## What you get

A fix list for the space owner, ranked by risk.

## Boundaries

It finds disagreements in text. It cannot know which one the organisation actually follows.
