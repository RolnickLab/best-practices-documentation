---
description: what design patterns are, how to choose one, and the anti-patterns to avoid.
---

# Design Patterns

A design pattern is a known way to structure code to solve a recurring problem. It is not a
rule to follow, and not a library to install.

Patterns make a codebase easier to maintain and extend. They also give you a vocabulary: "add a
step to the pipeline" says more than "change the processing loop". But not every pattern fits
every problem.

The [Pattern Catalog](patterns/index.md) describes the patterns that are really useful for the problems most lab projects face.

## Start with the programming style

Before any pattern, choose how to organize the code at all:

| Style           | Use it when                                                                       | Example                                 |
| --------------- | --------------------------------------------------------------------------------- | --------------------------------------- |
| Procedural      | The goal is an action: run an algorithm or transform data in a series of steps    | A preprocessing script                  |
| Functional      | You want data that never changes once created, and functions without side effects | Transformations that return a new array |
| Object-oriented | You manage data and its state, or several implementations of the same task        | One `DataSource` class per file format  |

Immutable data cannot be modified by two processes at once, and a function that depends only on
its inputs is easy to test.

The styles mix well. A typical project uses classes for data sources and models, functions for
transformations, and a procedural script or function that wires them together.

## Three families of patterns

| Family     | Answers                             | In the catalog                                                     |
| ---------- | ----------------------------------- | ------------------------------------------------------------------ |
| Creational | How objects are created             | [Factory](patterns/factory.md)                                     |
| Structural | How objects are assembled           | [Bridge](patterns/bridge.md)                                       |
| Behavioral | How objects share work and interact | [Strategy](patterns/strategy.md), [Pipeline](patterns/pipeline.md) |

Research projects have recurring needs that map to these patterns:

- Organize processing into steps: Pipeline.
- Try different ways of doing the same thing: Strategy and Bridge.
- Change direction quickly, from a configuration: Factory.

## Patterns in practice

Books present patterns in clear-cut categories. Real code is messier:

- Several patterns live in the same codebase, often in the same class.
- Patterns are often partially implemented.
- Each pattern has many valid implementations.

You do not need to name a pattern to use it well. You need to recognize the problem it solves.

## Anti-patterns and code smells

An **anti-pattern** is a common solution that causes more problems than it solves. **Code
smells** are its symptoms, for example:

- A class family tree (see [Prefer composition to inheritance](designing_for_change.md#prefer-composition-to-inheritance)).
- An `if/elif` chain that grows with each new option (see [Complexity](writing_readable_code.md#2-complexity)).
- Long functions and long parameter lists.
- Duplicated code.

Linters such as `ruff`, and tools like `pylint` and `mypy` can flag many code smells for you.

## Choosing a pattern

1. **Start from the problem, not the solution.** Find what hurts first: a growing `if/elif`,
    duplicated code, a class you cannot test, class inheritance gone wild. Then look for a pattern that solves it.
2. **Avoid the golden hammer.** "If all you have is a hammer, everything looks like a nail."
    Using the same pattern for everything is itself an anti-pattern. It often comes from sunk
    cost: "I already know this tool so well!".
3. **There is no silver bullet.** No pattern solves everything, and each adds code and
    indirection.
4. **Good enough is fine.** A pattern pays off when the second or third case shows up. Knowing
    when to introduce one is part of [refactoring](refactoring_research_code.md).

## With coding agents

- **Agents know every pattern, but not your project.** They have seen thousands of factories and
    registries, and apply them readily without judging whether they fit. Expect abstract classes
    with a single implementation and layers nobody asked for. Choosing the pattern is your job.
- **Ask for the simplest version.** Write it in your instruction file: build the simplest thing
    that works, and ask before adding a class or abstraction. See
    [Writing Agent Instructions](../coding-agents/writing_agent_instructions.md).
- **Patterns make tasks precise.** "Add a `RegridStep` to the preprocessing pipeline" is a small,
    clear task, and agents follow a pattern well once it exists in the codebase.
- **Use the agent as a tutor.** Ask which patterns your code uses, why, and what the alternatives
    would cost, then check the answer against the catalog. See
    [Use the agent as a tutor](../coding-agents/learning_with_coding_agents.md#use-the-agent-as-a-tutor).

## Questions to ask yourself

- Which problem does this class or abstraction solve today?
- Do you use the same pattern everywhere because you know it well?
- Could you remove this abstraction without losing anything?

## Further reading

- [Classification of design patterns](https://refactoring.guru/design-patterns/classification)
    (refactoring.guru)
- [Code smells](https://refactoring.guru/refactoring/smells) (refactoring.guru)
- [Design patterns in Python](https://medium.com/@amirm.lavasani/design-patterns-in-python-a-series-f502b7804ae5)
    (article series)
- [ArjanCodes playlists](https://www.youtube.com/@ArjanCodes/playlists) (videos)
