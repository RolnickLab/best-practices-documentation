---
description: code as part of the research result, and what bad code costs you.
---

# Why Code Quality Matters

## Code is part of your scientific protocol

In research, code is often treated as a tool to get results. In ML research, the code is
an integral part of the result:

- ***"It works on my machine" is not reproducible science.*** Others must be able to run your
    code and get reproducible results.
- ***Unreadable code cannot be peer-reviewed.*** A mess of undocumented functions hides errors,
    from you and from reviewers.
- ***Changes in the code are likely to change the behavior of the code.*** If the behavior changes,
    expect the results to change too.

This is why ***"cleaning up the code after the submission"*** is a bad idea.

The cleaned or refactored code base could introduce changes to how your projects works
and ultimately affect your results (or worse, stop working altogether!).

Write it cleanly from the start, keep it clean and use tests to make sure your project
still works and behaves the way you expect it to.

## The costs of bad code

### 1. Technical debt

*"I'll clean it up after the deadline."* **You won't**: the next thing will start
right away.

When you'll want to reuse the code:

- You won't be able to recreate the environment, and you'll spend days fighting with dependencies.
- The code will fight you for every change you try to implement.
- You'll end up rewriting most of it, and lose weeks, if not more, getting back up to speed and running experiments.

**Keep the code you write today in a state you can reuse tomorrow.** Small improvements as you
go cost far less than a rewrite later.

### 2. Nobody else can work with it

Code that is hard to understand is hard to share. Collaborators cannot extend it, cannot
review it, and other people won't be able to build on your work.

Write code for the next person who reads it - this will also often be future you.

### 3. Every change costs more than the last

Building on top of bad code is a compounding problem. Each new model, dataset or data source
takes longer to add, and each bug is harder to find and fix, until extending the codebase becomes a
nightmare.

[Design for change](designing_for_change.md) and [refactor as you go](howto/refactoring.md)
to keep the cost of a change flat.

#### Quick word on what technical debt really is

Technical debt cannot be avoided - it's managed!

Technical debt is about making choices, setting priorities and managing them within a given scope.

Every shortcut is a loan: you move faster today, and you have to pay **interest** on every downstream change
that has to work around it. Paying back the **principal** means fixing the shortcut.

Debt comes in two kinds, and both are normal:

- **Deliberate:** you hardcode the parameters to test an idea before a deadline. You want to validate the ides before commiting to a full structure.
- **Accidental:** you did not know a better way at the time. You'll find out later, when making
    changes becomes painful.

What matters is how you handle it:

- **Tackle it on purpose.** A quick hack to test an idea is fine, as long as you know which
    parts of the code are shortcuts.
- **Write it down.** A `TODO` comment or a GitHub issue, so the shortcut is documented.
- **Pay it back before it compounds.** Fix a shortcut when the surrounding code starts to change,
    and before others build on top of it.
- **Delete what you no longer need.** Exploration code that led nowhere is not debt to repay - Dead code should be deleted (but still lives on in your git history).

Debt becomes a problem when exploratory code quietly turns into the building block of your foundation.

***There is nothing more permanent than a temporary solution***

## Code quality is not about production code

These are two different things:

- **Code quality** is about good programming practices: readable, testable, easy to change.
- **Production code** is about constraints and requirements:
    - **Functional:** specific features, like loading experiment parameters from config files.
    - **Non-functional:** security, performance, scalability.

A research project needs code quality from day one. It rarely needs to contend with
harsh production requirements.

## With coding agents

Agents make writing code fast. They do not make it cheap to own:

- **Building is cheap, maintaining is not.** Generated code still carries bugs and research
    debt, and you are the one who pays it back.
- **Bad code makes agents worse.** Agents imitate the codebase they work in. A messy codebase
    produces messier agent output, which makes the codebase messier still.
- **You own all the code in your project, whoever wrote it.** Agents need a plan
    (architecture), structure (best practices) and supervision. You provide all three, or the
    agent fails, sooner or later.
- **You cannot guide what you do not understand.** If you can't build it by yourself, you
    will struggle to steer an agent through it, and fail to notice when it goes wrong.

See [Understanding Coding Agents](../coding-agents/understanding_coding_agents.md) and
[Learning with Coding Agents](../coding-agents/learning_with_coding_agents.md).

## Questions to ask yourself

- Could a collaborator rerun your main experiment from your README alone?
- Could you reuse this code in your next project without rewriting it?
- If you make a change in your project, how do you know your results didn't change?

## Further reading

- [The Pragmatic Programmer](https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/)
    (book): one of the most accessible books on becoming a better developer
- [Technical Debt Quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html)
    (Martin Fowler): deliberate and accidental debt, prudent and reckless
- [Designing Data-Intensive Applications](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/)
    (book)
- [My MLOps journey](https://www.the-odd-dataguy.com/en/blog/2023/03/05/my_mlops_journey/#crafting-the-future-joining-an-ml-platform-team):
    production machine learning at Ubisoft
