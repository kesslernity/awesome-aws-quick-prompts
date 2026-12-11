---
name: vendor-due-diligence
surface: research
category: procurement
summary: "Compare shortlisted vendors on public evidence: financial health, incidents, certifications, customers and support terms."
use_when: Use before a procurement decision, after the shortlist and before the commercial negotiation.
inputs:
  - Vendor names
  - What you are buying
  - Your must have requirements
writes: none
outputs: A side by side table per vendor with sourced evidence, red flags, and questions to ask each one.
---

# Vendor shortlist due diligence

## Prompt

```text
Research objective: due diligence on these vendors for WHAT WE ARE BUYING:
VENDOR A, VENDOR B, VENDOR C.

Our must have requirements: REQUIREMENTS.

For each vendor, find and cite:
1. Ownership and financial signals: filings, funding, credit events,
   acquisitions.
2. Security and compliance: certifications claimed and whether the
   certifying body lists them.
3. Public incidents, outages, breaches, lawsuits or regulatory actions in
   the last three years.
4. Named customers in our sector, from the vendor or the customer.
5. Published support and service terms.
6. Evidence for or against each must have requirement.

Then a comparison table, a list of red flags with sources, and five
questions to put to each vendor that the public record leaves open.

Separate what the vendor says about itself from what third parties say.
```

## Before you run it

- Turn on third party data if your account has it. Financial signals are thin on the open web for private companies.

## What you get

Evidence per vendor in one place, and the questions that the evidence leaves for the negotiation.

## Boundaries

Public record only. Absence of an incident in the results is not proof there was none.
