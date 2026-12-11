---
name: meeting-transcript-actions
surface: chat
category: meetings
summary: Pull decisions, actions, owners and open questions from an uploaded transcript without inventing owners or dates.
use_when: Use right after a meeting when you have the transcript file and need the follow up list.
inputs:
  - Transcript uploaded as .vtt, .docx or .txt
  - Meeting purpose in one line
writes: none
outputs: Decisions, actions with owner and date as said, and open questions, each with a timestamp or quote.
---

# Actions from a meeting transcript

## Prompt

```text
Read the uploaded meeting transcript. Purpose of the meeting: PURPOSE.

List:
1. Decisions made. One line each, with the timestamp or a short quote.
2. Actions. Table: action, owner, due date, timestamp. Use an owner or
   date only if someone said it. Otherwise write "no owner named" or
   "no date named".
3. Open questions nobody answered.
4. Things that sounded agreed but were not confirmed, with the quote.

Do not merge two actions into one. Do not assign owners from job titles.
Keep names exactly as they appear in the transcript.
```

## Before you run it

- Upload the transcript file rather than pasting it. Quick accepts .vtt directly.

## What you get

A follow up list where every line can be traced back to the moment it was said.

## Boundaries

It reads the transcript only. Sending the list or creating tasks is yours to do.
