# Coding Agents Section Plan

## Goal

Add a "Working with Coding Agents" section, based on the talk
*Claude, Gemini and all the ways you can (still) screw up* (2026-10-14).
Content is framed as the lab's recommended use for research, not as the only valid way to use
these tools.

## Guiding principle: conservative use

The lab favours a conservative approach to these tools, because the learning and growth of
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

| Order | File                                 | Type        | Content (source slides)                                                                                                                                         |
| ----- | ------------------------------------ | ----------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | `index.md`                           | Index       | Scope ("lab recommendations for research use"), page list, last reviewed date                                                                                   |
| 1     | `understanding_coding_agents.md`     | Explanation | What agents are, where they fail: speed illusion, implementation filter, silent bugs (geospatial examples), big picture, quotas and cost. Further reading links |
| 2     | `how_to_work_with_coding_agents.md`  | How-to      | Four principles, ask the agent to ask you questions, plan-first refactor loop (GDAL to rasterio example), tests and QA tools as harness, atomic commits         |
| 3     | `how_to_write_agent_instructions.md` | How-to      | Instruction files and skills, what/why/how/where, domain vs outcome flavours, link to Anthropic best practices                                                  |
| 4     | `what_to_delegate.md`                | Reference   | Delegation table (hand over / needs harness / your job), model sizing table                                                                                     |
| 5     | `learning_with_coding_agents.md`     | Explanation | Slow down, learning through friction, reviewer not spectator, agent as tutor, deep project knowledge                                                            |
| 6     | `data_and_disclosure.md`             | Reference   | Based on NeurIPS/ICML/ICLR 2026 policies (see `RESEARCH.md`): what not to send to agents, privacy-compliant tools, authorship, citations, disclosure, reviewing |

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

## Phases (stop for review after each)

1. Skeleton: folder, `index.md`, nav entry, empty pages with titles and date admonition. Build check.
2. `understanding_coding_agents.md`
3. `how_to_work_with_coding_agents.md` and `what_to_delegate.md`
4. `how_to_write_agent_instructions.md`
5. `learning_with_coding_agents.md`
6. `data_and_disclosure.md`
7. Cross-links from Home and related pages (e.g. `project_planning.md`), final build and link check.
