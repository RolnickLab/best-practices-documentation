---
description: why and when to refactor, and how to do it safely.
---

# Refactoring Research Code

Refactoring changes the structure of code, but every change in the code can also
introduce changes in its behavior, and even introduce bugs.

Tests and validations are the safeguards you need to ensure your project still works.

## Refactor, don't rewrite

Refactoring and rewriting are different processes:

|             | Rewriting                                                          | Refactoring                                        |
| ----------- | ------------------------------------------------------------------ | -------------------------------------------------- |
| How         | Development stops while the code is rewritten                      | The code keeps working while you change it         |
| When        | All at once, "when there is time"                                  | As needed, when a new requirement touches the code |
| Scope       | Everything, including needs that may never come                    | What you need now                                  |
| In practice | Rarely possible with research deadlines, and often a waste of time | Part of development, not a separate phase          |

!!! warning "Refactoring on its own never gets priority"

    A new experiment or feature always seems more important, until the project falls apart.
    Refactor the code you touch, as you touch it.

## Why refactor

<div class="grid cards" markdown>

- :material-speedometer:{ .lg .middle } **Keep development fast**

    ______________________________________________________________________

    Each change costs about as much as the last one, instead of more and more. See
    [Every change costs more than the last](why_code_quality_matters.md#every-change-costs-more-than-the-last).

- :material-bug:{ .lg .middle } **Find and fix bugs faster**

    ______________________________________________________________________

    Small parts, each with one job, are easier to test and to debug.

- :material-account-group:{ .lg .middle } **Let others build on your work**

    ______________________________________________________________________

    Readable, well-structured code can be reviewed, extended and reused, by others and by you.

</div>

## When to refactor

Refactor for a reason, such as:

- Code that keeps causing bugs.
- Code too complex to understand or change.
- A new feature that does not fit the existing code.
- [Code smells](design_patterns.md#anti-patterns-and-code-smells): duplicated code, long
    functions, growing `if/elif` chains.

If the problem is critical, refactor now. Otherwise, refactor when a new feature touches the same
code: leave code in a better state than you found it.

**Do not** refactor code you are about to delete, or exploration code that led nowhere. If it ain't broke, don't fix it.

## How to refactor safely

1. **Add a safety net first.** Before you change the code, make sure you can tell whether it
    still works. If it has no tests, start with a few integration tests: they check the behavior
    from the outside, so they keep working while the inside changes. See
    [Testing Research Code](testing_research_code.md).
2. **Change one thing at a time.** After each change, run the tests, and commit if they pass. If
    the next change goes wrong, it will be easier to revert it.
3. **Do not mix refactoring with new behavior.** Refactor first, commit, then add the new feature or
    fix the bug. When a test fails, you'll have a better idea what caused it.

The common techniques:

| Technique                     | When the code...                                | See                                                                                                |
| ----------------------------- | ----------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| Extract a function or a class | Does more than one thing                        | [SOLID, applied to an ML project](designing_for_change.md#solid-applied-to-an-ml-project)          |
| Simplify the logic            | Is deeply nested, or has long `if/elif` chains  | [Writing Readable Code](writing_readable_code.md)                                                  |
| Inject dependencies           | Creates its own components, and is hard to test | [Inject dependencies in as arguments](designing_for_change.md#inject-dependencies-in-as-arguments) |
| Move settings to a config     | Hardcodes paths and hyperparameters             | [Configuration Management](../templates/config_management.md)                                      |
| Apply a pattern               | Keeps needing the same kind of change           | [Pattern Catalog](patterns/index.md)                                                               |

For a step-by-step example, see [How to Refactor Research Code](howto/refactoring.md).

!!! info "Questions to ask yourself"

    - Which part of your code do you avoid touching? Why?
    - When you last modified your codebase, how did you know it still worked?
    - Are you dreading adding new features to your project because of the amount of work needed?

## With coding agents

- **A refactor is a task to delegate with a harness.** Write or review the safety net tests
    first: the agent checks its changes against them. See
    [What to Delegate to Coding Agents](../coding-agents/what_to_delegate.md).
- **Plan first, then work in small steps.** Ask the agent for a plan, review it, then have it
    implement one step at a time, with the tests run after each step. See
    [Plan first, then work in small steps](../coding-agents/working_with_coding_agents.md#step-4-plan-first-then-work-in-small-steps).
- **A refactor must not change behavior.** Check that the agent did not edit a test to make it
    pass, and that the diff does not sneak in new features.

## Further reading

- [How to Refactor Research Code](howto/refactoring.md): a worked example, step by step
- [Refactoring](https://refactoring.guru/refactoring) (refactoring.guru): code smells, and the
    techniques that fix them
- [Refactoring catalog](https://refactoring.com/catalog/) (Martin Fowler)
- [Refactoring data science code](https://www.youtube.com/watch?v=ka70COItN40&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    (ArjanCodes, video)
