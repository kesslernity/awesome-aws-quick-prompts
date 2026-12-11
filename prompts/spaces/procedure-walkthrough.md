---
name: procedure-walkthrough
surface: spaces
category: operations
summary: List the steps, prerequisites, approvals, records and hold points a documented procedure requires, from the space.
use_when: Use before you carry out a procedure you do not do often, or to check a procedure is complete.
inputs:
  - The space holding the procedure, attached
  - The procedure name or number
writes: none
outputs: A step list with prerequisites, approvals, hold points and records, each referenced to the procedure section.
---

# Walk through a procedure before you start

## Prompt

```text
Using only the attached space, walk me through PROCEDURE NAME OR NUMBER.

1. Which document and revision you are using.
2. Prerequisites before step one: permits, training, equipment, records.
3. The steps in order, one line each, with section reference.
4. Every approval or hold point: who approves, at which step.
5. Records to keep and where the procedure says to keep them.
6. Steps that refer to another document, with that document's name, and
   whether it is in the space.
7. Anything unclear or missing in the procedure.

Do not add steps from general practice. If the procedure is silent, say
so.
```

## Before you run it

- Name the revision if the space holds more than one.

## What you get

A checklist view of the procedure, with every approval and hold point visible.

## Boundaries

This summarises the procedure; it does not replace it. Work from the controlled copy.
