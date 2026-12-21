# Awesome AWS Quick Prompts

**<!-- n-prompts:start -->30<!-- n-prompts:end --> ready-to-use prompts for AWS Quick.** Copy one, paste it into Quick, fill in your details, and get a memo, a research brief, an answer from your team's documents or a clear read of your numbers.

> **Rolling AWS Quick out at work?** [The AWS Quick Deployment Kit, $97](https://store.kesslernity.com/l/aws-quick-deployment-kit?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=first_screen_paid): a 90-day plan, the governance checklist and the cost math, paid once.
>
> **Free AI tips for work, every Tuesday:** the [AI at Work](https://newsletter.kesslernity.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=hero) newsletter, a four minute read.
>
> **All four free AWS Quick libraries:** [Skills](https://github.com/kesslernity/awesome-aws-quick-skills) · [Agents](https://github.com/kesslernity/awesome-aws-quick-agents) · **Prompts** (this page) · [Flows](https://github.com/kesslernity/awesome-aws-quick-flows)

None of these prompts sends, posts or changes anything. They read what you point them at and write the answer back to you.

## How to use a prompt

1. **Pick a prompt** from the list below and open it.
2. **Copy the text in the grey box** and paste it into AWS Quick, in the place named in the section heading.
3. **Replace the words in CAPITALS** with your own details, then send.

Each prompt also has a short "Before you run it" note. It takes ten seconds to read and saves a wasted first try.

## The prompts

<!-- list:start -->
### Write, read and think things through (Chat)

- [Audit the assumptions in a plan](prompts/chat/assumption-audit.md): List what a plan quietly assumes, how sure we are of each, and which one would hurt most if wrong.
- [Read a contract clause by clause](prompts/chat/contract-clause-read.md): Explain an uploaded contract in plain words and list every obligation, date and money term, with the clause it comes from.
- [Decision memo from rough notes](prompts/chat/decision-memo-from-notes.md): Turn pasted notes into a one page decision memo with the choice, the options and what would change the answer.
- [Rewrite for an executive reader](prompts/chat/executive-rewrite.md): Cut a long update to 150 words that lead with the ask, keeping every number and date exactly.
- [Actions from a meeting transcript](prompts/chat/meeting-transcript-actions.md): Pull decisions, actions, owners and open questions from an uploaded transcript without inventing owners or dates.
- [Options table for a choice](prompts/chat/options-table.md): Lay out two to five options side by side on the criteria that matter, and say which criterion decides it.
- [Sanity check an uploaded spreadsheet](prompts/chat/spreadsheet-sanity-check.md): Check an uploaded spreadsheet for totals that do not add up, odd values, duplicates and gaps before you share it.
- [Reply to a technical query against the spec](prompts/chat/technical-query-reply.md): Draft a reply to a technical query using only the specification extract you paste, and flag what the spec does not cover.

### Research a topic (Research)

- [Competitor landscape brief](prompts/research/competitor-landscape.md): A cited brief on who competes in a market, how each positions itself, and what changed in the last twelve months.
- [Customer feedback synthesis](prompts/research/customer-feedback-synthesis.md): Group feedback from uploaded files or a space into themes, with counts, quotes and the customers each theme came from.
- [Market sizing with the working shown](prompts/research/market-sizing-shown-work.md): Estimate a market's size two ways, top down and bottom up, with every input sourced and a range rather than one number.
- [Regulation change scan](prompts/research/regulation-change-scan.md): Find regulatory changes in a jurisdiction and sector over a period, with effective dates and who they apply to.
- [Technology maturity check](prompts/research/technology-maturity-check.md): Separate what a technology has done in real deployments from what is announced or piloted, with dated evidence.
- [Vendor shortlist due diligence](prompts/research/vendor-due-diligence.md): Compare shortlisted vendors on public evidence: financial health, incidents, certifications, customers and support terms.

### Get answers from your team's documents (Spaces)

- [Find where documents disagree](prompts/spaces/contradiction-finder.md): Find places where documents in a space give different values, rules or dates for the same thing.
- [Lessons learned digest from close out reports](prompts/spaces/lessons-learned-digest.md): Pull recurring lessons from project close out reports in a space, with how often each appears and on which projects.
- [New joiner brief from a team space](prompts/spaces/new-joiner-brief.md): Write a first week brief for someone joining a team, drawn only from that team's space.
- [Policy answer with the clause quoted](prompts/spaces/policy-answer-with-citation.md): Answer a policy question from the attached space only, quoting the clause, and say plainly when the space does not cover it.
- [Walk through a procedure before you start](prompts/spaces/procedure-walkthrough.md): List the steps, prerequisites, approvals, records and hold points a documented procedure requires, from the space.
- [What is in this space, and what is missing](prompts/spaces/space-coverage-map.md): Map what a space covers, what looks out of date, and which questions it cannot answer.

### Understand your numbers (Quick Sight)

- [Ask across datasets in a topic](prompts/quick-sight/cross-dataset-question.md): Ask one business question across several datasets in a topic and make Quick show the joins it used.
- [What changed on this dashboard](prompts/quick-sight/dashboard-what-changed.md): Compare the latest period with the one before on a dashboard and explain the biggest moves, with the explanation shown.
- [Five numbers for a leadership update](prompts/quick-sight/five-numbers-for-the-board.md): Pick the five numbers that matter most for a review, each with its source sheet, filters and comparison.
- [How is this metric actually calculated](prompts/quick-sight/metric-definition-check.md): Make Quick show how a metric is computed, which filters and assumptions it uses, and where it could mislead.
- [Outlier scan on a dataset](prompts/quick-sight/outlier-scan.md): Find rows and groups in a dataset that sit far outside their normal range, and separate likely errors from real events.
- [Break down a variance](prompts/quick-sight/variance-drivers.md): Split the gap between actual and plan, or between two periods, into its drivers by dimension, largest first.

### Set up something you do every week (Flows)

- [Build a document review flow against a checklist](prompts/flows/build-document-review-flow.md): Describe a flow that takes an uploaded document and a checklist and returns a review table, without changing the document.
- [Build a request triage flow that drafts, not sends](prompts/flows/build-request-triage-flow.md): Describe a flow that classifies an incoming request, suggests where it should go, and drafts a reply as text for a person to send.
- [Build a weekly digest flow that only reads](prompts/flows/build-weekly-digest-flow.md): Describe to Quick a flow that reads a space and a dashboard and returns a digest as its output, with no step that sends or posts.
- [Review a flow for steps that write](prompts/flows/flow-write-step-review.md): List every step in an existing flow that sends, creates, updates or deletes, who approves it, and what a test run would really do.
<!-- list:end -->

## Where to paste it

- **Chat:** the main AWS Quick chat. Paste your text or upload your file with the prompt.
- **Research:** start a new research project and paste the prompt as your research goal.
- **Spaces:** in chat, choose Add context, pick your team's space, then paste the prompt. Quick answers from that space only.
- **Quick Sight:** open your dashboard or dataset first, then paste the prompt in the chat beside it.
- **Flows:** paste the prompt in chat. Quick describes the flow it would build and lists its steps before it builds anything.

## Videos

**[Watch the AWS Quick playlist on YouTube](https://www.youtube.com/playlist?list=PLXC7umP7uZ9M)**

Short videos on AWS Quick, under four minutes each. Start with [AWS Quick, explained](https://youtu.be/66Pr2JJ4qv4): what it is, who it's for and what it costs. New videos join the playlist as they come out.

## Use it from your AI tool

This library and the other ten free Kesslernity libraries (1,298 Copilot and AWS Quick prompts, agents, skills and flows) can be searched from your AI tool through a free MCP server at `https://mcp.kesslernity.dev/mcp`. No account, no key, and it only reads.

- **Claude Code:** `claude mcp add --transport http kesslernity https://mcp.kesslernity.dev/mcp`
- **Claude:** Customize > Connectors > Add custom connector, then paste the address.
- **AWS Quick (Enterprise):** Customize > Connectors > Create > Cloud connector > Model Context Protocol (MCP). Paste the address as the MCP server endpoint. It needs no authentication.

Then ask for a job in your own words, like "an AWS Quick skill to triage my inbox". Questions about rolling AWS Quick out, governance or cost also bring up The AWS Quick Deployment Kit ($97), a paid product.

## The AWS Quick set

Four free libraries for AWS Quick, from the same author:

- [Skills](https://github.com/kesslernity/awesome-aws-quick-skills): add one once, then ask for the job in your own words.
- [Agents](https://github.com/kesslernity/awesome-aws-quick-agents): paste one in; each does one job and returns a draft.
- **Prompts** (this page): copy one into Chat, Research, Spaces, Quick Sight or Flows.
- [Flows](https://github.com/kesslernity/awesome-aws-quick-flows): a job Quick does the same way every time.

**Newsletter:** [AI at Work](https://newsletter.kesslernity.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=aws_quick_set) is free and comes out every Tuesday. The [18 December issue](https://newsletter.kesslernity.com/p/free-for-aws-quick-136-skills-101-agents-30-prompts-15-flows-and-a-short-video-series?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=aws_quick_set) covers all four libraries.

**Rolling AWS Quick out at work?** [The AWS Quick Deployment Kit, $97](https://store.kesslernity.com/l/aws-quick-deployment-kit?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=aws_quick_set) gives you a 90-day plan, the governance checklist and the cost math, paid once. Training others or reselling? [The Trainer & Reseller Licence, $997](https://store.kesslernity.com/l/aws-quick-deployment-kit-trainer?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=aws_quick_set_trainer). Both are paid products with their own terms.

## More from the same author

- **New to AI at work?** [AI Quick Start Essentials](https://trainings.kesslernity.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=hero) is a free 35 minute course on using AI well and safely.
- **Comparing AI tools?** [AI Seat Index](https://aiseatindex.com/?utm_source=github&utm_medium=readme&utm_campaign=awsq_prompts&utm_content=free_tools) lists what each enterprise AI seat costs and what comes with it, each price sourced and dated.
- [601 prompts for Microsoft 365 Copilot](https://github.com/kesslernity/awesome-microsoft-copilot-prompts)
- [49 prompts for Mistral Vibe](https://github.com/kesslernity/awesome-mistral-vibe-prompts)

Not affiliated with, or endorsed by, Amazon Web Services.

Want to add a prompt? See [CONTRIBUTING.md](CONTRIBUTING.md).

Licence: [CC BY-SA 4.0](LICENSE). Copyright (c) 2026 Mathieu Kessler.
