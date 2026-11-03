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

- New topic section `docs/sections/software-dev/`, one Diátaxis type per page (as in `planning/archive/doc-restructure`).
- Nav: explicit page list in `docs/SUMMARY.md`, after Python Development. Reading order is a learning path.
- Flow and tone match `docs/sections/coding-agents/` (the pages, which drifted from its plan):
    - Front matter `description:` as a short lowercase fragment, used by the `<!-- subpages -->` hook.
    - Index: short scope paragraph, "subjective recommendations" framing, "Our approach" admonitions, page list.
    - Condensed, scannable pages. Short sentences, no filler, no talk storytelling or jokes.
    - Problems as numbered headings, each ending with the action as a sentence (bold when key), as in
        "Four ways they fail, and what to do". No "**Do:**" labels (removed from coding-agents pages).
    - Code as titled `Bad` / `Better` blocks. Reference content as tables.
    - Concrete research examples (data loading, training, configs, geospatial pitfalls).
    - Self-check questions where they help (as in "Questions to ask regularly").
    - Per-page "Further reading" with the deck links, instead of merging them into `python_programming_resources.md`.
    - Gerund filenames and titles without "How to" (as in `working_with_coding_agents.md`), except in `howto/`.
- Tutorial and how-to pages live in a `howto/` subsection, as in `clusters/howto/`: own `index.md`
    titled "How-to and guides" with `<!-- subpages -->`, page titles starting with "How to".
- No "Last reviewed" admonition: this content is not time-sensitive like agent tooling.
- Deck code is screenshots: re-type it as copy-pasteable code blocks and check it runs.
- Tooling matches the lab templates (`ruff`, pre-commit), not the decks (Flake8, Pylint, Black).
- No duplication. LLM content (P1 s23-26, T s27-31) is covered by `coding-agents/`: link it.
    Commit and branch rules stay in `python/python_programming_resources.md`.

## Structure

P1, P2: *How to write good code* parts 1 and 2. T: *Tests, Refactoring and Specifications*.

| Order | File                          | Type        | Content (source slides)                                                                                                                                                                                        |
| ----- | ----------------------------- | ----------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | `index.md`                    | Index       | Audience, scope, "read before the talks" note, "Our approach" admonitions, page list                                                                                                                           |
| 1     | `why_code_quality_matters.md` | Explanation | Code as scientific protocol, research debt, cost of bad code, quality vs production code, the scientist-developer (P1 s4-9)                                                                                    |
| 2     | `designing_for_change.md`     | Explanation | Design for uncertainty, SOLID with data loading and training examples, coupling, composition over inheritance, dependency injection, specifications as contracts, trade-offs (P1 s10-14, P2 s28, T s9, s28-29) |
| 3     | `writing_readable_code.md`    | Explanation | Cognitive load: readability, complexity (`if/elif` dispatch to mapping, fail early), discoverability (dataclasses, Pydantic, type hints) (P1 s15-19)                                                           |
| 4     | `design_patterns.md`          | Explanation | What a pattern is, procedural vs functional vs OOP, the 3 pattern families, patterns in practice, anti-patterns and smells, golden hammer, good enough (P2 s7-10, s27-30)                                      |
| 5     | `pattern_catalog.md`          | Reference   | Strategy + Bridge, Pipeline, Factory (functional and abstract). Per pattern: problem, ML example, when not to use (P2 s11-26)                                                                                  |
| 6     | `testing_research_code.md`    | Explanation | Why ML code needs tests, tests vs validation, what to test (research vs application context), manual, unit and integration tests (T s4-15, s17-18)                                                             |
| 7     | `howto/index.md`              | Index       | "How-to and guides", page list                                                                                                                                                                                 |
| 7.1   | `howto/first_tests.md`        | Tutorial    | "How to Write Your First Tests": add `pytest` to a lab-template project, one unit test, one failure test, one integration test on a tiny dataset (T s13, s16). Mostly new writing                              |
| 7.2   | `howto/refactoring.md`        | How-to      | "How to Refactor Research Code": refactor vs rewrite, steps (find the problem, add a safety net, extract, inject, apply a pattern), worked example `train()` to `Experiment`, ClimateSet case (T s19-26)       |
| 7.3   | `howto/code_review.md`        | How-to      | "How to Get Your Code Reviewed": automated pre-review (link templates and pre-commit), small PRs, asking for and giving review (P1 s20-22)                                                                     |

Nav, in `docs/SUMMARY.md` after Python Development:

```markdown
    - [🛠️ Writing Good Code](sections/software-dev/index.md)
        - [Why Code Quality Matters](sections/software-dev/why_code_quality_matters.md)
        - ...pages 2 to 6
        - [How-to and guides](sections/software-dev/howto/index.md)
            - [How to Write Your First Tests](sections/software-dev/howto/first_tests.md)
            - [How to Refactor Research Code](sections/software-dev/howto/refactoring.md)
            - [How to Get Your Code Reviewed](sections/software-dev/howto/code_review.md)
```

Spec-driven development with agents is already in `coding-agents/working_with_coding_agents.md`: page 2 links it.

Dropped: title, agenda, joke and thank-you slides.

## Phases (one commit each, review between)

1. This plan, both `index.md` files, empty page stubs with front matter and titles, `SUMMARY.md` entry. Check `properdocs build`.
2. Pages 1-3 (why, designing for change, readability).
3. Pages 4-5 (patterns).
4. Pages 6 and 7.1 (testing).
5. Pages 7.2-7.3 (refactoring, review), cross-links from Home and `python_programming_resources.md`, `CHANGES.md`.
