---
name: technical-query-reply
surface: chat
category: engineering
summary: Draft a reply to a technical query using only the specification extract you paste, and flag what the spec does not cover.
use_when: Use when a contractor or vendor asks a technical question and you need a reply grounded in the specification.
inputs:
  - The query, pasted
  - The relevant specification extract, pasted or uploaded
writes: none
outputs: A draft reply with section references, plus a list of points the spec does not settle.
---

# Reply to a technical query against the spec

## Prompt

```text
Draft a reply to the technical query below, using only the specification
extract provided.

Query:
PASTE QUERY

Specification extract:
PASTE OR UPLOAD

Rules.
1. Answer each question in the query separately, in the order asked.
2. For each answer, cite the specification section and quote the words
   you relied on.
3. Where the extract does not answer a question, write "Not covered by
   the extract provided" and say what document would. Do not answer from
   general engineering practice.
4. Flag any place where the query assumes something the specification
   contradicts.
5. Keep the tone factual. No commitments on cost, schedule or acceptance.

End with a short list: points needing an engineer's decision.
```

## Before you run it

- Give the exact revision of the specification in your extract. A reply against the wrong revision is worse than no reply.

## What you get

A draft reply with every answer traced to a section, and the gaps listed rather than filled.

## Boundaries

It does not approve deviations or change the specification. An engineer signs the reply.
