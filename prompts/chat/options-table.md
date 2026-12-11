---
name: options-table
surface: chat
category: thinking
summary: Lay out two to five options side by side on the criteria that matter, and say which criterion decides it.
use_when: Use when a choice is stuck because each person is arguing a different criterion.
inputs:
  - The options
  - The criteria, or let the prompt propose them
writes: none
outputs: A comparison table, the deciding criterion, and what you would need to know to be sure.
---

# Options table for a choice

## Prompt

```text
Help me compare these options.

Options: OPTION A, OPTION B, OPTION C.
What we are trying to achieve: GOAL.
Criteria I care about (optional): CRITERIA.

1. If I gave no criteria, propose four to six, and say why each matters
   for this goal.
2. Build a table: one row per option, one column per criterion, with a
   short fact or estimate in each cell. Mark estimates as estimates.
3. Name the criterion that actually separates the options. Often it is
   one, not all of them.
4. Say which option wins on that criterion and what it gives up.
5. List what we would need to find out to be confident, and who could
   tell us.

Do not average scores. Do not pick a winner if the facts do not support
one; say what is missing instead.
```

## Before you run it

- Use General knowledge mode for a choice about ideas, or attach a space if the options are described in your documents.

## What you get

One table that shows the real tradeoff, and the question to answer next.

## Boundaries

Estimates are the model's unless you supply the numbers. The choice is yours.
