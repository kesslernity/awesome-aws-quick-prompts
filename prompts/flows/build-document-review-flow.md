---
name: build-document-review-flow
surface: flows
category: flow-building
summary: Describe a flow that takes an uploaded document and a checklist and returns a review table, without changing the document.
use_when: Use when the same kind of document is reviewed against the same checklist again and again.
inputs:
  - The document type
  - The checklist, pasted into the flow
writes: none
outputs: "A flow that outputs a table: checklist item, pass, fail or not found, quote, and comment."
---

# Build a document review flow against a checklist

## Prompt

```text
Build a flow called "Review: DOCUMENT TYPE".

Inputs: one uploaded document.

Steps:
1. Read the document.
2. Check it against this checklist:
   PASTE CHECKLIST, ONE ITEM PER LINE
3. Output a table: checklist item, result (pass, fail, not found),
   the quote from the document that supports the result with page or
   section, and a one line comment.
4. Below the table, list anything in the document that the checklist
   does not cover but a reviewer would want to see.

Constraints:
- The flow only reads the uploaded document. It does not save, edit,
  rename, move or share it, and it calls no connector that writes.
- Results must quote the document. A result without a quote is "not
  found".

Show me the step list before you build it.
```

## Before you run it

- Test it on a document you have already reviewed by hand, and compare.

## What you get

A repeatable first pass review that shows its evidence on every line.

## Boundaries

It is a first pass. The reviewer still signs, and the checklist is only as good as you wrote it.
