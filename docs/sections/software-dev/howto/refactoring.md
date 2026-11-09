---
description: improve existing code in small, tested steps.
---

# How to Refactor Research Code

Refactoring changes the structure of code without changing what it does. This guide shows when
to refactor, and how, with a worked example.

!!! Warning "Notice"

    Examples in this section are naive implementations for demonstration purposes only.

## Refactor, don't rewrite

Refactoring and rewriting are different processes:

|             | Rewriting                                                          | Refactoring                                        |
| ----------- | ------------------------------------------------------------------ | -------------------------------------------------- |
| How         | Development stops while the code is rewritten                      | The code keeps working while you change it         |
| When        | All at once, "when there is time"                                  | As needed, when a new requirement touches the code |
| Scope       | Everything, including needs that may never come                    | What you need now                                  |
| In practice | Rarely possible with research deadlines, and often a waste of time | Part of development, not a separate phase          |

**Refactoring on its own never gets priority.** A new experiment or feature always seems more
important, until the project falls apart. Refactor the code you touch, as you touch it.

The goal is to keep development fast: code that is readable, and quick to change and debug.

## Step 1: Find the problem

Refactor for a reason, such as:

- Code that keeps causing bugs.
- Code too complex to understand or change.
- A new feature that does not fit the existing code.

If the problem is critical, refactor now. Otherwise, refactor when a new feature touches the same
code.

Take this class. It looks convenient: give it a path, and it does the rest.

```python title="src/core/training.py"
from pathlib import Path

import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from torch import nn


class DataProcessorAndTrainer:
    def __init__(self, filepath: Path) -> None:
        self.filepath = filepath
        self.model = nn.Linear(in_features=10, out_features=1)

    def process_and_train(self) -> float:
        data = pd.read_csv(self.filepath)
        x = torch.tensor(data.drop(columns="target").values, dtype=torch.float32)
        y = torch.tensor(data["target"].values, dtype=torch.float32).view(-1, 1)
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)
        criterion = nn.MSELoss()
        optimizer = torch.optim.Adam(self.model.parameters())
        for _ in range(10):
            optimizer.zero_grad()
            outputs = self.model(x_train)
            loss = criterion(outputs, y_train)
            loss.backward()
            optimizer.step()
        with torch.no_grad():
            test_loss = criterion(self.model(x_test), y_test).item()
        return test_loss

    def save_model(self, model_path: Path) -> None:
        torch.save(self.model.state_dict(), model_path)
```

Its problems:

- **Too many responsibilities:** `process_and_train()` loads the data, splits it, creates the
    loss and optimizer, trains and evaluates.
- **High coupling:** it is tied to a CSV file, a linear model, the MSE loss and the Adam
    optimizer. Trying another loss means editing the class.
- **Hard to test:** each test needs a CSV file and a full training run. When it fails, you do
    not know which part broke.

Orchestration itself is fine: something has to run the steps in order. The problem is a class
that both creates its components and runs all the work.

## Step 2: Add a safety net

Before you change the code, make sure you can tell whether it still works. If it has no tests,
start with a few targeted integration tests: they check the behavior from the outside, so they
keep working while the inside changes.

```python title="tests/test_training.py"
import math
from pathlib import Path

import numpy as np
import pandas as pd

from core.training import DataProcessorAndTrainer


def test_training_runs_and_saves_the_model(tmp_path: Path) -> None:
    data_path = tmp_path / "data.csv"
    model_path = tmp_path / "model.pth"
    rng = np.random.default_rng(seed=0)
    data = pd.DataFrame(rng.normal(size=(20, 10)))
    data["target"] = rng.normal(size=20)
    data.to_csv(data_path, index=False)

    processor = DataProcessorAndTrainer(filepath=data_path)
    loss = processor.process_and_train()
    processor.save_model(model_path=model_path)

    assert math.isfinite(loss)
    assert model_path.exists()
```

Run it, and check that it passes before you change anything. New to tests? See
[How to Write Your First Tests](first_tests.md).

## Step 3: Refactor in small steps

Change one thing at a time. After each change, run the tests, and commit if they pass: if the
next change goes wrong, you can go back.

### Extract the data preparation

The first lines of `process_and_train()` turn a table into training and test tensors. Move them
into their own function:

