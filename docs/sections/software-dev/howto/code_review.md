---
description: automated checks, pull requests and peer review.
---

# How to Get Your Code Reviewed

Review by a more experienced developer or researcher is the fastest way to learn to write good
code. This guide shows how to prepare your code for review, ask for one, and give one.

## Step 1: Let the tools do the first review

Linters and formatters are not there to make your code pretty. They are the first review, run
as you write:

- **Formatters** make all the code look the same, so readers focus on what it does.
- **Linters** flag common mistakes and complexity: unused variables, bare `except`, functions
    that do too much.
- **Type checkers** catch wrong types before you run the code.

The [lab templates](../../templates/index.md) set these up with
[pre-commit](https://pre-commit.com/), which runs them on every commit. Install the hooks once
per clone:

```bash
uv run pre-commit install
```

To run them on the whole project, such as before opening a pull request:

```bash
uv run pre-commit run --all-files
```

For the tools themselves, see
[Quality assurance and code quality tools](../../python/python_programming_resources.md#quality-assurance-and-code-quality-tools).
Configure your IDE to run the same tools as you type.

Fix what the tools report before asking for a review: a reviewer's time is better spent on the
design than on formatting.

## Step 2: Open a small pull request

Work on a branch, and open a pull request (PR) to merge it into `main`. See
[GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow).

**Keep each pull request small, and about one thing.** A reviewer reads 100 lines carefully, and
skims 1000. Split a large change into several PRs: the refactor first, then the new feature.

In the description, say:

- What the change does, and why.
- How you tested it.
- What you want the reviewer to look at.

For commit and branch rules, see
[Rules to live by](../../python/python_programming_resources.md#rules-to-live-by).

## Step 3: Ask for a review

Ask a more experienced lab member, and ask specific questions: "Is this the right place for
the normalization?" gets a better answer than "Does this look OK?".

Treat comments as advice on the code, not a judgment of you. When you disagree, say why: the
discussion is where you learn the most. Push the fixes as new commits on the same branch.

## Step 4: Review others' code

Reviewing is the other half of learning. When you review:

- Read the description first, then the tests, then the code.
- Focus on what the tools cannot check: correctness, design, naming, missing tests.
- Ask questions instead of giving orders: "What happens if the list is empty?"
- Explain why: link the page or the principle behind a comment.
- Say what is good, too.

!!! Info "Questions to ask yourself"

    - When did someone last read your code?
    - Could a reviewer understand your last pull request without asking you?
    - Do your pre-commit hooks run on every commit, or did you skip them?

## With coding agents

- **Linters and type checkers are the agent's pass/fail criteria.** The agent runs them to
    check its own changes, so the same setup reviews your code and the agent's.
- **Read every line of an agent's diff.** Generated code gets the same review standard as
    yours: if you cannot explain a line, do not keep it. See
    [Review, test and commit each step](../../coding-agents/working_with_coding_agents.md#step-5-review-test-and-commit-each-step).
- **An agent can be a first reviewer.** Ask it to review your code before a person does, and
    to explain what it would change and why. It does not replace a human review. See
    [Learning with Coding Agents](../../coding-agents/learning_with_coding_agents.md).

## Further reading

- [How to do a code review](https://google.github.io/eng-practices/review/reviewer/) (Google
    engineering practices)
- [Python Code Quality: Best Practices and Tools](https://realpython.com/python-code-quality/) (Real Python)
