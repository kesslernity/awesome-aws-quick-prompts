---
name: customer-feedback-synthesis
surface: research
category: customers
summary: Group feedback from uploaded files or a space into themes, with counts, quotes and the customers each theme came from.
use_when: Use after a survey, a round of interviews, or a quarter of support tickets.
inputs:
  - Feedback files uploaded, or a space that holds them
  - The question you want answered
writes: none
outputs: Themes with counts, representative quotes, segments affected, and what the feedback does not tell you.
---

# Customer feedback synthesis

## Prompt

```text
Research objective: what does our customer feedback say about QUESTION?

Use only the files and spaces I selected. Do not use web search for this
one.

1. Group the feedback into themes. For each theme: a one line
   description, how many separate items mention it, two or three short
   quotes with their source file.
2. Which customer segments raise each theme, where the data shows it.
3. Themes that are rising or falling if the data has dates.
4. Contradictions: where customers say opposite things.
5. What the feedback cannot tell us, and what we would need to ask.

Count items, not words. Do not merge themes to make the list shorter.
```

## Before you run it

- Switch web search off in the materials step. Public reviews mixed with your own feedback make the counts meaningless.
- If you have more than 20 files, put them in a space first.

## What you get

Themes you can count and quote, traced back to the source files.

## Boundaries

It reads what you give it. Feedback from people who chose to respond is not the whole customer base.
