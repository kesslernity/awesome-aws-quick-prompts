---
name: build-weekly-digest-flow
surface: flows
category: flow-building
summary: Describe to Quick a flow that reads a space and a dashboard and returns a digest as its output, with no step that sends or posts.
use_when: Use when you rewrite the same weekly summary by hand and want it as a repeatable flow.
inputs:
  - The space and dashboard to read
  - What the digest should contain
writes: none
outputs: A flow definition that takes no inputs beyond the week, reads two sources and outputs a digest for you to review.
---

# Build a weekly digest flow that only reads

## Prompt

```text
Build a flow called "Weekly digest: TEAM OR PROJECT".

Input: the week ending date.

Steps:
1. Read the space SPACE NAME for documents added or changed that week.
   List each with its title and one line on what changed.
2. Read the dashboard DASHBOARD NAME and report the main measures for
   that week against the week before.
3. Combine both into a digest: five headline points, then the document
   list, then the numbers table.

Constraints:
- The flow only reads. It must not send email, post messages, create or
  update records, or call any connector action that writes.
- The output is the digest, shown to me in the flow result.
- If a source is unavailable, the output says which one and continues
  with the other.

Before you build it, list every step and the connector or resource each
one uses, so I can confirm none of them writes.
```

## Before you run it

- Read the step list Quick shows you before you run it. A test run takes real actions, so any write step would really happen.
- Add a send step yourself later, once you trust the output, and put an approval on it.

## What you get

A flow that saves the weekly rewrite and cannot surprise anyone, because it has nothing that writes.

## Boundaries

It reads only the space and dashboard you name. Check what those sources hold before you give anyone else access to the flow.
