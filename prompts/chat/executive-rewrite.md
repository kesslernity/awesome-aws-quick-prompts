---
name: executive-rewrite
surface: chat
category: writing
summary: Cut a long update to 150 words that lead with the ask, keeping every number and date exactly.
use_when: Use when a status update or email is accurate but too long for the person who has to act on it.
inputs:
  - The text, pasted
  - Who reads it and what you need from them
writes: none
outputs: A 150 word version that opens with the ask, plus a list of what was cut.
---

# Rewrite for an executive reader

## Prompt

```text
Rewrite the text below for READER, who needs to DECIDE OR KNOW WHAT.

Rules:
1. First sentence: what I need from them, and by when.
2. 150 words at most.
3. Keep every number, date and name exactly as written.
4. No new facts, no softening of bad news.
5. Plain words. No jargon the reader would have to ask about.

After the rewrite, list what you cut, so I can check nothing important
went.

Text:
PASTE TEXT
```

## Before you run it

- Name the reader. The same update rewritten for a CFO and for a site manager should not look the same.

## What you get

A short version you can send, and a cut list to check against.

## Boundaries

It rewrites; it does not check that the facts in your text are right.
