# Outline

Where this library is going. A plan, not a promise; it changes as AWS Quick does.

## Now: 30 prompts, all read only

| Surface | Now | First target | What the next ones cover |
|---|---|---|---|
| Chat | 8 | 25 | Writing, documents, meetings, thinking, uploaded data |
| Research | 6 | 20 | Market, regulatory, procurement, technology, customers |
| Spaces | 6 | 20 | Policy answers, onboarding, audits of the space itself, procedures |
| Quick Sight | 6 | 20 | Variance, definitions, data quality, cross dataset topics |
| Flows | 4 | 15 | Flows that read and draft; reviews of flows before they run |

## Next

1. **Run every prompt in a live AWS Quick account**.
2. **Industry packs** that match the agents repository: EPC and energy, and investment banking, filed by surface like everything else.
3. **Prompts that write**, only once the read only ones are run. Each one declares what it changes in `writes`, has a "What it writes" section, and names the approval it expects.
4. **Quick Automate**, once the read only flow prompts have been run and the difference between a flow and an automation is clear from use, not only from the documentation.
5. **Docs, Sheets and Slides**, after AWS ships them beyond preview.

## Not planned

- Prompts that need a connector nobody can test here.
- A prompt per job title. The surface decides how a prompt is written; the role only changes the words in CAPITALS.
