---
name: lessons-learned-digest
surface: spaces
category: projects
summary: Pull recurring lessons from project close out reports in a space, with how often each appears and on which projects.
use_when: Use at the start of a new project or a bid, to read what past projects already learned.
inputs:
  - A space holding close out or lessons learned reports
  - The new project's type
writes: none
outputs: Recurring lessons ranked by frequency, with the projects they came from and the action each suggests.
---

# Lessons learned digest from close out reports

## Prompt

```text
Using only the attached space, build a lessons learned digest for a new
PROJECT TYPE project.

1. Lessons that appear in more than one report, grouped by theme. For
   each: the lesson in one line, how many reports mention it, which
   projects, one short quote.
2. Lessons that appear once but describe a costly failure, with the
   quote.
3. Lessons that contradict each other across projects.
4. For the top ten, the action a new project could take in its first
   month.

Keep project names as written. Do not generalise a lesson beyond what
the report says.
```

## Before you run it

- Close out reports vary in quality. Lessons from one detailed report can outweigh ten thin ones, so read the quotes.

## What you get

The lessons a new project should not have to learn again, with their evidence.

## Boundaries

Reports record what people chose to write down. Missing lessons are not proof nothing went wrong.
