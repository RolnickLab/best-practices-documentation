# Writing Good Code

Software engineering practices for research code: design, readability, testing, refactoring
and review.

These pages are written for ML researchers without formal software engineering training. They
are the base for the lab's tech talks on advanced patterns: read them before attending.

**Yes, these recommendations are subjective** - They are tailored to the needs of our students and researchers.

## Our approach

Your code is part of your research result. It deserves the same care as your method, without
turning into a rulebook: every recommendation here is a trade-off, and "good enough" is a valid
target.

We recommend that you:

!!! info "Write for the reader"

    You and others read code far more often than you write it. Optimize for the next person who
    reads it, often future you.

!!! info "Design for change"

    Data, models and project direction will change. Structure your code so that a change stays local.

!!! info "Test what must not fail silently"

    Data loading, preprocessing and shapes deserve tests. Run a few integration tests before
    launching big jobs.

!!! info "Refactor as you go"

    "After the deadline" never comes. Improve the code you are working on, in small steps, and
    avoid rewriting from scratch.

!!! info "Get reviewed"

    Review by a more experienced developer is the fastest way to learn.

## Pages in this section

<!-- subpages -->
