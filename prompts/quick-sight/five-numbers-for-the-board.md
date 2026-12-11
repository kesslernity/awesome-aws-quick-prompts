---
name: five-numbers-for-the-board
surface: quick-sight
category: reporting
summary: Pick the five numbers that matter most for a review, each with its source sheet, filters and comparison.
use_when: Use before a leadership meeting when the dashboard has fifty numbers and the slot has two minutes.
inputs:
  - The dashboard
  - The audience and what they decide
writes: none
outputs: Five numbers with comparison, one line of meaning each, and the source and filters behind each.
---

# Five numbers for a leadership update

## Prompt

```text
From this dashboard, pick the five numbers AUDIENCE most needs to make
DECISION.

For each number:
- The value and its comparison, against plan, last period or last year.
- One sentence on what it means for the decision.
- Sheet, visual and filters it comes from.

Then list two numbers you left out that someone might ask about, with
their values, so I am ready.

Do not round in ways that change the message. Use the dashboard's own
labels.
```

## Before you run it

- Say what the audience decides. Five numbers for a budget decision differ from five for a safety review.

## What you get

A two minute set of numbers, each traceable to the dashboard.

## Boundaries

It chooses from what the dashboard holds. If the key number is not there, it should tell you.
