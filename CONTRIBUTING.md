# Contributing

Short version: **a prompt here has to be honest about where it runs and what it changes.** The library makes two claims: every prompt is filed under the surface it is written for, and none of them writes anything unless its front matter says so. A contribution keeps both true or it does not land.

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
