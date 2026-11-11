---
description: which tasks to hand over and which model size to use.
---

# What to Delegate to Coding Agents

!!! info "Last reviewed: 2026-10"

    Tools and practices in this area can change quickly. Check the date before relying on specifics.

## Tasks

<div class="grid cards" markdown>

- :material-eye-check-outline:{ .lg .middle } **Delegate, then review**

    ______________________________________________________________________

    - Boilerplate, CLIs, parsers, glue scripts

    - Plotting code and small utility apps

    - Decoding errors, tracebacks and logs

    - Data wrangling and format conversions

    - Summarizing docs and papers

- :material-shield-check-outline:{ .lg .middle } **Delegate with a harness**

    ______________________________________________________________________

    - Refactors and library migrations (tests in place first)

    - Exploring an unfamiliar codebase ("where is X computed?")

    - Running and monitoring scripts and experiments

    - Tests, docstrings and docs (review them)

- :material-account-outline:{ .lg .middle } **Still your job**

    ______________________________________________________________________

    - The science, the methodology and the design decisions

    - Domain-critical and core research code

    - Anything you are learning

</div>

!!! warning "You own the code"

    You are responsible for all code in your project, whoever wrote it.

## Model size

| Model                            | Use for                                                               | Trade-off                                               |
| -------------------------------- | --------------------------------------------------------------------- | ------------------------------------------------------- |
| Small and fast                   | Known, repetitive tasks: boilerplate, simple implementations, renames | Needs more structure and guidance; cheaper              |
| Frontier, with extended thinking | Planning, deep analysis, niche domains, difficult refactors           | Needs less guidance; costs more money, quota and energy |

You do not need a frontier model to rename a variable.
