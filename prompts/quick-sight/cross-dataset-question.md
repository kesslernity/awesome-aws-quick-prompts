---
name: cross-dataset-question
surface: quick-sight
category: analytics
summary: Ask one business question across several datasets in a topic and make Quick show the joins it used.
use_when: Use when the answer needs data from two or more tables, such as orders and returns, or hours and cost.
inputs:
  - A multi dataset topic, selected
  - The question
writes: none
outputs: The answer, the datasets and joins used, the SQL, and any rows dropped by the join.
---

# Ask across datasets in a topic

## Prompt

```text
Using this topic, answer: QUESTION.

Then show:
1. Which datasets you used and why.
2. The joins, with join type and keys.
3. The generated SQL.
4. How many rows matched and how many were dropped by the join, if you
   can tell.
5. Any assumption about how the datasets relate that is not defined in
   the topic.

If the topic does not define a relationship you need, say so instead of
guessing one.
```

## Before you run it

- This needs a new style multi dataset topic. Legacy topics query one dataset only.

## What you get

A cross dataset answer you can check, with the joins in the open.

## Boundaries

Join logic is the usual place answers go wrong. Read the SQL before you repeat the number.
