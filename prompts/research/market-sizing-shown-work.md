---
name: market-sizing-shown-work
surface: research
category: market
summary: Estimate a market's size two ways, top down and bottom up, with every input sourced and a range rather than one number.
use_when: Use when someone asks how big the opportunity is and a single headline number would not survive a question.
inputs:
  - Market definition
  - Region and year
writes: none
outputs: Two estimates with their inputs and sources, a reconciled range, and the inputs that move the answer most.
---

# Market sizing with the working shown

## Prompt

```text
Research objective: estimate the size of MARKET DEFINITION in REGION for
YEAR.

1. Top down. Start from published market reports or official statistics.
   Show each step and its source.
2. Bottom up. Number of buyers times adoption times spend. Source each
   input, or mark it as an assumption and say why it is reasonable.
3. Compare the two. Explain the gap.
4. Give a range, not a point. Say which inputs move the answer most.
5. List the published market size figures you found, with publisher,
   date and definition used, and note where definitions differ from mine.

Do not quote a figure without its definition and year.
```

## Before you run it

- Write the market definition tightly. Most sizing disagreements are definition disagreements.

## What you get

A range you can defend, with the inputs laid out so someone can challenge any one of them.

## Boundaries

Published reports often measure different things. The report should show that rather than average them.
