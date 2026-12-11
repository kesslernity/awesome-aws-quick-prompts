---
name: decision-memo-from-notes
surface: chat
category: writing
summary: Turn pasted notes into a one page decision memo with the choice, the options and what would change the answer.
use_when: Use when you have notes from a discussion and need a decision written down before people remember it differently.
inputs:
  - Your notes, pasted
  - Who decides and by when
writes: none
outputs: "A one page memo: decision asked for, options, recommendation, risks, and the open questions."
---

# Decision memo from rough notes

## Prompt

```text
Turn the notes below into a one page decision memo.

Decision owner: NAME AND ROLE.
Decision needed by: DATE.

Structure:
1. The decision, in one sentence that can be answered yes or no.
2. Background, three sentences at most.
3. Options, as a table: option, what it gets us, what it costs, main risk.
4. Recommendation, with the single reason that decides it.
5. What would change the recommendation.
6. Open questions, each with who can answer it.

Rules. Use only what is in the notes. Where the notes are silent, write
"not in the notes" rather than filling the gap. Keep every number exactly
as written. Do not add options nobody raised; list them separately under
"Options not discussed" if you think one is missing.

Notes:
PASTE NOTES HERE
```

## Before you run it

- Set the knowledge mode to General knowledge so the memo comes only from your notes, not from other Quick resources.
- Paste the notes as they are. Tidying them first hides what was actually said.

## What you get

A memo you can send for a decision, with every gap marked instead of guessed.

## Boundaries

It writes nothing outside the conversation. The memo is a draft: check the options table against what people actually agreed.
