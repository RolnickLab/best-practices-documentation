# Coding Agents: Visual Treatment Plan

Apply the `software-dev/` visual treatment (see `../software-dev/PLAN.md`, Decisions) to
`docs/sections/coding-agents/`. Content stays the same: layout only, plus typo fixes.

## Rules (from software-dev)

- Card grids with `:material-*:` icons for 2 to 4 short, parallel key points.
- Content tabs for example progressions (Bad, Better).
- `!!! info` for asides, `!!! warning` for pitfalls, `!!! quote` for one-liners.
- `!!! Info "Questions to ask yourself"` for self-check lists.
- Mermaid only for structure or loops.
- Tables for comparisons. Bold action sentence at the end of each problem.
- Keep every heading that other pages link to (anchors below).
- Keep the dated "Last reviewed" admonitions.

Inbound anchors to keep: `index.md#our-approach`, `understanding_coding_agents.md#2-silent-bugs`,
`working_with_coding_agents.md#step-1-prepare-your-project`, `#step-4-plan-first-then-work-in-small-steps`,
`#step-5-review-test-and-commit-each-step`, `learning_with_coding_agents.md#use-the-agent-as-a-tutor`.

## Per page

| Page                             | Changes                                                                                                                                                                                                                      |
| -------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `index.md`                       | Already matches. Fix typos ("implemeted", "eg.")                                                                                                                                                                             |
| `understanding_coding_agents.md` | "Three facts" list to 3 cards. Mermaid loop for "messy code makes agent output worse". Bold action sentence ending each of the 4 failures                                                                                    |
| `what_to_delegate.md`            | Tasks table (long cells) to 3 cards with bullet lists. "You are responsible" as `!!! warning`                                                                                                                                |
| `working_with_coding_agents.md`  | Step 1 bullets to 4 cards. Step 2 prompts to tabs (Bad, Also bad, Better). "Single most useful habit" as `!!! tip`                                                                                                           |
| `writing_agent_instructions.md`  | Starter skills link as `!!! tip`. Project vs user file to 2 cards. What/Why/How/Where to a table. Two kinds of skills to 2 cards. Pre-share checklist as `!!! Info "Before you share a skill"`                               |
| `learning_with_coding_agents.md` | Process vs product to 2 cards. Own/Understand/Fix/Big picture to 4 cards. Compiler vs agent to a table. "Author to reviewer" as `!!! quote`. "Questions to ask regularly:" heading to `!!! Info "Questions to ask yourself"` |
| `data_and_disclosure.md`         | "Not an official policy" intro as `!!! warning`. "Keep secrets out" as `!!! danger`. Reviewing rule as `!!! warning`                                                                                                         |

All pages: fix "in this can area" typo in the "Last reviewed" box.

## Phases (review between)

1. `index.md`, `understanding_coding_agents.md`, `what_to_delegate.md`
2. `working_with_coding_agents.md`, `writing_agent_instructions.md`
3. `learning_with_coding_agents.md`, `data_and_disclosure.md`, `../../../CHANGES.md` line, mark follow-up done in `planning/software-dev/PLAN.md`
