# Coding Agents Section Plan

## Goal

Add a "Working with Coding Agents" section, based on the talk
*Claude, Gemini and all the ways you can (still) screw up*, revised version of 2026-10-21
(supersedes the 2026-10-14 draft).
Content is framed as the lab's recommended use for research, not as the only valid way to use
these tools.

## Guiding principle: involved use

The lab favours an involved approach to these tools, because the learning and growth of
students and researchers is central to this guidance. In practice the pages recommend:

- Supervised use by default: review every change, no unattended autonomous runs on research code.
- Write the core scientific and domain-critical code yourself, especially while learning.
- Delegate only what you could write and verify yourself (see `what_to_delegate.md`).
- When in doubt, do it by hand and use the agent as a tutor or reviewer.

The index states this principle up front; the learning page explains why; the how-to and
reference pages apply it (e.g. the delegation table defaults to "your job" when unsure).

## Decisions

- New topic section, one Diátaxis type per page (matches `planning/archive/doc-restructure`).
- Vendor-neutral wording. Claude and Gemini appear as examples only; `AGENTS.md` is the generic case.
- Time-sensitive material (METR numbers, hype, jobs, infrastructure annex) is not reproduced.
    It becomes a dated "Further reading" list of links.
- Lab policy content added beyond the talk: data and secrets handling, AI disclosure in papers.
- Every page in the section shows a "Last reviewed" date.
- Writing style: condensed, scannable guide that students actually read. Short sentences, no
    filler, no storytelling from the talk. Each problem gets a bold **Do:** line with the action.

## Structure

Folder: `docs/sections/coding-agents/`. Nav entry in `docs/SUMMARY.md`, after Research Projects:

Pages are listed explicitly, as in `clusters/`, because a glob would sort them alphabetically
and break the reading order:

```markdown
    - [Working with Coding Agents](sections/coding-agents/index.md)
        - [Understanding Coding Agents](sections/coding-agents/understanding_coding_agents.md)
        - ...one entry per page, in the order below
```

| Order | File                                 | Type        | Content (source slides)                                                                                                                                                                                  |
| ----- | ------------------------------------ | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | `index.md`                           | Index       | Scope ("lab recommendations for research use"), out of scope (swarms, autonomous deployments, security), page list, last reviewed date                                                                   |
| 1     | `understanding_coding_agents.md`     | Explanation | What agents are (correct is not good), where they fail: speed illusion, silent bugs (geospatial examples), big picture, quotas and cost. Further reading links                                           |
| 2     | `how_to_work_with_coding_agents.md`  | How-to      | Best practices amplify control, four principles, ask the agent to ask you questions, plan-first refactor loop with adversarial review, tests and QA tools as harness, atomic commits                     |
| 3     | `how_to_write_agent_instructions.md` | How-to      | Instruction files and skills, what/why/how/where, domain vs outcome flavours, link to Anthropic best practices                                                                                           |
| 4     | `what_to_delegate.md`                | Reference   | Delegation table (hand over / needs harness / your job), model sizing table                                                                                                                              |
| 5     | `learning_with_coding_agents.md`     | Explanation | Process vs product, slow down, why deep technical knowledge (probabilistic abstraction layer), learning through friction, reviewer not spectator, coding by hand, agent as tutor, deep project knowledge |
| 6     | `data_and_disclosure.md`             | Reference   | Based on NeurIPS/ICML/ICLR 2026 policies (see `RESEARCH.md`): what not to send to agents, privacy-compliant tools, authorship, citations, disclosure, reviewing                                          |

## Last reviewed date

Manual admonition at the top of each page:

```markdown
!!! info "Last reviewed: 2026-10"
    Tools and practices in this area change quickly. Check the date before relying on specifics.
```

Rejected alternative: `mkdocs-git-revision-date-localized-plugin`. It shows the last edit, not
the last content review (a typo fix resets it), and adds a dependency plus CI `fetch-depth: 0`.

## Open questions

- `data_and_disclosure.md`: based on the common ground of NeurIPS, ICML and ICLR 2026 policies
    (`RESEARCH.md`). Default to the strictest rule (ICLR: disclose any use) when the venue is
    unknown. Always tell readers to check their target venue's current policy.
    - Answer: Default to strictest when unknown + check venue's current policy
- Lab starter template for skills/instructions ("coming soon" in talk): link when it exists.
    - Answer : don't do anything for now, I'll add it later when done

## Revision 2026-10-21

Changes from the revised talk that affect pages already written:

- `index.md`: add one out-of-scope line (agent swarms, autonomous deployments, security).
- `understanding_coding_agents.md`:
    - Add "correct is not good" to what agents are.
    - Remove "Nothing filters bad ideas" (dropped from the talk). Speed section takes the
        maintenance angle: building is cheap, maintaining is not; messy code makes agents worse.
    - Big picture: context improved (memory files, larger windows), global vision still weak.
    - Quotas: soften "never depend" to "do not rely on it near deadlines".
    - Further reading: replace links no longer in the talk (METR, Cursor, The Register,
        C compiler) with the new ones (see `RESEARCH.md`).
- `how_to_work_with_coding_agents.md`:
    - Step 1: modular design helps agents too; agents may edit or delete tests to pass them;
        abstract base class as a specification example.
    - Step 2: anti-example prompt ("You are an elite ML researcher... Make no mistakes.").
    - Step 4: clear context between steps; adversarial review by a fresh agent before yours.
- `what_to_delegate.md`: add "small utility apps".
- `how_to_write_agent_instructions.md`: no change.

## Phases (stop for review after each)

1. Skeleton: folder, `index.md`, nav entry, empty pages with titles and date admonition. Build check.
2. `understanding_coding_agents.md`
3. `how_to_work_with_coding_agents.md` and `what_to_delegate.md`
4. `how_to_write_agent_instructions.md`
    4b. Apply "Revision 2026-10-21" to pages 0 to 4.
5. `learning_with_coding_agents.md`
6. `data_and_disclosure.md`
7. Cross-links from Home and related pages (e.g. `project_planning.md`), final build and link check.
