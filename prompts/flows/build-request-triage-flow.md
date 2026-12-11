---
name: build-request-triage-flow
surface: flows
category: flow-building
summary: Describe a flow that classifies an incoming request, suggests where it should go, and drafts a reply as text for a person to send.
use_when: Use when a shared inbox or channel gets the same kinds of request and someone sorts them by hand.
inputs:
  - Your request categories
  - The space with your service descriptions or policies
writes: none
outputs: A flow that outputs a category, a suggested owner, missing information, and a draft reply as text.
---

# Build a request triage flow that drafts, not sends

## Prompt

```text
Build a flow called "Triage: TEAM NAME requests".

Input: the request text, pasted.

Steps:
1. Classify the request into one of: CATEGORY 1, CATEGORY 2, CATEGORY 3,
   or "other". Give the reason in one line.
2. Using the space SPACE NAME, find the policy or service description
   that applies, and quote it.
3. List information the request is missing that we would need.
4. Suggest the owner, only from the categories' owners as listed here:
   OWNER PER CATEGORY.
5. Draft a reply to the requester as text in the output.

Constraints:
- The flow only reads. It does not send the reply, create a ticket,
  assign anyone or update any system. Every result is output for a
  person to act on.
- If the request fits no category, output "other" and say why.

List the steps and the resources each uses before you build it.
```

## Before you run it

- Keep the owner list in the prompt, not inferred. A flow that guesses owners sends work to the wrong people.

## What you get

Consistent first sorting and a ready draft, with a person still pressing send.

## Boundaries

The draft reply is a draft. Whoever sends it owns its content.
