---
description: prompting, planning and verification practices.
---

# Working with Coding Agents

!!! info "Last reviewed: 2026-10"

    Tools and practices in this area can change quickly. Check the date before relying on specifics.

Follow these steps for any non-trivial task you give a coding agent.

Keep the agent in a supervised mode, where you approve its changes, rather than letting it run unattended.

## Step 1: Prepare your project

Software best practices matter more than ever: what makes a codebase easier for humans (modular
design, small functions, clear contracts) works even better for agents.

Agents also check their work against what your project provides. Before you start:

<div class="grid cards" markdown>

- :material-test-tube:{ .lg .middle } **Tests**

    ______________________________________________________________________

    - The agent runs them to verify its changes.

    - Agents tend to write poor tests, and sometimes
        edit or delete a failing test instead of fixing the code.

    - Write or carefully review tests yourself.

- :material-check-all:{ .lg .middle } **Quality tools**

    ______________________________________________________________________

    - Linters and type checkers (Ruff, Mypy) become pass/fail criteria for the agent.

    - The [lab templates](../templates/index.md) set these up for you.

- :material-file-document-outline:{ .lg .middle } **Specifications**

    ______________________________________________________________________

    - Type hints, function signatures, docstrings and clear interfaces between modules keep the
        agent consistent.

    - If all your models inherit from an abstract base class, an agent asked to
        add a model will usually follow the same structure.

- :material-source-commit:{ .lg .middle } **Clean git state**

    ______________________________________________________________________

    - Commit your work first, so you can revert anything the agent does.

</div>

If your project has none of these, start by adding tests for the code you are about to
change.

## Step 2: Write a precise prompt

Cover four things in every prompt:

| Principle     | What to include                                   |
| ------------- | ------------------------------------------------- |
| Prompt        | A clear, concise, precise request                 |
| Context       | Only the files, docs and data that matter         |
| Intent        | What you want and why, and what "done" looks like |
| Specification | Architecture, constraints, acceptance criteria    |

More context is not better. Irrelevant files make the agent worse.

=== "Bad"

    ```text
    Fix the bug.
    ```

=== "Also bad"

    ```text
    You are an elite ML researcher. Build me a benchmarking pipeline.
    Make no mistakes.
    ```

=== "Better"

    ```text
    `compute_ndvi()` in src/indices.py returns values above 1 for some tiles.
    Inputs are Sentinel-2 L2A reflectances (see data/README.md).
    Find the cause, and add a test in tests/test_indices.py that reproduces it.
    Do not change the function signature.
    ```

## Step 3: Ask the agent to ask you questions

!!! tip "The single most useful habit"

    Before any implementation, add to your prompt:

    ```text
    Before you start, ask me questions about anything unclear or ambiguous.
    ```

Answer them, and iterate until the task is clear to both of you.

## Step 4: Plan first, then work in small steps

Never send a large, complex request in one prompt. Split it into small steps, each with only
the input it needs, and review the plan before any code is written. Clear or compact the
agent's context between steps when it no longer needs the earlier ones.

For example, instead of "port our raster pipeline from raw GDAL to rasterio":

1. Analyse how GDAL is used in `tiling.py`.
2. Analyse how rasterio handles the same operations (point to its docs).
3. Map one to the other, and flag what does not translate.
4. Write a plan for the new module.
5. Clear the context, and have a fresh agent review the plan adversarially.
6. **You** review the plan.
7. Implement step 1 of the plan, run the tests, and stop.

## Step 5: Review, test and commit each step

After each step:

1. Read every line of the diff. If you cannot explain it, do not keep it.
2. Run the tests and quality tools (or have the agent run them as part of its loop).
3. Commit the step on its own, with a clear message. Small commits are quick to review and to
    revert when the agent goes wrong.

Then move to the next step of the plan.

## Further reading

- [Dexter Horthy: Everything We Got Wrong About Research-Plan-Implement](https://www.youtube.com/watch?v=YwZR6tc7qYg) (video)
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
