---
description: Strategy, Bridge, Pipeline and Factory, with ML examples and when not to use them.
---

# Pattern Catalog

The patterns we use most in the lab. For what patterns are and how to choose one, see
[Design Patterns](design_patterns.md).

| Pattern               | Family     | Solves                                            | ML example                     |
| --------------------- | ---------- | ------------------------------------------------- | ------------------------------ |
| [Strategy](#strategy) | Behavioral | Several interchangeable ways to do one task       | Data sources, normalizations   |
| [Bridge](#bridge)     | Structural | One class per combination of choices              | Trainer, data source and model |
| [Pipeline](#pipeline) | Behavioral | A chain of processing steps you reorder and tweak | Climate data preprocessing     |
| [Factory](#factory)   | Creational | Creating the right objects from a configuration   | Models, optimizers, losses     |

## Strategy

**Problem:** there are several ways to do the same task, and you want to pick one without an
`if/elif` chain.

**Solution:** define an **interface**: the methods every way must provide, with their arguments
and return types. Each way implements it. The code that uses a strategy only calls the
interface's methods, so it works with any implementation, without knowing which one it got.
This is polymorphism.

### Defining the interface

Python has two ways to define an interface. With an abstract base class (ABC), each
implementation inherits from it:

```python
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd


class DataSource(ABC):
    """Interface: every data source returns its data as a DataFrame."""

    def __init__(self, path: Path) -> None:
        self.path = path

    @abstractmethod
    def load(self) -> pd.DataFrame: ...


class Hdf5Source(DataSource):
    def load(self) -> pd.DataFrame:
        return pd.read_hdf(self.path)
```

With a `Protocol`, an implementation only needs the right methods, without inheriting:

```python
from pathlib import Path
from typing import Protocol

import pandas as pd


class DataSource(Protocol):
    """Interface: every data source returns its data as a DataFrame."""

    def load(self) -> pd.DataFrame: ...


class ParquetSource:  # No inheritance: it has load(), so it is a DataSource
    def __init__(self, path: Path) -> None:
        self.path = path

    def load(self) -> pd.DataFrame:
        return pd.read_parquet(self.path)
```

|                  | ABC                                                                             | Protocol                                                                  |
| ---------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Implementations  | Inherit from it                                                                 | Only need the right methods                                               |
| A missing method | `TypeError` when you create the object                                          | Error from the type checker (`mypy`), nothing at runtime                  |
| Shared code      | Can hold code common to all implementations (`__init__` above)                  | None                                                                      |
| Use it for       | Classes you own: the structure is enforced even if you never run a type checker | Classes you do not own (from a library), or many small, unrelated classes |

When you own the classes, default to an ABC. The full `DataSource` example, with a GeoTIFF
source, is in [Designing for Change](designing_for_change.md#example).

In both cases, the code using a data source names the interface in its type hints
(`data_source: DataSource`), never an implementation. That is what lets you swap
implementations: the type checker verifies that every implementation fits, and the code only
calls `load()`.

### Functions as strategies

When a strategy is a single operation with no state, a function is enough. The interface is
then the function's signature:

```python
from collections.abc import Callable

import numpy as np

# Interface: takes an image, returns an image of the same shape
Normalizer = Callable[[np.ndarray], np.ndarray]


def min_max(image: np.ndarray) -> np.ndarray:
    return (image - image.min()) / (image.max() - image.min())


def standardize(image: np.ndarray) -> np.ndarray:
    return (image - image.mean()) / image.std()


def preprocess(image: np.ndarray, normalize: Normalizer) -> np.ndarray:
    image = np.nan_to_num(image)
    return normalize(image)


normalized = preprocess(image=raw_image, normalize=standardize)
```

PyTorch relies on this everywhere: every model is an `nn.Module`, and every loss takes
predictions and targets and returns a tensor, so the training loop works with any of them.

**When not to use it:** there is only one way to do the task, and no second one in sight.

## Bridge

**Problem:** two things vary independently, and inheritance turns every combination into a
class. Two data formats and two models make four trainers. A third format adds two more:

```python title="Bad"
class GeoTiffLinearTrainer(Trainer): ...
class GeoTiffMlpTrainer(Trainer): ...
class Hdf5LinearTrainer(Trainer): ...
class Hdf5MlpTrainer(Trainer): ...
```

**Solution:** split the choices into separate families, each with its own
[interface](#defining-the-interface). A third class holds one member of each family, and only
talks to them through their interfaces:

```python title="Better"
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd
import torch
from torch import nn

NUM_BANDS = 4
NUM_CLASSES = 10


# Family 1, data sources. Interface: load() returns one row per pixel, one column per band.
class DataSource(ABC):
    def __init__(self, path: Path) -> None:
        self.path = path

    @abstractmethod
    def load(self) -> pd.DataFrame: ...


class GeoTiffSource(DataSource):
    def load(self) -> pd.DataFrame: ...  # Reads the raster, see Designing for Change


class Hdf5Source(DataSource):
    def load(self) -> pd.DataFrame:
        return pd.read_hdf(self.path)


# Family 2, models. Interface: nn.Module, whose forward() maps pixels to class scores.
class PixelMlp(nn.Module):
    def __init__(self, num_bands: int, num_classes: int) -> None:
        super().__init__()
        self.layers = nn.Sequential(
            nn.Linear(in_features=num_bands, out_features=64),
            nn.ReLU(),
            nn.Linear(in_features=64, out_features=num_classes),
        )

    def forward(self, pixels: torch.Tensor) -> torch.Tensor:
        return self.layers(pixels)


# The bridge: holds one member of each family, and only uses their interfaces.
class Trainer:
    def __init__(self, data_source: DataSource, model: nn.Module) -> None:
        self.data_source = data_source
        self.model = model

    def train(self) -> None:
        pixels = self.data_source.load()  # Any DataSource has load()
        features = torch.tensor(pixels.to_numpy(), dtype=torch.float32)
        scores = self.model(features)  # Any nn.Module can be called on a tensor
        ...


trainer = Trainer(
    data_source=Hdf5Source(path=Path("data/pixels.h5")),
    model=PixelMlp(num_bands=NUM_BANDS, num_classes=NUM_CLASSES),
)
# A linear model is a member of the same family, so it works too
trainer = Trainer(
    data_source=Hdf5Source(path=Path("data/pixels.h5")),
    model=nn.Linear(in_features=NUM_BANDS, out_features=NUM_CLASSES),
)
```

Why this works:

- **`Trainer` depends on interfaces, never on implementations.** Its type hints name
    `DataSource` and `nn.Module`, and its code only calls `load()` and `model(...)`.
- **Every member of a family respects its interface.** Python refuses to create a `DataSource`
    subclass without `load()`, and every PyTorch model implements `forward()`.
- **So any data source works with any model.** You write one class per family member, not one
    per combination: three formats and three models are six classes, not nine. A new format is
    one new class, whatever the number of models.

An interface fixes method names and types, not everything: here, the number of columns from
`load()` must match the model's `num_bands`. Check what the interface cannot with a test.

PyTorch itself is built this way: a `Dataset`, the `DataLoader` that iterates over it, and the
`nn.Module` it feeds are independent families, combined by composition.

Each family is a set of strategies, so Bridge and Strategy usually come together.

**When not to use it:** only one thing varies. A single strategy is enough.

## Pipeline

**Problem:** data goes through several processing steps, and you keep adding, removing or
reordering them. In one long script, every change risks breaking the rest, and nothing records
which steps produced a result.

**Solution:** make each step an object with the same interface, and run them in order. The
output of one step is the input of the next.

```python
from abc import ABC, abstractmethod
from pathlib import Path


class Step(ABC):
    """Reads the files in a directory, writes its results to another."""

    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir

    @abstractmethod
    def run(self, input_dir: Path) -> Path:
        """Processes the files in `input_dir` and returns the directory with the results."""


class ConvertUnitsStep(Step):
    def __init__(self, output_dir: Path, target_units: str) -> None:
        super().__init__(output_dir=output_dir)
        self.target_units = target_units

    def run(self, input_dir: Path) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        for path in sorted(input_dir.glob("*.nc")):
            ...  # Convert the variables in `path` to `self.target_units`, save to `self.output_dir`
        return self.output_dir


def run_pipeline(input_dir: Path, steps: list[Step]) -> Path:
    current_dir = input_dir
    for step in steps:
        current_dir = step.run(input_dir=current_dir)
    return current_dir
```

Other steps follow the same shape. Using them:

```python
work_dir = Path("data/processed")
steps = [
    RenameFilesStep(output_dir=work_dir / "1_renamed"),
    ConvertUnitsStep(output_dir=work_dir / "2_units", target_units="kg m-2 s-1"),
    RegridStep(output_dir=work_dir / "3_regridded", resolution_degrees=0.5),
]
result_dir = run_pipeline(input_dir=Path("data/raw"), steps=steps)
```

The step list is a record of what was done to the data, and each step keeps its output. You can
inspect intermediate results, and rerun from any step.

The Pipeline combines other patterns: each step is a command (an action stored as an object),
`run_pipeline` iterates over them, and each step is a strategy for its stage.

**When not to use it:** a few steps that never change. Call plain functions one after the other.
For many files with caching and cluster scheduling, use a workflow manager such as
[Snakemake](https://snakemake.readthedocs.io/).

## Factory

**Problem:** the code that runs an experiment should not know how to build each model, loss or
optimizer. The choice comes from a configuration string.

**Solution:** a function or class whose only job is to create objects. Creation is separate from
execution: swapping a model or optimizer does not touch the training code.

### Functional factory

A dict maps each name to what it creates, and a function checks the name and creates it. The
`load_model` function in [Writing Readable Code](writing_readable_code.md#2-complexity) is one.
The same for optimizers:

```python
from collections.abc import Callable

from torch import nn, optim

# Config names, imported by scripts and tests instead of retyping the strings
ADAM = "adam"
SGD = "sgd"
RMSPROP = "rmsprop"

# Config name -> optimizer class
OPTIMIZERS: dict[str, Callable[..., optim.Optimizer]] = {
    ADAM: optim.Adam,
    SGD: optim.SGD,
    RMSPROP: optim.RMSprop,
}


def create_optimizer(
    name: str, model: nn.Module, learning_rate: float = 1e-3
) -> optim.Optimizer:
    if name not in OPTIMIZERS:
        raise ValueError(f"Unknown optimizer {name!r}, expected one of {sorted(OPTIMIZERS)}")
    optimizer_class = OPTIMIZERS[name]
    return optimizer_class(model.parameters(), lr=learning_rate)


optimizer = create_optimizer(name=ADAM, model=model, learning_rate=3e-4)
```

As in the [Even better](writing_readable_code.md#2-complexity) model example: the optimizers
are imported classes, not strings, and each config name is defined once as a constant.

When the dict grows, or entries spread across modules, use a registry instead (see
[Complexity](writing_readable_code.md#2-complexity)).

### Abstract factory

Some objects only work together. A classification model needs a classification loss: pair
`nn.CrossEntropyLoss` with a single-output regression model and the loss is always zero. The
model trains on nothing, without an error.

An abstract factory creates a whole family of objects, so they always match:

```python
from abc import ABC, abstractmethod

from torch import nn

NUM_FEATURES = 128
NUM_CLASSES = 10


class ExperimentFactory(ABC):
    @abstractmethod
    def create_model(self) -> nn.Module: ...

    @abstractmethod
    def create_loss(self) -> nn.Module: ...


class ClassificationFactory(ExperimentFactory):
    def create_model(self) -> nn.Module:
        # One logit per class
        return nn.Linear(in_features=NUM_FEATURES, out_features=NUM_CLASSES)

    def create_loss(self) -> nn.Module:
        return nn.CrossEntropyLoss()


class RegressionFactory(ExperimentFactory):
    def create_model(self) -> nn.Module:
        # A single continuous output
        return nn.Linear(in_features=NUM_FEATURES, out_features=1)

    def create_loss(self) -> nn.Module:
        return nn.MSELoss()


FACTORIES: dict[str, ExperimentFactory] = {
    "classification": ClassificationFactory(),
    "regression": RegressionFactory(),
}


def setup_experiment(task: str) -> tuple[nn.Module, nn.Module]:
    if task not in FACTORIES:
        raise ValueError(f"Unknown task {task!r}, expected one of {sorted(FACTORIES)}")
    factory = FACTORIES[task]
    return factory.create_model(), factory.create_loss()


model, loss_fn = setup_experiment(task="classification")
```

**When not to use it:** one configuration string maps to one object. A functional factory is
enough. For a family of two objects without setup logic, a dict of pairs also works.

## Further reading

- [Strategy](https://refactoring.guru/design-patterns/strategy),
    [Bridge](https://refactoring.guru/design-patterns/bridge),
    [Command](https://refactoring.guru/design-patterns/command) and
    [Iterator](https://refactoring.guru/design-patterns/iterator) (refactoring.guru)
- [Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory) (refactoring.guru)
