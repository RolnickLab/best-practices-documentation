# Writing Good Code Section Plan

## Goal

Turn the floor material of three yearly talks into docs pages, so the new talks can assume it:

- *How to write good code, part 1* (2026-01-14)
- *How to Write Good Code, part 2* (2026-01-28)
- *Tests, Refactoring and Specifications* (2026-04-08)

New talks (out of scope here, including any exercise repo): advanced patterns, and an interactive IDE
session. Patterns are both documented here and revisited in the talks ("show, then tell").

Audience: Masters and PhD ML researchers with no formal software engineering training.

## Guiding principle: good enough, on purpose

Code is part of the research result, so it deserves the same care as the method. That does not mean
following rules religiously: every recommendation is a trade-off, there is no single best way, and
"good enough" is a valid target. In practice the pages recommend:

- Write for the reader: you and others read code more often than you write it.
- Design for change: data, models and project direction will change.
- Test what must not fail silently, before running big jobs.
- Refactor as you go, never "after the deadline", and never rewrite from scratch.
- Get reviewed: review is the fastest way to learn.

The index states these up front as admonitions, like the coding-agents "Our approach" section.

## Decisions

- New topic section `../../../docs/sections/software-dev`, one Diátaxis type per page (as in `planning/archive/doc-restructure`).
- Nav: explicit page list in `../../../docs/SUMMARY.md`, after Python Development. Reading order is a learning path: readability before design, and testing and refactoring before
  patterns. Refactoring depends on tests, not on patterns, and patterns are the most optional content.
- Flow and tone match `../../../docs/sections/coding-agents` (the pages, which drifted from its plan):
    - Front matter `description:` as a short lowercase fragment, used by the `<!-- subpages -->` hook.
    - Index: short scope paragraph, "subjective recommendations" framing, "Our approach" admonitions, page list.
    - Condensed, scannable pages. Short sentences, no filler, no talk storytelling or jokes.
    - Problems as numbered headings, each ending with the action as a sentence (bold when key), as in
        "Four ways they fail, and what to do". No "**Do:**" labels (removed from coding-agents pages).
    - Code as titled `Bad` / `Better` blocks. Reference content as tables.
    - Concrete research examples (data loading, training, configs, geospatial pitfalls).
    - Self-check questions where they help (as in "Questions to ask regularly").
    - Per-page "Further reading" with external resources, instead of merging them into `python_programming_resources.md`.
        Deck links are not published, and the index has no "read before the talks" note: the section stands on its own.
    - Gerund filenames and titles without "How to" (as in `working_with_coding_agents.md`), except in `howto/`.
- Tutorial and how-to pages live in a `howto/` subsection, as in `clusters/howto/`: own `index.md`
    titled "How-to and guides" with `<!-- subpages -->`, page titles starting with "How to".
- No "Last reviewed" admonition: principles are not time-sensitive. Agent specifics stay in
    `coding-agents/`, which carries the dates; pages here link to it.
- Deck code is screenshots: re-type it as copy-pasteable code blocks and check it runs.
- Tooling matches the lab templates (`ruff`, pre-commit), not the decks (Flake8, Pylint, Black).
- Long pages are broken up with Material built-ins (enabled in `../../../properdocs.yml`, no new plugins):
    - Content tabs (`pymdownx.tabbed`) for example progressions (Bad, Better, Even better, Advanced).
        Explanations go inside their tab, ending with what the next tab fixes.
    - Mermaid diagrams for structure (Bridge class families, Pipeline flow).
    - `navigation.top` back-to-top button.
    - Explanation pages without code: card grids with icons (`pymdownx.emoji`) for key points, `!!! info`
        boxes for asides, `!!! quote` for one-liners, tables for comparisons, conceptual charts as inline SVG
      (Mermaid `xychart` has no legend), shapes only (no units, no citation). Chart styles in `../../../docs/css/extra.css`.
    - Pattern catalog split into `patterns/` (like `howto/`): `index.md` keeps the summary table, one page
        per pattern.
    - Collapsible blocks only for optional depth, never the main lesson. Code annotations deferred.
- No duplication: agent workflow (prompting, planning, instruction files, delegation) stays in
    `coding-agents/`. Commit and branch rules stay in `python/python_programming_resources.md`.

## Coding agents

The decks predate the `coding-agents/` section. Practices here still matter for their own sake,
and they also shape what agents produce: agents imitate the codebase they work in, and check their
work against its tests, types and linters. The pages state this where it applies.

Format: each page ends (before "Questions to ask yourself") with a short "With coding agents"
section: 2 to 5 bullets on how the page's practices affect agents, linking `coding-agents/` pages
for the how. Principle first, agents second, so the page still reads without agents.

