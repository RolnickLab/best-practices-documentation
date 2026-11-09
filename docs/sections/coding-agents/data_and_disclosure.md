---
description: what not to share with agents, and how to disclose their use in publications.
---

# Data Handling and Disclosure

!!! info "Last reviewed: 2026-10"

    Tools and practices in this area can change quickly. Check the date before relying on specifics.

!!! warning "Not an official policy"

    These are recommendations based on the common ground of the NeurIPS, ICML and ICLR 2026
    policies. Venue policies change every cycle: always check the current policy of your target
    venue.

## What not to send to an agent

A coding agent sends what it reads to the provider's servers: files it opens, command outputs,
your prompts. Treat everything in the agent's reach as shared.

| Never send                                   | Examples                                                                    |
| -------------------------------------------- | --------------------------------------------------------------------------- |
| Secrets                                      | API keys, passwords, tokens, `.env` files, SSH keys                         |
| Confidential material from peer review       | Submissions you review, and their code                                      |
| Restricted data, unless the tool is approved | Personal data, data under a data use agreement, sensitive species locations |

!!! danger "Keep secrets out of the agent's reach"

    **Keep secrets out of the repository** (environment variables or a secrets manager), and use
    your tool's permission settings to block reads of secret files where supported. Check your
    data agreements before an agent touches the data.

## Privacy-compliant tools

For anything non-public, use a privacy-compliant tool, as defined by ICML 2026: one that does not
train on your data and limits retention. In practice:

- An enterprise or API plan with no training on your data.
- A consumer plan with training turned off in its settings.
- A self-hosted model.

Check the training setting of your plan before you start.

## Publishing

| Rule                       | What to do                                                                                                                          |
| -------------------------- | ----------------------------------------------------------------------------------------------------------------------------------- |
| Agents are never authors   | You are accountable for all submitted content: text, code, figures, references.                                                     |
| Verify every citation      | Check that each reference exists and says what you cite it for. Hallucinated references are treated as misconduct.                  |
| Disclose agent and LLM use | Always disclose use that is part of your method. If you do not know the target venue, disclose any use (strictest rule, ICLR 2026). |
| No prompt injection        | Never hide instructions to LLM reviewers in a paper. Venues reject papers for it.                                                   |

## Reviewing

!!! warning "Submissions are confidential"

    Do not paste a submission, or its code, into an LLM or agent unless the venue explicitly
    allows it and names the tool.

Policies differ: NeurIPS allows only its sanctioned tool, ICML lets
authors choose between no LLM use and limited privacy-compliant use, and ICLR requires
reviewers to disclose any use. You remain responsible for every word of your review.

## Venue policies

| Venue        | Disclosure required for                                               | Source                                                                                                                       |
| ------------ | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| NeurIPS 2026 | Use that is an important, original or non-standard part of the method | [Main Track Handbook](https://neurips.cc/Conferences/2026/MainTrackHandbook)                                                 |
| ICML 2026    | Not required. Notable use in the methodology is encouraged            | [Call for Papers](https://icml.cc/Conferences/2026/CallForPapers), [LLM Policy](https://icml.cc/Conferences/2026/LLM-Policy) |
| ICLR 2026    | Any use, in the paper and the submission form                         | [LLM FAQ](https://iclr.cc/FAQ/LLM), [blog post](https://blog.iclr.cc/?p=1046)                                                |

Checked on 2026-10-13 (ICML Call for Papers on 2026-10-21).
