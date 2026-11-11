---
description: add pytest to a project and write unit and integration tests.
---

# How to Write Your First Tests

In this tutorial, you write three tests for a small module:

1. A unit test, that checks a function gives the expected result.
2. A failure test, that checks a function rejects bad input.
3. An integration test, that checks functions work together.

You need a Python project managed with `uv`, and about 20 minutes. For why and what to test,
see [Testing Research Code](../testing_research_code.md).

!!! tip

    Write these first tests yourself, without a coding agent. You learn what a good test looks
    like by writing a few, and you need that knowledge to review the tests an agent writes.

## Step 1: Install pytest

[pytest](https://docs.pytest.org/en/stable/getting-started.html) is the most used testing
library in Python. It finds and runs your tests, and explains why they fail.

=== "Project from the lab-uv-template"

    The [lab-uv-template](../../templates/template_basic.md) already includes `pytest` in its
    `dev` dependency group, and a `tests/` folder. Your code lives in `src/core/`.

=== "Other project"

    Add `pytest` as a development dependency:

    ```bash
    uv add --dev pytest
    ```

    Create a `tests/` folder at the root of your repository. The examples import from
    `core`: replace it with the name of your package.

Check that `pytest` runs:

```bash
uv run pytest --version
```

## Step 2: Add the code to test

Create `src/core/preprocessing.py`, with three functions:

- `read_data()` reads one value per line from a file.
- `normalize()` scales a list of values to the range 0 to 1.
- `prepare_dataset()` reads values from a file, normalizes them and writes them to another file.

```python title="src/core/preprocessing.py"
from pathlib import Path


def read_data(input_path: Path) -> list[float]:
    """Read and prepare values"""
    values = [float(line) for line in input_path.read_text().splitlines()]
    return values


def normalize(values: list[float]) -> list[float]:
    """Scales values to the range 0 to 1."""
    if not values:
        raise ValueError("Cannot normalize an empty list")
    low = min(values)
    high = max(values)
    return [(value - low) / (high - low) for value in values]


def prepare_dataset(input_path: Path, output_path: Path) -> None:
    """Prepare the dataset by normalizing values.

    Example that represents a function that could import, orchestrate
    and execute multiple functions from across your project."""
    values = read_data(input_path)
    normalized = normalize(values=values)
    output_path.write_text("\n".join(str(value) for value in normalized))
```

## Step 3: Write a unit test

A unit test checks one function in isolation. Create `tests/test_preprocessing.py`:

```python title="tests/test_preprocessing.py"
from core.preprocessing import normalize


def test_normalize_scales_values_between_0_and_1() -> None:
    values = [10.0, 20.0, 30.0]

    result = normalize(values=values)

    assert result == [0.0, 0.5, 1.0]
```

The test follows three steps, separated by blank lines:

1. **Arrange:** create a small input, with a result you can compute by hand.
2. **Act:** call the function.
3. **Assert:** check the result with `assert`. For floating-point results that are not exact,
    compare with `pytest.approx`: `assert result == pytest.approx([0.1, 0.2])`.

pytest runs every function whose name starts with `test_`, in every file whose name starts
with `test_`. Run the tests:

```bash
uv run pytest
```

```text
tests/test_preprocessing.py .                                            [100%]

============================== 1 passed in 0.01s ===============================
```

## Step 4: Watch the test fail

A test that cannot fail protects nothing. Break the code on purpose: in `normalize()`, divide by
`high` instead of `high - low`.

```python title="src/core/preprocessing.py"
    return [(value - low) / high for value in values]
```

The code still runs and still returns values between 0 and 1. Run the tests again:

```text
>       assert result == [0.0, 0.5, 1.0]
E       assert [0.0, 0.33333...6666666666666] == [0.0, 0.5, 1.0]
E         At index 1 diff: 0.3333333333333333 != 0.5
...
FAILED tests/test_preprocessing.py::test_normalize_scales_values_between_0_and_1
```

pytest shows the line that failed and the values it got. Without the test, this bug would only
show up as slightly worse results, weeks later.

Undo the change, and check that the test passes again.

## Step 5: Test a failure

`normalize()` must reject an empty list with a clear error. Test that it raises the expected
error with `pytest.raises`. Add the import at the top of the test file, and the test at the end:

```python title="tests/test_preprocessing.py"
import pytest


def test_normalize_rejects_an_empty_list() -> None:
    with pytest.raises(ValueError, match="empty"):
        normalize(values=[])
```

The test fails if `normalize()` raises no error, or another error. `match` also checks the
error message.

## Step 6: Write an integration test

An integration test checks that functions work together. Here, `prepare_dataset()` reads a file,
calls `normalize()` and writes a file.

The test needs files, but must not depend on files on your machine. pytest gives each test that
asks for it a `tmp_path`: an empty temporary folder. Add the imports at the top of the test file,
and the test at the end.

```python title="tests/test_preprocessing.py"
from pathlib import Path

from core.preprocessing import prepare_dataset


def test_prepare_dataset_writes_normalized_values(tmp_path: Path) -> None:
    input_path = tmp_path / "raw.txt"
    output_path = tmp_path / "normalized.txt"
    input_path.write_text("10\n20\n30")

    prepare_dataset(input_path=input_path, output_path=output_path)

    lines = output_path.read_text().splitlines()
    assert len(lines) == 3
    assert all(0 <= float(line) <= 1 for line in lines)
```

Run all the tests:

```text
tests/test_preprocessing.py ...                                          [100%]

============================== 3 passed in 0.02s ===============================
```

With the bug from step 4, this integration test keeps passing: the file still has three values
between 0 and 1, but the wrong ones. Unit and integration tests catch different bugs.

On your project, the same kind of integration test runs your whole pipeline on a few samples,
before you launch a big job. It could look like this, with your own functions in place of
these:

```python title="tests/test_pipeline.py"
import math
from pathlib import Path

from core.data import load_dataset
from core.model import build_model
from core.training import train

# A few small files, committed with the tests
SAMPLE_DATA_DIR = Path(__file__).parent / "data"


def test_training_pipeline_runs_on_a_few_samples(tmp_path: Path) -> None:
    dataset = load_dataset(path=SAMPLE_DATA_DIR)
    model = build_model(num_classes=2)

    metrics = train(model=model, dataset=dataset, epochs=1, output_dir=tmp_path)

    assert (tmp_path / "checkpoint.pt").exists()
    assert math.isfinite(metrics["loss"])
```

It does not check that the model is good, only that data loading, model creation, training
and saving work together.

## Step 7: Run only the tests you need

As your test suite grows, these options save time:

| Command                                     | Runs                                      |
| ------------------------------------------- | ----------------------------------------- |
| `uv run pytest tests/test_preprocessing.py` | The tests in one file                     |
| `uv run pytest -k normalize`                | The tests with `normalize` in their name  |
| `uv run pytest -x`                          | All tests, and stops at the first failure |
| `uv run pytest -v`                          | All tests, with one line per test         |

## What to remember

- pytest finds and runs `test_` functions in `test_` files.
- A test arranges an input, acts on it and asserts on the result.
- A test must be able to fail: break the code once to check.
- `pytest.raises` tests failures, and `tmp_path` gives a test its own folder.
- Unit and integration tests catch different bugs.

## Next steps

- **Try it:** call `normalize(values=[5.0, 5.0])`. When all values are equal, `high - low` is
    0\. Decide what `normalize()` should do in that case, write a test for it, then change the
    code until the test passes.
- Add a test for the next function you write, before you use it in a job.
- Before your next refactor, add an integration test that runs your pipeline on a few samples.
    See [How to Refactor Research Code](refactoring.md).

## Further reading

- [Get started with pytest](https://docs.pytest.org/en/stable/getting-started.html) (pytest documentation)
- [Effective Python Testing With pytest](https://realpython.com/pytest-python-testing/) (Real Python)
- [Adding tests to a project](https://www.youtube.com/watch?v=ULxMQ57engo) (video)
