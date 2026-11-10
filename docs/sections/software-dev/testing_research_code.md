---
description: why and what to test in ML projects.
---

# Testing Research Code

Tests are often seen as a software development practice, not a research one. However,
research code is still software.

Here's a short guide on why research code needs tests, what to test, and how much is enough.

## Why research code needs tests

You may have heard these reasons to skip tests in ML projects:

| You may hear                                 | In practice                                                                                                |
| -------------------------------------------- | ---------------------------------------------------------------------------------------------------------- |
| ***"Research code is disposable"***          | It rarely is. It produces your results, and often becomes the base of your next project.                   |
| ***"ML is too complex to test"***            | You do not test what the model learns. You test the code around it: data loading, transformations, shapes. |
| ***"We're not doing software development"*** | Yes, you are! You write software that produces your scientific results.                                    |

A training pipeline can quickly feel like a [Rube Goldberg machine](https://en.wikipedia.org/wiki/Rube_Goldberg_machine).
Resetting and rerunning the whole machine after every change is a waste of time.
Tests are what allows you to check each part on its own:

<div class="grid cards" markdown>

- :material-wrench:{ .lg .middle } **Refactor without fear**

    ______________________________________________________________________

    Tests validate that the code still behaves the same after every change.

- :material-bug:{ .lg .middle } **Debug faster**

    ______________________________________________________________________

    A failing test points to one component, not to a whole pipeline.

- :material-rocket-launch:{ .lg .middle } **Launch big jobs with confidence**

    ______________________________________________________________________

    A crash after 10 hours on the cluster costs more than writing the test that would catch it.

</div>

Are tests hard to write? It depends on the state of your codebase (see
[Write code you can test](#write-code-you-can-test)). Like anything, they feel hard until you
have written a few.

## What a test is

A test checks that your code:

- Runs without error.
- Behaves as expected.
- Fails as expected, with a clear error on bad input.

Good tests are **quick**, **automated** and **reproducible**: same result on every run: fixed
random seeds, and no dependence on the network or on files on your machine.

Tests are not runtime checks, and you need both:

|         | Tests                                              | Runtime checks                                                  |
| ------- | -------------------------------------------------- | --------------------------------------------------------------- |
| When    | During development, before launching jobs          | At runtime, inside the job                                      |
| Goal    | Catch bugs in your code                            | Handle bad inputs, so the job stops clearly or continues safely |
| Example | A test checks that `normalize()` gives a zero mean | `normalize()` raises an error on an image with the wrong shape  |

## What to test in ML code

**You are not testing the trained model.** Checking its accuracy is evaluation, part of your
research. Testing model behavior (robustness, invariance) is usually only important for applied use cases and production systems.

You are testing the code that produces the model:

- **Data ingestion**: files load, with the expected bands, types and coordinates.
- **Data transformations**: normalization, augmentation, patch extraction.
- **Experiment and configuration management**: configs load and give the expected values.
- **Training and evaluation modules**: one training step runs, a metric gives the known answer on a
    tiny example. The model can drive the loss close to zero on one small batch, and every
    parameter that should train gets a gradient.
- Input and output **shapes**, **at every boundary** between components.
- **Results that must not change**: a seeded run on a tiny dataset gives a recorded value. See
    the [safety net](howto/refactoring.md#step-2-add-a-safety-net) in the refactoring guide.

Time is precious, so match the effort to the context:

| Context         | What to test                                                                                                                                                                                         |
| --------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Research**    | Unit tests for what cannot fail silently (preprocessing, data loading, shapes), for success and for failure. A handful of integration tests that confirm the pipeline works before running big jobs. |
| **Application** | As many tests as are useful, of every kind, for almost everything.                                                                                                                                   |

!!! info "Questions to ask yourself"

    - If your preprocessing silently produced wrong values, how long would it take until you noticed?
    - Before running your last big job, how did you check that the pipeline worked as expected?
    - Which behaviors of your code are not allowed to change? How do you protect them?

## Kinds of tests

<div class="grid cards" markdown>

- :material-hand-back-right:{ .lg .middle } **Manual tests**

    ______________________________________________________________________

    - You run the code yourself: in an interactive session, with a short test script, or with
        a reference job you rerun after big changes.

    - Better than nothing.

    - Slow to run and more error-prone.

- :material-puzzle:{ .lg .middle } **Unit tests**

    ______________________________________________________________________

    - Test one component in isolation, like a function or a class.

    - Quick to run and the easiest to write.

    - Do not check that the components work together.

    - More fragile to bigger changes in your code base.

- :material-link-variant:{ .lg .middle } **Integration tests**

    ______________________________________________________________________

    - Test components together, such as loading, preprocessing and training.

    - End-to-end tests cover a complete workflow.

    - Slower and harder to write.

    - More robust, and check that the codebase works as a whole.

</div>

To make manual tests faster:

- Use a subset of your dataset: less data, less time.
- Lower the number of epochs, the batch size and so on.
- Request fewer cluster resources: smaller jobs start sooner.

**One integration test that runs the whole pipeline on a tiny dataset covers most of your
codebase.** A single, well-designed integration test is often the most useful test in a research project.

Coverage tools report which lines your tests run. A high coverage does not mean your tests are good.

!!! warning "Coverage is not quality"

    Having good test coverage does not guarantee your code will be free of bugs or failures.
    Tests are only as good as their quality.

    You need to anticipate where, how and why your code base might fail in order to
    create good tests.

## Write code you can test

Tests often feel hard to write because of how the code is written. Take a `train(data_path)`
function that loads the data, creates the model, optimizer and loss, splits the data and runs
the training loop:

- You can only test it as a whole, so a failure does not tell you which part broke.
- Each test needs a real dataset and a real model, so it is slow and needs a lot of setup.

The principles from [Designing for Change](designing_for_change.md) make code testable:

- **Single responsibility:** a function that does one thing is tested with one input and
    one expected output.
- **Low coupling:** small functions and classes are tested on their own.
- **[Dependency injection](designing_for_change.md#inject-dependencies-in-as-arguments):** a
    function that receives its model and data can be tested with a tiny model and a few
    samples.

As you write code, think about how you will test it. The worked example in
[How to Refactor Research Code](howto/refactoring.md) turns this `train()` function into testable
components.

## With coding agents

- **Tests are part of the agent's harness.** The agent runs them to check its own changes. Without
    tests, it only checks that the code runs.
- **Agents make errors disappear.** Code that runs and produces nice plots can still be wrong.
    Tests on what must not fail silently catch these bugs. See
    [Silent bugs](../coding-agents/understanding_coding_agents.md#2-silent-bugs).
- **Write or review tests yourself.** Agents tend to write weak tests, and sometimes edit or
    delete a failing test instead of fixing the code. Check every change to `tests/` in the diff.

See [Prepare your project](../coding-agents/working_with_coding_agents.md#step-1-prepare-your-project).

## Further reading

- [How to Write Your First Tests](howto/first_tests.md): a step-by-step tutorial
- [Effective Python Testing With pytest](https://realpython.com/pytest-python-testing/) (Real Python)
- [Adding tests to a project](https://www.youtube.com/watch?v=ULxMQ57engo) (video)
- [Troubleshooting and testing](https://fullstackdeeplearning.com/course/2022/lecture-3-troubleshooting-and-testing/)
    (Full Stack Deep Learning, lecture 3): testing ML code and models, with a lab
