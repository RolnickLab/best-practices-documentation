---
description: code as part of the research result, and what bad code costs you.
---

# Why Code Quality Matters

## Code is part of your scientific protocol

In research, code is often treated as ***just a tool*** to get results. In ML research, the code is
an integral part of the results:

<div class="grid cards" markdown>

- :material-repeat:{ .lg .middle } **"It works on my machine" is not reproducible science**

    ______________________________________________________________________

    Others must be able to run your code and get reproducible results.

- :material-account-search:{ .lg .middle } **Unreadable code cannot be peer-reviewed**

    ______________________________________________________________________

    A mess of undocumented functions hides errors, from you and from reviewers.

- :material-source-branch:{ .lg .middle } **Changes in the code change its behavior**

    ______________________________________________________________________

    If the behavior changes, expect the results to change too.

</div>

This is why ***"cleaning up the code after the submission"*** is a bad idea.

The cleaned or refactored code base could introduce changes to how your project works
internally, and ultimately affect your results (or worse, stop working altogether!).

Write it cleanly from the start, keep it clean and use tests to make sure your project
still works and behaves the way you expect it to.

!!! info "Questions to ask yourself"

    - Could a collaborator rerun your main experiment from your README alone?
    - Could you reuse your code base, without a major refactor, as a component in your new project?
    - If you make a change in your project, how do you know your results didn't change?

## The costs of bad code

### Technical debt

*"I'll clean it up after the deadline..."*

**No, you probably won't, and even then, that's a bad idea**.

The next project/publication/semester will start soon after, and the free time you
thought you'd have will disappear into the next item on your to-do list.

And then, when you want to reuse the code:

- You'll have trouble recreating the environment, and you'll spend days fighting with dependencies.
- The code will fight you for every change you try to implement.
- You'll end up rewriting most of it, and lose weeks, if not more, getting back up to speed and running experiments.

**Keep the code you write today in a state you can reuse tomorrow.** Small improvements as you
go cost far less than a rewrite later.

!!! info "What technical debt really is"

    **Technical debt cannot be avoided - it's managed!**

    Technical debt is about making choices, setting priorities and managing them within a given scope.

    It can take many forms, but it's generally shortcuts we take while writing code.

    Every shortcut is a loan: you move faster today, but you'll have to pay **interest** on every downstream change
    that has to work around it. To pay back the loan, you have to fix and refactor the shortcut.

    **Debt comes in two kinds, and both are normal:**

    - **Deliberate:** you hardcoded a training loop to test an idea before a deadline. You wanted to validate the idea before committing to a full implementation.
    - **Accidental:** you did not know a better way to do it at the time. You'll find out later, when making
        changes becomes painful.

    **What matters is how you handle it:**

    - **Tackle it on purpose.** A quick hack to test an idea is fine, as long as you know which
        parts of the code are shortcuts.
    - **Write it down.** A `TODO` comment or a GitHub issue, so the shortcut is documented.
    - **Pay it back before it compounds.** Fix a shortcut when the surrounding code starts to change,
        and before others build on top of it.
    - **Delete what you no longer need.** Exploration code that led nowhere is not debt to repay.
        It will still live on in your git history if you need it again.

!!! warning "Temporary code becomes permanent"

    There is nothing more permanent than a temporary solution.

    Debt becomes a problem when exploratory code quietly turns into the core foundation of your project.

### Nobody else can work with it

Code that is hard to understand is hard to share. Collaborators cannot extend it, cannot
review it, and other people won't be able to build on your work.

Write code for the next person who reads it - this person will often be you!

### Every change costs more than the last

Building on top of bad code is a compounding problem. Each new model, dataset or training loop
takes longer to add, and each bug is harder to find and fix, until extending the codebase becomes a
nightmare.

