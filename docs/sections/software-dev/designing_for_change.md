---
description: SOLID principles, dependency injection and specifications, with ML examples.
---

# Designing for Change

In research, change is the only constant:

- Algorithms and models evolve.
- Data is live, keeps changing and growing.
- Projects change direction.

This is true of all software, not only ML research. Most programs follow the same loop
(data, analysis, results), and the principles to handle such change have been around for decades.

The goal is simple: **a change in one place should not force changes everywhere else.**

## SOLID, applied to an ML project

SOLID is a set of five design principles. Here is what they mean for ML projects.

| Principle                 | Means                                         | In an ML project                                                                      |
| ------------------------- | --------------------------------------------- | ------------------------------------------------------------------------------------- |
| **S**ingle responsibility | A class or function has one job               | A data loading class only loads data. It does not also train the model.               |
| **O**pen-closed           | Open for extension, closed for modification   | A new data source means adding a class, not editing an existing one.                  |
| **L**iskov substitution   | Implementations of an interface are swappable | Any data loading class works with any training class. PyTorch relies on this heavily. |
| **I**nterface segregation | Many small, specialized classes over one big  | Several focused training classes, not one class handling every model and parameter.   |
| **D**ependency inversion  | Depend on abstractions, not on details        | The training class uses a data loader, but does not care how the data is loaded.      |

### Example

```python title="Bad"
from pathlib import Path

import pandas as pd
import rasterio


class Trainer:
    def __init__(self, data_path: Path) -> None:
        self.data_path = data_path

    def train(self) -> None:
        # The trainer must know every file format: a new format means editing this class.
        if self.data_path.suffix == ".tif":
            with rasterio.open(self.data_path) as src:
                bands = src.read()
                nodata = src.nodata
            n_bands, n_rows, n_columns = bands.shape
            data = pd.DataFrame(bands.reshape(n_bands, n_rows * n_columns).transpose())
            if nodata is not None:
                data = data[(data != nodata).any(axis=1)]
        elif self.data_path.suffix == ".h5":
            data = pd.read_hdf(self.data_path)
        else:
            raise ValueError(f"Unsupported format: {self.data_path.suffix}")
        ...
```

```python title="Better"
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd
import rasterio


class DataSource(ABC):
    def __init__(self, path: Path) -> None:
        self.path = path

    @abstractmethod
    def load(self) -> pd.DataFrame: ...


class GeoTiffSource(DataSource):
    """Satellite image: one row per pixel, one column per band."""

    def load(self) -> pd.DataFrame:
        with rasterio.open(self.path) as src:
            bands = src.read()
            band_names = [name or f"band_{i}" for i, name in enumerate(src.descriptions, start=1)]
            nodata = src.nodata
        n_bands, n_rows, n_columns = bands.shape
        pixels = pd.DataFrame(
            bands.reshape(n_bands, n_rows * n_columns).transpose(), columns=band_names
        )
        if nodata is not None:
            # Drop pixels outside the image footprint
            pixels = pixels[(pixels != nodata).any(axis=1)]
        return pixels


class Hdf5Source(DataSource):
    def load(self) -> pd.DataFrame:
        return pd.read_hdf(self.path)


class Trainer:
    def __init__(self, data_source: DataSource) -> None:
        self.data_source = data_source

    def train(self) -> None:
        data = self.data_source.load()
        ...


data = GeoTiffSource(path=Path("data/sentinel2_tile.tif"))
trainer = Trainer(data_source=data)
trainer.train()
```

In the better version:

- Each class has one job (single responsibility). Reading the raster, naming bands and dropping
    nodata pixels stay inside `GeoTiffSource`: `Trainer` only sees a `DataFrame`.
- Adding Parquet support means adding a `ParquetSource` class. `Trainer` does not change
    (open-closed).
- `Trainer` works with any `DataSource` (Liskov substitution).
- `Trainer` receives its data source instead of creating it (dependency inversion).

