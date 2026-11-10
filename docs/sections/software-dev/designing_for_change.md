---
description: SOLID principles, dependency injection and specifications, with ML examples.
---

# Designing for Change

In research, change is the only constant:

- Algorithms and models evolve.
- Data keeps changing and growing.
- Projects change direction.

This is true of all software, not only ML research. Most programs follow the same loop
(data, analysis, results), and the principles to handle such changes have been around for decades.

The goal is simple: **a change in one place should not force changes everywhere else.**

!!! Warning "Notice"

    Examples in this section are naive implementations for demonstration purposes only.

## SOLID, applied to an ML project

SOLID is a set of five design principles. Here is what they mean for ML projects.

| Principle                 | Means                                                         | In an ML project                                                                      |
| ------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------- |
| **S**ingle responsibility | A class or function has one job                               | A data loading class only loads data. It does not also train the model.               |
| **O**pen-closed           | Open for extension, closed for modification                   | A new data source means adding a class, not editing an existing one.                  |
| **L**iskov substitution   | Implementations of an interface are swappable                 | Any data loading class works with any training class. PyTorch relies on this heavily. |
| **I**nterface segregation | Small interfaces: no class depends on methods it does not use | A data source implements `load()`, not also `save()` and `plot()` it never needs.     |
| **D**ependency inversion  | Depend on abstractions, not on details                        | The training class uses a data loader, but does not care how the data is loaded.      |

### Example

=== "Bad"

    `Trainer` is responsible for knowing how to read every file format itself:

    ```python
    from pathlib import Path

    import pandas as pd
    import rasterio


    class Trainer:
        def __init__(self, data_path: Path) -> None:
            self.data_path = data_path

        def train(self) -> None:
            # The trainer must know every file format
            # A new format means editing this class.
            if self.data_path.suffix == ".tif":
                with rasterio.open(self.data_path) as src:
                    bands = src.read()
                # One row per pixel, one column per band
                n_bands = bands.shape[0]
                data = pd.DataFrame(bands.reshape(n_bands, -1).transpose())
            elif self.data_path.suffix == ".h5":
                data = pd.read_hdf(self.data_path)
            else:
                raise ValueError(f"Unsupported format: {self.data_path.suffix}")
            ...
    ```

=== "Better"

    Each format is a `DataSource`, and `Trainer` uses the one given to it:

    ```mermaid
    classDiagram
        direction LR
        class Trainer {
            data_source: DataSource
            train()
        }
        class DataSource {
            <<abstract>>
            load() DataFrame
        }
        Trainer o-- DataSource : uses
        DataSource <|-- GeoTiffSource
        DataSource <|-- Hdf5Source
    ```

    ```python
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
        def load(self) -> pd.DataFrame:
            with rasterio.open(self.path) as src:
                bands = src.read()
            # One row per pixel, one column per band
            n_bands = bands.shape[0]
            return pd.DataFrame(bands.reshape(n_bands, -1).transpose())


    class Hdf5Source(DataSource):
        def load(self) -> pd.DataFrame:
            return pd.read_hdf(self.path)


    class Trainer:
        def __init__(self, data_source: DataSource) -> None:
            self.data_source = data_source

        def train(self) -> None:
            data = self.data_source.load()
            ...


    geotiff_source = GeoTiffSource(path=Path("data/sentinel2_tile.tif"))
    trainer = Trainer(data_source=geotiff_source)
    trainer.train()
    ```

______________________________________________________________________

In the better version:

- Each class has one job (single responsibility). Reading and reshaping the raster stay inside
    `GeoTiffSource`: `Trainer` only sees a `DataFrame`.
- Adding Parquet support means adding a `ParquetSource` class. `Trainer` does not change
    (open-closed).
- Any `DataSource` can replace another without breaking `Trainer` (Liskov substitution).
- `Trainer` only knows the `DataSource` interface, never a concrete format like GeoTIFF
    (dependency inversion).

### Inject dependencies in as arguments

Dependency inversion is often confused with **dependency injection**:

- **Inversion is the principle:** depend on an interface (`DataSource`), not on a concrete class
    (`GeoTiffSource`).
- **Injection is the technique:** pass the dependency in as an argument
    (`Trainer(data_source=...)`) instead of creating it inside.

Injection is how you apply inversion in practice. A `Trainer` that creates its own
`GeoTiffSource` depends on it, whatever its type hints say.

A function or class that creates its own optimizer, loss, model and data split is coupled to all
of them. To change one, you edit it. To test it, you need all of them.

When a function receives its dependencies as arguments:

- You can swap any of them without touching the function itself.
- You can test it with a tiny model or a small dataset.

Orchestration is fine: a function that wires components together is useful. The problem is a
function that both creates its components and runs the work. See the worked example in
[How to Refactor Research Code](howto/refactoring.md).

### Prefer composition to inheritance

Inheritance is the first tool many people reach for. However, it quickly turns into a family tree
that is very hard to maintain - Each modification done to a parent class must take into account
how it affects all children subclasses.

Building the behavior instead by assembling small, specialized classes avoids this problem.

