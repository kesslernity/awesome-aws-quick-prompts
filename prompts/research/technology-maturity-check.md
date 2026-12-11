---
name: technology-maturity-check
surface: research
category: technology
summary: Separate what a technology has done in real deployments from what is announced or piloted, with dated evidence.
use_when: Use before you put a technology in a bid, a roadmap or an investment case.
inputs:
  - The technology
  - The use you have in mind
writes: none
outputs: A table of deployments by stage, cost and performance evidence, known failures, and an honest maturity call.
---

# Technology maturity check

## Prompt

```text
Research objective: how mature is TECHNOLOGY for USE CASE?

1. List known deployments, as a table: project, owner, location, scale,
   stage (announced, pilot, demonstration, commercial operation), date of
   the latest stage, source.
2. Performance actually reported from operating projects, kept apart
   from design or target figures.
3. Cost evidence, with year and currency, and what the figure includes.
4. Projects cancelled, delayed or underperforming, and the stated reason.
5. Main suppliers and how many projects each has in operation.
6. A maturity call in plain words, and what evidence would change it.

Count only operating projects as proof of operation. Mark press releases
about future projects as announcements.
```

## Before you run it

- Add industry bodies and regulators as preferred websites. Vendor news pages will dominate otherwise.

## What you get

A clear line between what runs today and what is promised, with dates.

## Boundaries

Operating data is often private. The report should say when a performance claim has only one source.