## Pass dependencies in, do not create them

The last point has a name: **dependency injection**. A function or class that creates its own
optimizer, loss, model and data split is coupled to all of them. To change one, you edit it. To
test it, you need all of them.

When a function receives its dependencies as arguments:

- You can swap any of them without touching the function itself.
- You can test it with a tiny model or a small dataset.

Orchestration is fine: a function that wires components together is useful. The problem is a
function that both creates its components and runs the work. See the worked example in
[How to Refactor Research Code](howto/refactoring.md).

## Prefer composition to inheritance

Inheritance is the first tool many people reach for, and it quickly turns into a family tree:

```python title="Bad"
class ImageModel(BaseModel): 
    ...

class AugmentedImageModel(ImageModel): 
    ...

class AugmentedImageModelWithLogging(AugmentedImageModel): 
    ...

class AugmentedImageModelWithLoggingAndEarlyStopping(AugmentedImageModelWithLogging): 
    ...
```

Every new combination needs a new class. If your code starts to look like a family tree, stop.
Build the behavior from small assembled parts instead:

```python title="Better"
trainer = Trainer(
    model=image_model,
    augmentation=random_flips,
    logger=csv_logger,
    early_stopping=EarlyStopping(patience=5),
)
```

Inheritance still has its place: a small abstract base class, like `DataSource` above, that
several classes implement.

Used as an interface, inheritance acts as a behavior and structure enforcer.

## Specifications are contracts

A specification describes what the code must do, before or alongside how it does it. It can be:

- Function signatures with type hints.
- Abstract classes and interfaces, like `DataSource` above.
- Data, API or database schemas.
- A list of functional and non-functional requirements.
- Full technical documentation.

Make it as precise as the situation needs, and pair it with a way to check it: tests, a type
checker, schema validation. A specification nothing checks is a wish.

## Principles, not rules

Clean code is not a religion. Every principle on this page is a trade-off:

- There is never a single best way to do something, but there are always many bad ways.
- An abstraction has a cost: more code, more indirection. **Wait for the second implementation
    before adding an abstract class**, unless you know it is coming.
- "Good enough" is a valid target - don't try to predict the future.

## With coding agents

- **Agents follow your structure.** If every data source implements `DataSource`, an agent asked
    to add Parquet support will usually write a `ParquetSource`. In a tangled codebase, it adds
    one more branch to the `if/elif`, or might even duplicate code and create a whole new way
    of handling data sources.
- **Decoupled code makes for smaller, scoped tasks.** "Add a `ParquetSource`" in our
    "Better" example is single new class to create - an agent can do it quickly and you
    can review easily. In strongly coupled code, the same feature might interact with a
    larger portion of the code base, making changes both more complex and riskier.
- **Architecture stays your job.** Agents solve the problem in front of them, not the structural
    one behind it, and rarely anticipate the next phase of the project.
- **Specifications keep agents consistent, if you iterate.** Spec-driven development hands the
    agent a detailed specification before any code is written. Written all up front, it becomes
    waterfall development in disguise: it assumes you know every requirement of a feature you
    do not yet know how to build. Refine the specification step by step, and only specify what
    you understand (context, domain, libraries). Otherwise, the specification does not describe
    what you need, and the implementation hides problems that surface near the deadline.

See [Working with Coding Agents](../coding-agents/working_with_coding_agents.md).

## Questions to ask yourself

- To add a new dataset or model, how many files do you have to edit?
- Can you run your training function on a tiny model and dataset, without editing it?
- Which of your classes would you describe with "and" ("loads the data **and** trains")?

## Further reading

- [SOLID principles in Python](https://arjancodes.com/blog/solid-principles-in-python-programming/) (ArjanCodes)
- [Why use abstract base classes in Python?](https://stackoverflow.com/questions/3570796/why-use-abstract-base-classes-in-python)
- [Practical example of polymorphism](https://stackoverflow.com/questions/3724110/practical-example-of-polymorphism)
