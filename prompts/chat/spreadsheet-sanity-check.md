---
name: spreadsheet-sanity-check
surface: chat
category: data
summary: Check an uploaded spreadsheet for totals that do not add up, odd values, duplicates and gaps before you share it.
use_when: Use before you send a spreadsheet that someone will make a decision from.
inputs:
  - The spreadsheet, uploaded as .xlsx or .csv
  - What the sheet is meant to show
writes: none
outputs: A list of issues with sheet, row and column, ranked by how much each would mislead a reader.
---

# Sanity check an uploaded spreadsheet

## Prompt

```text
Check the uploaded spreadsheet before it goes to anyone. It is meant to
show:
PURPOSE.

Look for:
1. Totals or subtotals that do not equal the sum of their parts.
2. Values far outside the range of their column, with the row.
3. Duplicate rows or IDs.
4. Blank cells in columns that otherwise always have a value.
5. Units or currencies that change within a column.
6. Dates out of order or in the future where that makes no sense.
7. Labels that do not match the numbers beside them.

For each issue give sheet, row, column, what you found and why it
matters. Rank by how badly it would mislead a reader. Do not fix
anything; list it.
```

## Before you run it

- Spreadsheets are limited to 10 MB in chat. For anything bigger, load it as a Quick Sight dataset instead.

## What you get

A ranked list of what to fix before the sheet leaves your hands.

## Boundaries

It reads the values Quick extracts from the file. It cannot see formulas the way Excel does, so treat formula findings as leads.
