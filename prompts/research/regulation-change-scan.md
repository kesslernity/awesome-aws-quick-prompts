---
name: regulation-change-scan
surface: research
category: regulatory
summary: Find regulatory changes in a jurisdiction and sector over a period, with effective dates and who they apply to.
use_when: Use for a quarterly compliance check, or before entering a new country or sector.
inputs:
  - Jurisdiction
  - Sector or activity
  - Period to cover
writes: none
outputs: A dated table of changes with source, effective date, who is in scope, and what action each implies.
---

# Regulation change scan

## Prompt

```text
Research objective: identify regulatory changes affecting SECTOR OR
ACTIVITY in JURISDICTION between START DATE and END DATE.

For each change:
- Title and issuing body.
- Status: proposed, adopted, in force. Give the date of each stage.
- Effective date and any transition period.
- Who is in scope, in the regulator's own words.
- What it requires, in plain words.
- Link to the official text.

Then:
1. A timeline of effective dates in the next eighteen months.
2. Changes still at consultation stage, with the consultation close date.
3. Anything you found only in secondary sources, kept separate and
   marked unverified.

Use official gazettes, regulators and legislatures first. Do not give a
legal interpretation of scope; quote the text.
```

## Before you run it

- Add the regulator's and gazette's domains as preferred websites. Secondary summaries often get effective dates wrong.

## What you get

A dated list you can hand to compliance as a starting point, with every item linked to the official text.

## Boundaries

It finds and summarises; it does not decide whether a rule applies to you. That is legal's call.
