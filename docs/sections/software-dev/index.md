# Writing Good Code

Software engineering practices for research code: readability, design, testing, refactoring
and review.

**Yes, these recommendations are subjective** - They are tailored to the needs of our lab's projects.

## Our approach

Your code is part of your research results. It deserves the same care as your methods and your papers.
This is not a rulebook: every recommendation here is a trade-off.

"Good enough" is a valid
target, but this target usually shifts as a project evolves.

!!! info "Write for the reader"

    We read a lot more code than we write. Optimize for reading and understanding the code.

!!! info "Design for change"

    Data, models and project direction **will** change. Structure your code so that it's easy to expand.

!!! info "Tests where they matter"

    Anything that is not allowed to fail silently deserves a test - the same goes for behaviors that are not allowed to change.
    Data loading, preprocessing and shapes. Create and run integration tests before launching big jobs.

!!! info "Refactor as you go"

    *"I'll do it after the deadline"* never happens. Continuously refactor the code in your project as it evolves, and
    avoid rewriting from scratch.

!!! info "Get reviewed"

    Review by a more experienced developer or researcher is the fastest and best way to learn.

!!! info "Best practices make agents better"

    Coding agents imitate the code they work in. Tests, types and linters help them validate their outputs.
    Everything in this section also improves what agents produce. See
    [Working with Coding Agents](../coding-agents/index.md).

!!! warning "Notice"

    Examples in this section are naive implementations for demonstration purposes only.

## Pages in this section

<!-- subpages -->