```python title="src/core/training.py"
def preprocess(
    data: pd.DataFrame,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """Splits the data into features and target, then into train and test sets."""
    x = torch.tensor(data.drop(columns="target").values, dtype=torch.float32)
    y = torch.tensor(data["target"].values, dtype=torch.float32).view(-1, 1)
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)
    return x_train, x_test, y_train, y_test


class DataProcessorAndTrainer:
    ...

    def process_and_train(self) -> float:
        data = pd.read_csv(self.filepath)
        x_train, x_test, y_train, y_test = preprocess(data=data)
        ...  # Training and evaluation, unchanged
```

`preprocess()` receives a `DataFrame`, not a path: a test can give it a small table, with no
file. The class still behaves the same, and the safety net still passes.

### Extract the training, and inject its dependencies

The rest of `process_and_train()` creates a loss and an optimizer, trains and evaluates. Move
the training and evaluation into a class that **receives** the model, loss and optimizer,
instead of creating them:

```python title="src/core/training.py"
class ModelTrainer:
    """Trains and evaluates any model, with the loss and optimizer it receives."""

    def __init__(
        self, model: nn.Module, criterion: nn.Module, optimizer: torch.optim.Optimizer
    ) -> None:
        self.model = model
        self.criterion = criterion
        self.optimizer = optimizer

    def train(self, x_train: torch.Tensor, y_train: torch.Tensor, epochs: int) -> None:
        for _ in range(epochs):
            self.optimizer.zero_grad()
            loss = self.criterion(self.model(x_train), y_train)
            loss.backward()
            self.optimizer.step()

    def evaluate(self, x_test: torch.Tensor, y_test: torch.Tensor) -> float:
        with torch.no_grad():
            return float(self.criterion(self.model(x_test), y_test).item())
```

`process_and_train()` now creates the components and passes them in:

```python title="src/core/training.py"
    def process_and_train(self) -> float:
        data = pd.read_csv(self.filepath)
        x_train, x_test, y_train, y_test = preprocess(data=data)
        trainer = ModelTrainer(
            model=self.model,
            criterion=nn.MSELoss(),
            optimizer=torch.optim.Adam(self.model.parameters()),
        )
        trainer.train(x_train=x_train, y_train=y_train, epochs=10)
        return trainer.evaluate(x_test=x_test, y_test=y_test)
```

