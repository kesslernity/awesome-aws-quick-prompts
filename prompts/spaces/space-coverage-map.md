---
name: space-coverage-map
surface: spaces
category: knowledge
summary: Map what a space covers, what looks out of date, and which questions it cannot answer.
use_when: Use when you inherit a space, or before you point an agent or a team at one.
inputs:
  - The space, attached to the chat
  - What the space is meant to support
writes: none
outputs: A coverage table by topic, stale or duplicate documents, and questions the space cannot answer.
---

# What is in this space, and what is missing

## Prompt

```text
Using only the attached space, map what it covers. It is meant to support:
PURPOSE.

1. Topics covered, as a table: topic, main documents, most recent date
   you can see.
2. Documents that look superseded, duplicated or contradicted by a newer
   one in the space.
3. Ten questions someone doing PURPOSE would ask that this space cannot
   answer, and what kind of document would.
4. Anything in the space that does not belong to PURPOSE.

Name documents exactly as they appear. If you cannot see a date, say so.
```

## Before you run it

- Attach the space from Add context. While it is attached, Quick answers from that space and tells you when the answer is not there.

## What you get

A short audit that tells you whether the space is fit to ground an agent.

## Boundaries

It sees what the space holds today and the dates it can read. It does not edit or remove anything.