Composition is not a SOLID letter in itself, it comes from the
[Design Patterns](https://en.wikipedia.org/wiki/Design_Patterns) book, published in 1994.

It makes each SOLID principle easy to follow:

- **Single responsibility:** each part has one job (the cloud masking hides clouds, the metric
    scores predictions).
- **Open-closed:** new behavior is a new part, not a new subclass.
- **Liskov substitution:** any model class that honors the model interface can take the place of
    another, and the trainer still works.
- **Interface segregation:** each part exposes a small interface of its own, instead of one
    class inheriting every method of its parents.
- **Dependency inversion:** the trainer depends on these interfaces, not on `CsvLogger` or
    `CloudMasking`. Without it, every swap means editing the trainer.

=== "Bad"

    ```mermaid
    classDiagram
        BaseModel <|-- UNet
        UNet <|-- CloudMaskedUNet
        CloudMaskedUNet <|-- CloudMaskedUNetWithLogging
        CloudMaskedUNetWithLogging <|-- CloudMaskedUNetWithLoggingAndIoU
    ```

    ```python
    class UNet(BaseModel): ...


    class CloudMaskedUNet(UNet): ...


    class CloudMaskedUNetWithLogging(CloudMaskedUNet): ...


    class CloudMaskedUNetWithLoggingAndIoU(CloudMaskedUNetWithLogging): ...
    ```

    Every new combination needs a new class. If your code starts to look like a family tree,
    please stop.

=== "Better"

    ```mermaid
    classDiagram
        direction LR
        class SegmentationTrainer {
            model
            preprocessing
            logger
            metric
        }
        SegmentationTrainer o-- UNet
        SegmentationTrainer o-- CloudMasking
        SegmentationTrainer o-- CsvLogger
        SegmentationTrainer o-- MeanIoU
    ```

    ```python
    trainer = SegmentationTrainer(
        model=UNet(in_channels=4, num_classes=10),
        preprocessing=CloudMasking(),  # Hide cloudy pixels from the loss
        logger=CsvLogger(path=Path("logs/metrics.csv")),
        metric=MeanIoU(),  # Segmentation score: overlap between 
                           # predicted and true classes
    )
    ```

    Each part can be swapped or removed on its own, without having to create a new class.

______________________________________________________________________

Inheritance still has its place: a small abstract base class, like `DataSource` above, that
several classes implement.

Used as an interface, inheritance acts as a behavior and structure enforcer. The
[Bridge](patterns/bridge.md) pattern applies the same idea to whole families of classes.

## Specify the contract between components

An interface fixes method names and types, not what the data means. A **contract** states what
one component promises and the others rely on: shape, order, type, units.

=== "Bad"

    ```python
    from pathlib import Path

    import numpy as np
    import rasterio


    def load_tile(path: Path) -> np.ndarray:
        with rasterio.open(path) as src:
            return src.read()


    def compute_ndvi(tile: np.ndarray) -> np.ndarray:
        red, nir = tile[2], tile[3]
        return (nir - red) / (nir + red)
    ```

    `compute_ndvi()` relies on three things that `load_tile()` never states:

    - Bands come first, as in `(bands, rows, columns)`.
    - Red and near-infrared are bands 2 and 3.
    - Values are floats. Most rasters store integers, and with integers `nir - red` wraps
        around instead of going negative: an NDVI of 12.9 instead of -0.2.

    Change any of them, in the file or in `load_tile()`, and `compute_ndvi()` still runs, with
    wrong results.

=== "Better"

    ```python
    from pathlib import Path

    import numpy as np
    import numpy.typing as npt
    import rasterio

    BANDS = ("blue", "green", "red", "nir")  # Band order in every tile


    def load_tile(path: Path) -> npt.NDArray[np.float32]:
        """Loads a raster tile.

        Returns:
            Array shaped (bands, rows, columns), with the bands in `BANDS` order.

        Raises:
            ValueError: If the file does not have one band per entry in `BANDS`.
        """
        with rasterio.open(path) as src:
            if src.count != len(BANDS):
                raise ValueError(f"{path}: expected {len(BANDS)} bands, got {src.count}")
            return src.read().astype(np.float32)


    def compute_ndvi(tile: npt.NDArray[np.float32]) -> npt.NDArray[np.float32]:
        """Computes NDVI from a tile returned by `load_tile()`."""
        red = tile[BANDS.index("red")]
        nir = tile[BANDS.index("nir")]
        return (nir - red) / (nir + red)
    ```

    The contract is now written down, in one place:

    - **Type hints:** the values are `float32`.
    - **Docstring and `BANDS`:** the shape and the band order, used by both functions.
    - **Check at the boundary:** a file that breaks the contract stops the run before any
        computation.

______________________________________________________________________

Write the contract before the implementation: components that agree on one can be written,
tested and replaced separately.

## Principles, not rules

Clean code is not a religion. Every principle on this page is a trade-off:

- There is never a single best way to do something, but there are always many bad ways.
- An abstraction has a cost: more code, more indirection. **Wait for the second implementation
    before adding an abstract class**, unless you know it is coming.
- "Good enough" is a valid target - don't try to predict the future.

!!! Info "Questions to ask yourself"

    - To add a new dataset or model, how many files do you have to edit?
    - Can you run your training function on a tiny model and dataset, without editing it?
    - Which of your classes would you describe with "and" ("loads the data **and** trains")?
    - Could someone call your data loading function correctly from its signature and docstring
        alone?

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
    do not yet know how to build. Start with the
    [contracts between components](#specify-the-contract-between-components), refine the
    specification step by step, and only specify what you understand (context, domain,
    libraries). Otherwise, the specification does not describe
    what you need, and the implementation hides problems that surface near the deadline.

See [Working with Coding Agents](../coding-agents/working_with_coding_agents.md).

## Further reading

- [SOLID principles in Python](https://arjancodes.com/blog/solid-principles-in-python-programming/) (ArjanCodes)
- [Why use abstract base classes in Python?](https://stackoverflow.com/questions/3570796/why-use-abstract-base-classes-in-python)
- [Practical example of polymorphism](https://stackoverflow.com/questions/3724110/practical-example-of-polymorphism)
