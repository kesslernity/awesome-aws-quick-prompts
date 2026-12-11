---
name: outlier-scan
surface: quick-sight
category: data-quality
summary: Find rows and groups in a dataset that sit far outside their normal range, and separate likely errors from real events.
use_when: Use when a dataset feeds a dashboard people trust, or before an analysis that averages anything.
inputs:
  - The dataset, selected
  - The measures to check
writes: none
outputs: Outliers by measure and group, with their size, and a call on whether each looks like an error.
---

# Outlier scan on a dataset

## Prompt

```text
Scan this dataset for outliers in MEASURES over PERIOD.

1. For each measure, the rows or groups far outside the usual range.
   Say how you defined usual.
2. Sudden jumps or drops in a time series, with the date.
3. Groups with very few rows that could distort averages.
4. For each outlier, a call: likely data error, likely real event, or
   cannot tell, and why.

Show the SQL for each check. Do not remove or change anything.
```

## Before you run it

- Chat works on SPICE datasets and on Direct Query against a set list of sources. Check yours is supported first.

## What you get

A list of values to verify at the source before anyone builds on them.

## Boundaries

Statistical outliers are not proof of error. Confirm with whoever owns the data.
