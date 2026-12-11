---
name: flow-write-step-review
surface: flows
category: flow-review
summary: List every step in an existing flow that sends, creates, updates or deletes, who approves it, and what a test run would really do.
use_when: Use before you run, share or schedule a flow you did not build, or one that has grown since you last read it.
inputs:
  - The flow, open in chat, or its exported definition uploaded
writes: none
outputs: A table of write steps with target, data passed, approval, and what a test run would change.
---

# Review a flow for steps that write

## Prompt

```text
Review this flow before I run it or give anyone else access to it.

1. List every step in order, with the connector or resource it uses.
2. Mark each step as read or write. A write step changes something
   outside the flow: a message, a record, a file, a person's work or a
   payment.
3. For each write step: what system it changes, what data it passes,
   whether an approval is required before it runs, and who approves.
4. What a test run would actually change in each connected system.
5. Data that leaves the organisation, and where it goes.
6. Steps that depend on the permissions of whoever runs the flow.

Do not run the flow or any step of it. Read the definition only.
```

## Before you run it

- Ask this in chat with the flow selected, or upload the exported definition. Do not press Run to find out.

## What you get

A clear list of what the flow would change, before it changes anything.

## Boundaries

It reads the definition as given. Connector actions can do more than their names suggest, so check the action itself for anything that matters.
