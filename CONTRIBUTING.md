# Contributing

Short version: **a prompt here has to be honest about where it runs and what it changes.** The library makes two claims: every prompt is filed under the surface it is written for, and none of them writes anything unless its front matter says so. A contribution keeps both true or it does not land.

## Pick the surface first

Product behaviour here was read from the AWS Quick user guide on 11 December 2026.

The same words do different work depending on where you type them. A prompt that says "use only the attached space" means nothing in a chat with no space attached, and a flow prompt typed into Research gets you a report about flows.

| Surface | What it reads | Use it when |
|---|---|---|
| **Chat** | What you paste or upload, and the knowledge mode you pick: General knowledge, All data and apps, or Specific data and apps | You have the material in hand and want it read, rewritten or reasoned over |
| **Research** | The materials you select: web search, up to 20 uploaded files, Quick assets (at most 2 spaces, 2 dashboards, 2 topics), integrations, third party data | You need a cited report from several sources, and can wait for it |
| **Spaces** | Only the attached space. Quick says so when the answer is not there, rather than looking elsewhere | The answer must come from your team's documents and nowhere else |
| **Quick Sight** | A dashboard, a dataset or a topic, with an Explanation showing filters, assumptions and SQL | The question is about numbers in your data |
| **Flows** | Whatever the steps you describe read or do. A test run takes real actions | You ask the same thing every week and want it repeatable |

## Why every prompt is read only

Every prompt here reads and returns text to you. None asks Quick to send, post, create, update, delete or pay, and the checker fails any prompt that does unless its front matter says what it writes and it has a section explaining it. Today that number is zero.

Flows need this most. AWS documents that a test run takes real actions, so a flow with a send step sends when you test it. The four flow prompts here describe flows that only read, and each one asks Quick to list the steps before it builds anything. Add a write step yourself once you trust the output, and put an approval on it.

## How a prompt file is laid out

Each prompt is one Markdown file under `prompts/<surface>/`. The front matter says what it needs and what it writes; the body has the prompt, what to set up before you run it, what you get back, and where it stops.

```yaml
name: policy-answer-with-citation
surface: spaces
category: knowledge
summary: One line on what it does.
use_when: One line on when to reach for it.
inputs:
  - What you need to have ready
writes: none
outputs: What comes back.
```

## Checking

```bash
python3 tools/check.py --check
```

It checks the front matter, the section order, the read only rule, the flow rules, that no file holds an en or em dash, and that the counts and list above match the files. Standard library only.

## Where the library is going

See [docs/OUTLINE.md](docs/OUTLINE.md).

## The loop

```bash
python3 tools/check.py           # updates the README counts and list, then checks
python3 tools/selftest.py        # proves each rule fires on a broken file
python3 tools/check.py --check   # what CI runs
```

Standard library only, any `python3`.

## Adding a prompt

1. **Pick the surface honestly.** If it needs a space attached, it is Spaces. If it needs numbers from a dashboard or dataset, it is Quick Sight. If it needs several sources and a cited report, it is Research. If it describes steps to repeat, it is Flows. If it works on what you paste or upload, it is Chat.
2. **Write the file** in the shape of any file in `prompts/`. Put the words the user replaces in CAPITALS.
3. **Run it in AWS Quick**, on the surface it claims, against real material.
4. **Write "Before you run it" from what went wrong the first time.**
5. **Write Boundaries last, and make it true.**
6. Run the loop, then commit.

## The read only rule

A prompt whose `writes` is `none` may not ask Quick to send, post, create, update, delete, assign, share, schedule or pay. The checker reads each line of the prompt: a line with one of those verbs must also say not, no or never. "Do not send email" passes; "send the summary to the team" fails.

If your prompt really does write, do not reword it until the verb disappears. Fill in `writes` with what it changes, and add a `## What it writes` section that says what, where, and who approves it.

A flows prompt must say the flow only reads, and must ask Quick to list the steps before it builds. AWS documents that a test run takes real actions.

## Changing a rule

Rules live in `tools/check.py`. If you add or change one, add a broken case to `tools/selftest.py` in the same commit, and a negative control if the rule looks for a word.

## House rules

- No en dashes or em dashes anywhere. The checker fails on them.
- Plain words. Name the product feature as AWS names it.
- Quote AWS's documentation with the date you read it, not from memory.
