---
name: policy-answer-with-citation
surface: spaces
category: knowledge
summary: Answer a policy question from the attached space only, quoting the clause, and say plainly when the space does not cover it.
use_when: Use when someone asks what the policy says and the answer has to be the policy, not a paraphrase.
inputs:
  - The policy space, attached
  - The question
writes: none
outputs: The answer, the quoted clause with document and section, and any conflicting clause.
---

# Policy answer with the clause quoted

## Prompt

```text
Answer this question using only the attached space:
QUESTION.

Format:
1. The answer in one or two sentences.
2. The exact clause you relied on, quoted, with document name, section
   and version or date.
3. Any other clause that qualifies or conflicts with it, quoted.
4. If the space does not answer the question, say "Not covered in this
   space" and stop. Do not answer from general knowledge.

Do not interpret beyond the text. If the wording is ambiguous, say so
and quote it.
```

## Before you run it

- Ask one question per prompt. Two questions get one blended answer.

## What you get

An answer someone can check in seconds, with the source clause in front of them.

## Boundaries

It quotes; it does not grant exceptions or interpret intent. The policy owner does that.
