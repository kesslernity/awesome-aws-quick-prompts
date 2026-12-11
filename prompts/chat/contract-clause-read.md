---
name: contract-clause-read
surface: chat
category: documents
summary: Explain an uploaded contract in plain words and list every obligation, date and money term, with the clause it comes from.
use_when: Use when you need to know what a contract commits you to before a call with legal or the other party.
inputs:
  - The contract, uploaded as PDF or Word
  - Which side you are on
writes: none
outputs: A table of obligations, deadlines and payment terms, each tied to its clause number, plus the clauses that need a lawyer.
---

# Read a contract clause by clause

## Prompt

```text
Read the uploaded contract. We are the PARTY NAME side.

Give me:
1. A five line summary of what this contract is for.
2. A table of our obligations: clause number, what we must do, by when,
   what happens if we don't.
3. A table of the other party's obligations, same columns.
4. Every money term: amounts, payment dates, caps, penalties, interest,
   with the clause number.
5. Every date or notice period, with the clause number.
6. Clauses a lawyer should read before signing, and why, in one line each.

Quote the clause number for every line. If something is unclear or the
document contradicts itself, say so and quote both places. Do not give a
legal opinion and do not say whether a term is acceptable.
```

## Before you run it

- Upload the signed or latest version only. Two versions in one chat get mixed up.
- Name your side, or obligations come back from the wrong point of view.

## What you get

A clause referenced list you can check line by line against the document.

## Boundaries

This is a reading aid, not legal advice. It does not know your other contracts or the law that applies.