- `ModelTrainer` works with any model, loss and optimizer: this is
    [dependency injection](../designing_for_change.md#inject-dependencies-in-as-arguments).
- Training and evaluation are separate methods, each with one job.
- The number of epochs is now an argument, instead of a number hidden in the loop.

The safety net still passes.

### Give the orchestrator a clear job

The class no longer processes data or trains: `preprocess()` and `ModelTrainer` do. It only
runs the steps in order, so its names no longer match its job. It also still creates the model,
loss and optimizer, so trying another loss still means editing it:

| Before                                        | After                                | Why                                                                             |
| --------------------------------------------- | ------------------------------------ | ------------------------------------------------------------------------------- |
| `DataProcessorAndTrainer`                     | `Experiment`                         | The class describes one experiment: its data, components and settings.          |
| `process_and_train()`                         | `run()`                              | The method runs the experiment, step by step.                                   |
| `save_model()`, called separately             | Last step of `run()`                 | Every run saves its model, so callers no longer have to remember a second call. |
| Model, loss and optimizer created inside      | `model`, `criterion` and `optimizer` | Swap any of them without editing the class.                                     |
| `filepath`, and `epochs=10` inside the method | `data_path` and `epochs`             | Settings become arguments, visible where the experiment is created.             |

```python title="src/core/training.py"
class Experiment:
    """Runs one experiment, with the components it receives."""

    def __init__(
        self,
        data_path: Path,
        model: nn.Module,
        criterion: nn.Module,
        optimizer: torch.optim.Optimizer,
        epochs: int,
    ) -> None:
        self.data_path = data_path
        self.model = model
        self.criterion = criterion
        self.optimizer = optimizer
        self.epochs = epochs

    def run(self, model_path: Path) -> float:
        data = pd.read_csv(self.data_path)
        x_train, x_test, y_train, y_test = preprocess(data=data)
        trainer = ModelTrainer(
            model=self.model, criterion=self.criterion, optimizer=self.optimizer
        )
        trainer.train(x_train=x_train, y_train=y_train, epochs=self.epochs)
        test_loss = trainer.evaluate(x_test=x_test, y_test=y_test)
        torch.save(self.model.state_dict(), model_path)
        return test_loss
```

The optimizer is built from the model's parameters, so the model is injected too. A script now
creates the components, and passes them in:

```python title="scripts/train.py"
from pathlib import Path

import torch
from torch import nn

from core.training import Experiment

NUM_FEATURES = 10

model = nn.Linear(in_features=NUM_FEATURES, out_features=1)
experiment = Experiment(
    data_path=Path("data/train.csv"),
    model=model,
    criterion=nn.MSELoss(),
    optimizer=torch.optim.Adam(model.parameters()),
    epochs=10,
)
test_loss = experiment.run(model_path=Path("model.pth"))
```

To try another loss, you now change one line in this script, not `Experiment` or the training
code. The test size, `0.2` in `preprocess()`, becomes a named constant at the top of the module:

```python title="src/core/training.py"
TEST_SIZE = 0.2
```

The safety net calls the old names, so update it. Only the code it calls changes:

1. **Imports:** import `Experiment` instead of `DataProcessorAndTrainer`, and import `torch` and
    `nn` to create the components.
2. **Act:** replace the three calls (`DataProcessorAndTrainer(...)`, `process_and_train()` and
    `save_model()`) with the creation of the components, the `Experiment` and one call to
    `run()`.

The "arrange" and "assert" parts do not change: the test still checks the same behavior. The
changed lines are highlighted:

```python title="tests/test_training.py" hl_lines="6 7 9 20-28"
import math
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from torch import nn

from core.training import Experiment


def test_training_runs_and_saves_the_model(tmp_path: Path) -> None:
    data_path = tmp_path / "data.csv"
    model_path = tmp_path / "model.pth"
    rng = np.random.default_rng(seed=0)
    data = pd.DataFrame(rng.normal(size=(20, 10)))
    data["target"] = rng.normal(size=20)
    data.to_csv(data_path, index=False)

    model = nn.Linear(in_features=10, out_features=1)
    experiment = Experiment(
        data_path=data_path,
        model=model,
        criterion=nn.MSELoss(),
        optimizer=torch.optim.Adam(model.parameters()),
        epochs=10,
    )
    loss = experiment.run(model_path=model_path)

    assert math.isfinite(loss)
    assert model_path.exists()
```

Run it: if it passes, the refactor kept the behavior the test protects.

### Further steps

The script still hardcodes its settings: the data path, the number of epochs, the choice of
loss. Move them to a configuration file that the script reads to build the experiment. Trying a
new setting then means editing a config, not code, and each run can record the settings it used.
The [lab-uv-template](https://github.com/RolnickLab/lab-uv-template) sets this up for you: see
[Configuration Management](../../templates/config_management.md).

### Other techniques

On other code, the next steps could be to simplify the logic (see
[Writing Readable Code](../writing_readable_code.md)), or to apply a pattern if one fits (see
the [Pattern Catalog](../patterns/index.md)).

### The result

=== "Before"

    ```python title="src/core/training.py"
    from pathlib import Path

    import pandas as pd
    import torch
    from sklearn.model_selection import train_test_split
    from torch import nn


    class DataProcessorAndTrainer:
        def __init__(self, filepath: Path) -> None:
            self.filepath = filepath
            self.model = nn.Linear(in_features=10, out_features=1)

        def process_and_train(self) -> float:
            data = pd.read_csv(self.filepath)
            x = torch.tensor(data.drop(columns="target").values, dtype=torch.float32)
            y = torch.tensor(data["target"].values, dtype=torch.float32).view(-1, 1)
            x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)
            criterion = nn.MSELoss()
            optimizer = torch.optim.Adam(self.model.parameters())
            for _ in range(10):
                optimizer.zero_grad()
                outputs = self.model(x_train)
                loss = criterion(outputs, y_train)
                loss.backward()
                optimizer.step()
            with torch.no_grad():
                test_loss = criterion(self.model(x_test), y_test).item()
            return test_loss

        def save_model(self, model_path: Path) -> None:
            torch.save(self.model.state_dict(), model_path)
    ```

=== "After"

    ```mermaid
    flowchart LR
        script["scripts/train.py"] -- model, loss, optimizer --> Experiment
        Experiment -- data --> preprocess
        Experiment -- model, loss, optimizer --> ModelTrainer
    ```

    ```python title="src/core/training.py"
    from pathlib import Path

    import pandas as pd
    import torch
    from sklearn.model_selection import train_test_split
    from torch import nn

    TEST_SIZE = 0.2


    def preprocess(
        data: pd.DataFrame,
    ) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
        """Splits the data into features and target, then into train and test sets."""
        x = torch.tensor(data.drop(columns="target").values, dtype=torch.float32)
        y = torch.tensor(data["target"].values, dtype=torch.float32).view(-1, 1)
        x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=TEST_SIZE)
        return x_train, x_test, y_train, y_test


    class ModelTrainer:
        """Trains and evaluates any model, with the loss and optimizer it receives."""

        def __init__(
            self, model: nn.Module, criterion: nn.Module, optimizer: torch.optim.Optimizer
        ) -> None:
            self.model = model
            self.criterion = criterion
            self.optimizer = optimizer

        def train(self, x_train: torch.Tensor, y_train: torch.Tensor, epochs: int) -> None:
            for _ in range(epochs):
                self.optimizer.zero_grad()
                loss = self.criterion(self.model(x_train), y_train)
                loss.backward()
                self.optimizer.step()

        def evaluate(self, x_test: torch.Tensor, y_test: torch.Tensor) -> float:
            with torch.no_grad():
                return float(self.criterion(self.model(x_test), y_test).item())


    class Experiment:
        """Runs one experiment, with the components it receives."""

        def __init__(
            self,
            data_path: Path,
            model: nn.Module,
            criterion: nn.Module,
            optimizer: torch.optim.Optimizer,
            epochs: int,
        ) -> None:
            self.data_path = data_path
            self.model = model
            self.criterion = criterion
            self.optimizer = optimizer
            self.epochs = epochs

        def run(self, model_path: Path) -> float:
            data = pd.read_csv(self.data_path)
            x_train, x_test, y_train, y_test = preprocess(data=data)
            trainer = ModelTrainer(
                model=self.model, criterion=self.criterion, optimizer=self.optimizer
            )
            trainer.train(x_train=x_train, y_train=y_train, epochs=self.epochs)
            test_loss = trainer.evaluate(x_test=x_test, y_test=y_test)
            torch.save(self.model.state_dict(), model_path)
            return test_loss
    ```

    ```python title="scripts/train.py"
    from pathlib import Path

    import torch
    from torch import nn

    from core.training import Experiment

    NUM_FEATURES = 10

    model = nn.Linear(in_features=NUM_FEATURES, out_features=1)
    experiment = Experiment(
        data_path=Path("data/train.csv"),
        model=model,
        criterion=nn.MSELoss(),
        optimizer=torch.optim.Adam(model.parameters()),
        epochs=10,
    )
    test_loss = experiment.run(model_path=Path("model.pth"))
    ```

## Step 4: Test the new parts

Each part can now be tested on its own. `ModelTrainer` receives its model, so a test can give it
a tiny one, with no file and no dataset:

```python title="tests/test_trainer.py"
import torch
from torch import nn

from core.training import ModelTrainer


def test_trainer_reduces_the_loss() -> None:
    torch.manual_seed(0)
    x = torch.randn(32, 3)
    y = x.sum(dim=1, keepdim=True)
    model = nn.Linear(in_features=3, out_features=1)
    trainer = ModelTrainer(
        model=model,
        criterion=nn.MSELoss(),
        optimizer=torch.optim.SGD(model.parameters(), lr=0.1),
    )
    loss_before = trainer.evaluate(x_test=x, y_test=y)

    trainer.train(x_train=x, y_train=y, epochs=20)

    assert trainer.evaluate(x_test=x, y_test=y) < loss_before
```

Before the refactor, this test was not possible: the model, loss and optimizer were created
inside the class.

## With coding agents

- **A refactor is a task to delegate with a harness.** Write or review the safety net tests
    first: the agent checks its changes against them. See
    [What to Delegate to Coding Agents](../../coding-agents/what_to_delegate.md).
- **Plan first, then work in small steps.** Ask the agent for a plan, review it, then have it
    apply one step at a time, with the tests run after each. See
    [Plan first, then work in small steps](../../coding-agents/working_with_coding_agents.md#step-4-plan-first-then-work-in-small-steps).

## Further reading

- [Refactoring](https://refactoring.guru/refactoring) (refactoring.guru): code smells, and the
    techniques that fix them
- [Refactoring data science code](https://www.youtube.com/watch?v=ka70COItN40&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    (ArjanCodes, video)
- [Refactoring code to make testing easier](https://www.youtube.com/watch?v=NI5IGAim8XU) (video)
