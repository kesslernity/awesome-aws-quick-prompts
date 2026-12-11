---
name: dashboard-what-changed
surface: quick-sight
category: analytics
summary: Compare the latest period with the one before on a dashboard and explain the biggest moves, with the explanation shown.
use_when: Use before a weekly or monthly review, when you need the story behind the numbers.
inputs:
  - The dashboard, open or selected as data
  - The two periods
writes: none
outputs: The five biggest changes with size, direction and likely driver, each with its explanation.
---

# What changed on this dashboard

## Prompt

```text
Using this dashboard, compare PERIOD with PREVIOUS PERIOD.

1. The five largest changes in the main measures, as a table: measure,
   previous, latest, change, change in percent.
2. For each, the dimension that contributes most to the change, for
   example region, product or customer segment.
3. Any change that looks like a data issue rather than a real move,
   such as a missing day or a new category.
4. One sentence per change that I could say in a meeting.

Show the filters and calculation you used for each number. If the
dashboard does not hold the previous period, say so.
```

## Before you run it

- Open the dashboard first so the chat scopes to it, then open the Explanation on each answer before you repeat a number.

## What you get

A short story for the review, with every number traceable to its filters.

## Boundaries

It reads the dashboard's data as filtered. It does not know about events outside the data.
