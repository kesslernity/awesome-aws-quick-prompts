---
name: metric-definition-check
surface: quick-sight
category: analytics
summary: Make Quick show how a metric is computed, which filters and assumptions it uses, and where it could mislead.
use_when: Use when two reports disagree, or before you quote a metric to someone senior.
inputs:
  - The dataset or topic, selected
  - The metric name
writes: none
outputs: The calculation in words and as a formula, filters, assumptions, the SQL for datasets, and pitfalls.
---

# How is this metric actually calculated

## Prompt

```text
For the metric METRIC NAME in this data:

1. State how it is calculated, in words and as a formula.
2. List the fields, filters and date logic used.
3. List any assumptions the model made to answer, for example how it
   treated nulls, returns or currency.
4. Show the generated SQL if this is a dataset.
5. Give the value for PERIOD.
6. Name two ways this metric could be misread, and how to word it to
   avoid that.

If the data has more than one field that could be this metric, list
them and ask which one I mean rather than picking.
```

## Before you run it

- Open the Explanation panel on the answer and compare it with what the chat says. The panel is the record.

## What you get

A metric you can defend, with its definition written down.

## Boundaries

It explains the calculation Quick used, which may differ from the one in your finance system.
