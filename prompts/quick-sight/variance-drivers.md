---
name: variance-drivers
surface: quick-sight
category: analytics
summary: Split the gap between actual and plan, or between two periods, into its drivers by dimension, largest first.
use_when: Use when a number missed plan and you need to know where, before you know why.
inputs:
  - The dataset or dashboard
  - The measure and the two values to compare
writes: none
outputs: A driver table that adds up to the total variance, with a check that it does.
---

# Break down a variance

## Prompt

```text
Break down the variance in MEASURE between ACTUAL OR PERIOD A and PLAN OR
PERIOD B.

1. Total variance, in units and percent.
2. Split it by DIMENSION 1, then by DIMENSION 2. For each, list the
   members that explain most of the gap, largest first.
3. Check that the parts add up to the total. Show the check.
4. Separate volume effects from price or rate effects if the data
   allows it, and say if it does not.
5. Flag members with too little data to trust.

Show filters and calculations. Do not explain causes the data cannot
show.
```

## Before you run it

- Pick dimensions people can act on. A breakdown by a field nobody owns explains nothing.

## What you get

Where the variance sits, with arithmetic that reconciles.

## Boundaries

It finds where, not why. The why needs the people who run those parts of the business.
