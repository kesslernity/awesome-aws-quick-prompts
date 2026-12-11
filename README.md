# Awesome AWS Quick Prompts

**<!-- n-prompts:start -->30<!-- n-prompts:end --> prompts for AWS Quick, filed by where you run them: <!-- n-chat:start -->8<!-- n-chat:end --> for Chat, <!-- n-research:start -->6<!-- n-research:end --> for Research, <!-- n-spaces:start -->6<!-- n-spaces:end --> for Spaces, <!-- n-quick-sight:start -->6<!-- n-quick-sight:end --> for Quick Sight and <!-- n-flows:start -->4<!-- n-flows:end --> that build a flow. <!-- n-writes:start -->0<!-- n-writes:end --> of them write anything.**

Pick the surface, copy the prompt, replace the words in CAPITALS, run it.

[![Licence: CC BY-SA 4.0](https://img.shields.io/badge/License-CC%20BY--SA%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-sa/4.0/)
[![Checked by](https://img.shields.io/badge/checked%20by-tools%2Fcheck.py-green)](tools/check.py)

Not affiliated with, or endorsed by, Amazon Web Services. Product behaviour below was read from the AWS Quick user guide on 11 December 2026 and is named as behaviour of a product that moves. The rules the checker enforces are mine.

<!-- DRAFT NOTE: first screen offer and newsletter links go here, in the same style as the Copilot and Mistral prompt repos. -->

**Same idea on other platforms:** [601 prompts for Microsoft 365 Copilot](https://github.com/kesslernity/awesome-microsoft-copilot-prompts) and [49 prompts for Mistral Vibe](https://github.com/kesslernity/awesome-mistral-vibe-prompts).

**For AWS Quick, also:** [skills](https://github.com/kesslernity/awesome-aws-quick-skills) you can import, and [agents](https://github.com/kesslernity/awesome-aws-quick-agents) you can paste.

---

## Pick the surface first

The same words do different work depending on where you type them. A prompt that says "use only the attached space" means nothing in a chat with no space attached, and a flow prompt typed into Research gets you a report about flows.

| Surface | What it reads | Use it when |
|---|---|---|
| **Chat** | What you paste or upload, and the knowledge mode you pick: General knowledge, All data and apps, or Specific data and apps | You have the material in hand and want it read, rewritten or reasoned over |
| **Research** | The materials you select: web search, up to 20 uploaded files, Quick assets (at most 2 spaces, 2 dashboards, 2 topics), integrations, third party data | You need a cited report from several sources, and can wait for it |
| **Spaces** | Only the attached space. Quick says so when the answer is not there, rather than looking elsewhere | The answer must come from your team's documents and nowhere else |
| **Quick Sight** | A dashboard, a dataset or a topic, with an Explanation showing filters, assumptions and SQL | The question is about numbers in your data |
| **Flows** | Whatever the steps you describe read or do. A test run takes real actions | You ask the same thing every week and want it repeatable |

## The read only rule

Every prompt here reads and returns text to you. None asks Quick to send, post, create, update, delete or pay, and the checker fails any prompt that does unless its front matter says what it writes and it has a section explaining it. Today that number is zero.

Flows need this most. AWS documents that a test run takes real actions, so a flow with a send step sends when you test it. The four flow prompts here describe flows that only read, and each one asks Quick to list the steps before it builds anything. Add a write step yourself once you trust the output, and put an approval on it.

## The prompts

<!-- list:start -->
### Chat (8)

- [Audit the assumptions in a plan](prompts/chat/assumption-audit.md): List what a plan quietly assumes, how sure we are of each, and which one would hurt most if wrong.
- [Read a contract clause by clause](prompts/chat/contract-clause-read.md): Explain an uploaded contract in plain words and list every obligation, date and money term, with the clause it comes from.
- [Decision memo from rough notes](prompts/chat/decision-memo-from-notes.md): Turn pasted notes into a one page decision memo with the choice, the options and what would change the answer.
- [Rewrite for an executive reader](prompts/chat/executive-rewrite.md): Cut a long update to 150 words that lead with the ask, keeping every number and date exactly.
- [Actions from a meeting transcript](prompts/chat/meeting-transcript-actions.md): Pull decisions, actions, owners and open questions from an uploaded transcript without inventing owners or dates.
- [Options table for a choice](prompts/chat/options-table.md): Lay out two to five options side by side on the criteria that matter, and say which criterion decides it.
- [Sanity check an uploaded spreadsheet](prompts/chat/spreadsheet-sanity-check.md): Check an uploaded spreadsheet for totals that do not add up, odd values, duplicates and gaps before you share it.
- [Reply to a technical query against the spec](prompts/chat/technical-query-reply.md): Draft a reply to a technical query using only the specification extract you paste, and flag what the spec does not cover.

### Research (6)

- [Competitor landscape brief](prompts/research/competitor-landscape.md): A cited brief on who competes in a market, how each positions itself, and what changed in the last twelve months.
- [Customer feedback synthesis](prompts/research/customer-feedback-synthesis.md): Group feedback from uploaded files or a space into themes, with counts, quotes and the customers each theme came from.
- [Market sizing with the working shown](prompts/research/market-sizing-shown-work.md): Estimate a market's size two ways, top down and bottom up, with every input sourced and a range rather than one number.
- [Regulation change scan](prompts/research/regulation-change-scan.md): Find regulatory changes in a jurisdiction and sector over a period, with effective dates and who they apply to.
- [Technology maturity check](prompts/research/technology-maturity-check.md): Separate what a technology has done in real deployments from what is announced or piloted, with dated evidence.
- [Vendor shortlist due diligence](prompts/research/vendor-due-diligence.md): Compare shortlisted vendors on public evidence: financial health, incidents, certifications, customers and support terms.

### Spaces (6)

- [Find where documents disagree](prompts/spaces/contradiction-finder.md): Find places where documents in a space give different values, rules or dates for the same thing.
- [Lessons learned digest from close out reports](prompts/spaces/lessons-learned-digest.md): Pull recurring lessons from project close out reports in a space, with how often each appears and on which projects.
- [New joiner brief from a team space](prompts/spaces/new-joiner-brief.md): Write a first week brief for someone joining a team, drawn only from that team's space.
- [Policy answer with the clause quoted](prompts/spaces/policy-answer-with-citation.md): Answer a policy question from the attached space only, quoting the clause, and say plainly when the space does not cover it.
- [Walk through a procedure before you start](prompts/spaces/procedure-walkthrough.md): List the steps, prerequisites, approvals, records and hold points a documented procedure requires, from the space.
- [What is in this space, and what is missing](prompts/spaces/space-coverage-map.md): Map what a space covers, what looks out of date, and which questions it cannot answer.

### Quick Sight (6)

- [Ask across datasets in a topic](prompts/quick-sight/cross-dataset-question.md): Ask one business question across several datasets in a topic and make Quick show the joins it used.
- [What changed on this dashboard](prompts/quick-sight/dashboard-what-changed.md): Compare the latest period with the one before on a dashboard and explain the biggest moves, with the explanation shown.
- [Five numbers for a leadership update](prompts/quick-sight/five-numbers-for-the-board.md): Pick the five numbers that matter most for a review, each with its source sheet, filters and comparison.
- [How is this metric actually calculated](prompts/quick-sight/metric-definition-check.md): Make Quick show how a metric is computed, which filters and assumptions it uses, and where it could mislead.
- [Outlier scan on a dataset](prompts/quick-sight/outlier-scan.md): Find rows and groups in a dataset that sit far outside their normal range, and separate likely errors from real events.
- [Break down a variance](prompts/quick-sight/variance-drivers.md): Split the gap between actual and plan, or between two periods, into its drivers by dimension, largest first.

### Flows (4)

- [Build a document review flow against a checklist](prompts/flows/build-document-review-flow.md): Describe a flow that takes an uploaded document and a checklist and returns a review table, without changing the document.
- [Build a request triage flow that drafts, not sends](prompts/flows/build-request-triage-flow.md): Describe a flow that classifies an incoming request, suggests where it should go, and drafts a reply as text for a person to send.
- [Build a weekly digest flow that only reads](prompts/flows/build-weekly-digest-flow.md): Describe to Quick a flow that reads a space and a dashboard and returns a digest as its output, with no step that sends or posts.
- [Review a flow for steps that write](prompts/flows/flow-write-step-review.md): List every step in an existing flow that sends, creates, updates or deletes, who approves it, and what a test run would really do.
<!-- list:end -->

Where the library goes next, and what is not planned: [docs/OUTLINE.md](docs/OUTLINE.md).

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

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Prompts that read are welcome on any surface. A prompt that writes needs its `writes` field filled in and a "What it writes" section, and it will be read more slowly.

## Licence

[CC BY-SA 4.0](LICENSE). Copyright (c) 2026 Mathieu Kessler.