| Page                           | "With coding agents" content (source)                                                                                                                                                                                                                                                     |
| ------------------------------ | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `index.md`                     | New "Our approach" admonition: best practices make agents better, link to `coding-agents/`                                                                                                                                                                                                |
| `why_code_quality_matters.md`  | Building is cheap, maintaining is not; messy code makes agent output worse, a loop. You own all code, whoever wrote it. Agents need a plan, structure and supervision, which you provide (P1 s24-25, `understanding`, `what_to_delegate`)                                                 |
| `designing_for_change.md`      | Modular code and small functions give agents small, scoped tasks. Agents follow existing structure (ABC example). Architecture stays your job: agents lack the big picture. Specs for agents: iterate, not waterfall (T s30-31, `understanding`, `working` step 1)                        |
| `writing_readable_code.md`     | Agents imitate the code they see, good or bad. Type hints and fail-early checks let agents (and you) catch errors. Agents make errors disappear: watch for added `except Exception: pass`. Conventions go in the project instruction file (`understanding`, `writing_agent_instructions`) |
| `design_patterns.md`           | Agents apply patterns from training data without judging fit; choosing is your job. Agent as tutor to explain a pattern in your code (`learning`)                                                                                                                                         |
| `testing_research_code.md`     | Tests are the agent's harness. Agents write weak tests and may edit or delete failing ones: write or review tests yourself. Silent bugs (`understanding` #2, `working` step 1)                                                                                                            |
| `howto/first_tests.md`         | Write these first tests yourself, without an agent (`learning`)                                                                                                                                                                                                                           |
| `refactoring_research_code.md` | Refactors are "delegate with a harness": tests first. Plan-first loop. A refactor must not change behavior: check for edited tests (`what_to_delegate`, `working` step 4)                                                                                                                 |
| `howto/code_review.md`         | Linters and type checkers are the agent's pass/fail criteria. Read every line of agent diffs; same review standard for generated code. Agent as a first reviewer of your code (`working` step 5, `learning`)                                                                              |

## Structure

P1, P2: *How to write good code* parts 1 and 2. T: *Tests, Refactoring and Specifications*.

| Order | File                           | Type        | Content (source slides)                                                                                                                                                                                                 |
| ----- | ------------------------------ | ----------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | `index.md`                     | Index       | Audience, scope, "Our approach" admonitions, page list                                                                                                                                                                  |
| 1     | `why_code_quality_matters.md`  | Explanation | Code as scientific protocol, research debt, cost of bad code, quality vs production code, the scientist-developer (P1 s4-9)                                                                                             |
| 2     | `writing_readable_code.md`     | Explanation | Cognitive load: readability, complexity (`if/elif` dispatch to mapping, fail early), discoverability (dataclasses, Pydantic, type hints) (P1 s15-19)                                                                    |
| 3     | `designing_for_change.md`      | Explanation | Design for uncertainty, SOLID with data loading and training examples, coupling, composition over inheritance, dependency injection, specifications as contracts, trade-offs (P1 s10-14, P2 s28, T s9, s28-29)          |
| 4     | `testing_research_code.md`     | Explanation | Why ML code needs tests, tests vs validation, what to test (research vs application context), manual, unit and integration tests (T s4-15, s17-18)                                                                      |
| 5     | `refactoring_research_code.md` | Explanation | Refactor vs rewrite, why, when (and when not), how to refactor safely, techniques table linking the other pages (T s19-23). Split from `howto/refactoring.md`                                                           |
| 6     | `design_patterns.md`           | Explanation | What a pattern is, procedural vs functional vs OOP, the 3 pattern families, patterns in practice, anti-patterns and smells, golden hammer, good enough (P2 s7-10, s27-30)                                               |
| 7     | `patterns/`                    | Reference   | `index.md` (summary table), `strategy.md`, `bridge.md`, `pipeline.md`, `factory.md`. Per pattern: problem, solution, ML example, when not to use (P2 s11-26)                                                            |
| 8     | `howto/index.md`               | Index       | "How-to and guides", page list                                                                                                                                                                                          |
| 8.1   | `howto/first_tests.md`         | Tutorial    | "How to Write Your First Tests": add `pytest` to a lab-template project, one unit test, one failure test, one integration test on a tiny dataset (T s13, s16). Mostly new writing                                       |
| 8.2   | `howto/refactoring.md`         | How-to      | "How to Refactor Research Code": worked example only, `DataProcessorAndTrainer` to `preprocess`, `ModelTrainer`, `Experiment`, in small tested steps, ending with Before/After tabs (T s24-25). ClimateSet case dropped |
| 8.3   | `howto/code_review.md`         | How-to      | "How to Get Your Code Reviewed": automated pre-review (link templates and pre-commit), small PRs, asking for and giving review (P1 s20-22)                                                                              |

Nav, in `../../../docs/SUMMARY.md` after Python Development:

```markdown
    - [🛠️ Writing Good Code](sections/software-dev/index.md)
        - [Why Code Quality Matters](sections/software-dev/why_code_quality_matters.md)
        - ...pages 2 to 6
        - [Pattern Catalog](sections/software-dev/patterns/index.md), with one child page per pattern
        - [How-to and guides](sections/software-dev/howto/index.md)
            - [How to Write Your First Tests](sections/software-dev/howto/first_tests.md)
            - [How to Refactor Research Code](sections/software-dev/howto/refactoring.md)
            - [How to Get Your Code Reviewed](sections/software-dev/howto/code_review.md)
```

Dropped: title, agenda, joke and thank-you slides, and P2 s16 (internal `geospatial-tools` code). P1 s23, s26 and T s28 (LLM framing slides) are
superseded by `coding-agents/`.

## Phases (one commit each, review between)

1. This plan, both `index.md` files, empty page stubs with front matter and titles, `SUMMARY.md` entry. Check `properdocs build`.
2. Why, designing for change and readability pages.
    2b. Add the coding agents content to `index.md` and these three pages.
3. Design patterns and pattern catalog.
4. Testing and `howto/first_tests.md`.
5. `howto/refactoring.md` and `howto/code_review.md`, cross-links from Home and `python_programming_resources.md`, `../../../CHANGES.md`.

## Follow-ups

- Visual treatment: done for all pages of the section.
- Visual treatment of `../../../docs/sections/coding-agents`: done, see `../coding-agents`.
- Grid cards: content longer than one sentence goes in bullet points; very short items stay a plain list.
