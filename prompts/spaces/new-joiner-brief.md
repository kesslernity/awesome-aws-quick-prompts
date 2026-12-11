---
name: new-joiner-brief
surface: spaces
category: onboarding
summary: Write a first week brief for someone joining a team, drawn only from that team's space.
use_when: Use when someone joins a project or team and the space holds the documents they need.
inputs:
  - The team space, attached
  - The new joiner's role
writes: none
outputs: "A brief: what the team does, key documents to read first, current priorities, terms, and who owns what as written."
---

# New joiner brief from a team space

## Prompt

```text
Using only the attached space, write a first week brief for a new ROLE.

Sections:
1. What this team or project does, in five sentences.
2. The ten documents to read first, in order, with one line on why.
3. Current priorities and deadlines, with the document each comes from
   and its date.
4. A glossary of terms and acronyms the space uses, defined from the
   space where possible.
5. Who owns what, only where a document names it.
6. Questions the brief cannot answer from the space, to ask on day one.

Mark anything older than six months as possibly out of date.
```

## Before you run it

- Check the space does not hold documents the new joiner should not see. The brief will draw on everything attached.

## What you get

A reading order and context pack that saves the first week of asking around.

## Boundaries

It reflects the space, not the team's unwritten knowledge. The day one questions are the honest part.
