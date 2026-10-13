# Research: Conference LLM Policies (checked 2026-10-13)

Source material for `data_and_disclosure.md`. Only official conference pages are used as
sources. Secondary reports (enforcement counts, watermarking details) are not cited.

## NeurIPS 2026 (Main Track Handbook, "Author Use of LLMs and Agents")

Source: <https://neurips.cc/Conferences/2026/MainTrackHandbook>

- Authors document methodology clearly. Agent or LLM use goes in the experimental setup (or
    equivalent) when it is an important, original or non-standard part of the approach.
- No documentation needed for spell checking, grammar, editing aid, basic code assistance.
- Authors are responsible for all content (text, figures, references) and must "ensure that all
    content is correct and original".
- Hallucinated citations violate the NeurIPS Code of Conduct.
- "Agents and LLMs cannot be authors."
- Prompt injection or other attempts to manipulate reviewing are strictly prohibited.
- Reviewers: no LLM use except where explicitly allowed (sanctioned LLM only, opt-in
    experiment). Submission content and code must not be shared with unsanctioned LLMs.
- Handbook notes 2026 experiment details may change.

Related: [NeurIPS 2026 AI-Assisted Reviewing Experiment](https://neurips.cc/Conferences/2026/ai-reviewing-experiment),
[E&D track reviewer guidelines](https://neurips.cc/Conferences/2026/EvaluationsDatasetsReviewerGuidelines)
(reviewers may not use any LLM or agent).

## ICML 2026

Source: <https://icml.cc/Conferences/2026/LLM-Policy>

- LLMs cannot be authors; authors are fully responsible for content. Prompt injection leads to
    rejection.
- Reviewing: Policy A (no LLM use) or Policy B (privacy-compliant LLMs to understand the paper
    and polish wording only; no outsourcing of judgment). Authors choose which policy their paper
    accepts.
- "Privacy-compliant LLM": does not train on logged data and limits retention (enterprise API,
    consumer plan with training opt-out, or self-hosted model). Useful definition for our data
    section.
- Reviewers are fully responsible for review content; deviating from the assigned policy is an
    academic integrity violation.

## ICLR 2026

Sources: <https://blog.iclr.cc/?p=1046>, <https://iclr.cc/FAQ/LLM>

- Any LLM use must be disclosed, in the paper and in the submission form (stricter than NeurIPS).
- Authors remain accountable for all content.
- Reviewers and ACs must also disclose; generating a review with an LLM risks a confidentiality
    breach and desk rejection of the reviewer's own submissions.
- Enforcement in 2026 targeted LLM-generated reviews and nonexistent references.

## Common ground (basis for lab recommendations)

1. LLMs and agents are never authors. Humans are accountable for everything submitted.
2. Verify every citation; hallucinated references are treated as misconduct.
3. Disclose LLM or agent use when it is part of the method. ICLR requires disclosure of any use,
    so the strictest venue sets the default if the target venue is unknown.
4. Never put confidential material (submissions under review, their code) into unsanctioned LLMs.
5. Use privacy-compliant tools (ICML definition) for anything non-public.
6. No prompt injection in papers.

## Gaps

- No lab or Mila-specific policy found or provided. The page states recommendations only.
- Policies change every cycle. The page must say "check your target venue's current policy".