<figure class="line-chart">
<svg viewBox="0 0 680 300" role="img" aria-labelledby="effort-chart-title effort-chart-desc">
<title id="effort-chart-title">Effort per change, over the life of a project</title>
<desc id="effort-chart-desc">Conceptual chart. For quick and dirty code, effort per change starts lowest, then grows exponentially over time. For thoughtful and clean code, it starts higher, then stays almost flat. The lines cross early in the project.</desc>
<line class="baseline" x1="40" y1="270" x2="660" y2="270"/>
<text class="axis-label" x="350" y="294" text-anchor="middle">Time</text>
<text class="axis-label" transform="translate(18 150) rotate(-90)" text-anchor="middle">Effort per change</text>
<polyline class="series-2" points="40.0,251.5 52.9,250.1 65.8,248.7 78.8,247.1 91.7,245.5 104.6,243.8 117.5,242.1 130.4,240.3 143.3,238.4 156.2,236.4 169.2,234.4 182.1,232.2 195.0,230.0 207.9,227.7 220.8,225.2 233.8,222.7 246.7,220.0 259.6,217.3 272.5,214.4 285.4,211.4 298.3,208.3 311.2,205.1 324.2,201.7 337.1,198.1 350.0,194.4 362.9,190.6 375.8,186.6 388.8,182.4 401.7,178.1 414.6,173.5 427.5,168.8 440.4,163.8 453.3,158.7 466.2,153.3 479.2,147.7 492.1,141.9 505.0,135.8 517.9,129.5 530.8,122.9 543.8,116.0 556.7,108.8 569.6,101.3 582.5,93.5 595.4,85.4 608.3,76.9 621.2,68.1 634.2,58.9 647.1,49.3 660.0,39.2"/>
<polyline class="series-1" points="40.0,225.7 52.9,225.3 65.8,224.8 78.8,224.4 91.7,224.0 104.6,223.6 117.5,223.2 130.4,222.7 143.3,222.3 156.2,221.9 169.2,221.5 182.1,221.0 195.0,220.6 207.9,220.2 220.8,219.8 233.8,219.3 246.7,218.9 259.6,218.5 272.5,218.1 285.4,217.7 298.3,217.2 311.2,216.8 324.2,216.4 337.1,216.0 350.0,215.5 362.9,215.1 375.8,214.7 388.8,214.3 401.7,213.8 414.6,213.4 427.5,213.0 440.4,212.6 453.3,212.2 466.2,211.7 479.2,211.3 492.1,210.9 505.0,210.5 517.9,210.0 530.8,209.6 543.8,209.2 556.7,208.8 569.6,208.3 582.5,207.9 595.4,207.5 608.3,207.1 621.2,206.7 634.2,206.2 647.1,205.8 660.0,205.4"/>
<text class="direct-label" x="644" y="45.2" text-anchor="end">Quick and dirty code</text>
<text class="direct-label" x="660" y="235.4" text-anchor="end">Good architecture and clean code</text>
</svg>
</figure>

[Design for change](designing_for_change.md) and [refactor as you go](refactoring_research_code.md)
to keep the cost of a change flat.

## Code quality is not about production code

These are two different concepts:

|                              | Code quality                       | Production code                                                                                                                      |
| ---------------------------- | ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ |
| What it's about              | Good programming practices         | Constraints and requirements                                                                                                         |
| What it looks like           | Readable, testable, easy to change | **Functional**: specific features, like loading parameters from config files. **Non-functional**: security, performance, scalability |
| A research project needs it? | From day one                       | Rarely, at least until its scope makes it necessary                                                                                  |

## With coding agents

Agents make writing code fast. They do not make it cheap to own:

- **Building is cheap, maintaining is not.** Generated code still carries bugs and technical
    debt, and you're the one footing the bill.
- **Bad code makes agents worse.** Agents imitate the codebase they work in. A messy codebase
    produces messier agent output, which makes the codebase messier still.
- **You own all the code in your project, whoever wrote it.** Agents need a plan
    (architecture), structure (best practices) and supervision. You provide all three, or the
    agent fails, sooner or later.
- **You cannot guide what you do not understand.** If you can't build it by yourself, you
    will struggle to steer an agent through it, and fail to notice when it goes wrong.

See [Understanding Coding Agents](../coding-agents/understanding_coding_agents.md) and
[Learning with Coding Agents](../coding-agents/learning_with_coding_agents.md).

## Further reading

- [The Pragmatic Programmer](https://pragprog.com/titles/tpp20/the-pragmatic-programmer-20th-anniversary-edition/)
    (book): one of the most accessible books on becoming a better developer
- [Technical Debt Quadrant](https://martinfowler.com/bliki/TechnicalDebtQuadrant.html)
    (Martin Fowler): deliberate and accidental debt, prudent and reckless
- [Designing Data-Intensive Applications](https://www.oreilly.com/library/view/designing-data-intensive-applications/9781491903063/)
    (book)
- [My MLOps journey](https://www.the-odd-dataguy.com/en/blog/2023/03/05/my_mlops_journey/#crafting-the-future-joining-an-ml-platform-team):
    production machine learning at Ubisoft
