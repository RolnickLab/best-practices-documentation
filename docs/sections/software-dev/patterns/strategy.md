---
description: several interchangeable ways to do one task, behind a shared interface.
---

# Strategy

**Problem:** there are several ways to do the same task, and you want to pick one without an
`if/elif` chain.

**Solution:** define an **interface**: the methods every way must provide, with their arguments
and return types. Each way implements it. The code that uses a strategy only calls the
interface's methods, so it works with any implementation, without knowing which one it got.
This is polymorphism.

```mermaid
classDiagram
    direction LR
    class Trainer {
        data_source: DataSource
        train()
    }
    class DataSource {
        <<interface>>
        load() DataFrame
    }
    Trainer o-- DataSource : uses
    DataSource <|-- GeoTiffSource
    DataSource <|-- Hdf5Source
    DataSource <|-- ParquetSource
```

## Defining the interface

Python has two ways to define an interface: an abstract base class (ABC), or a `Protocol`.

=== "ABC"

    Each implementation inherits from the ABC:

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

=== "Protocol"

    An implementation only needs the right methods, without inheriting:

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

______________________________________________________________________

|                  | ABC                                                                             | Protocol                                                                  |
| ---------------- | ------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| Implementations  | Inherit from it                                                                 | Only need the right methods                                               |
| A missing method | `TypeError` when you create the object                                          | Error from the type checker (`mypy`), nothing at runtime                  |
| Shared code      | Can hold code common to all implementations (`__init__` above)                  | None                                                                      |
| Use it for       | Classes you own: the structure is enforced even if you never run a type checker | Classes you do not own (from a library), or many small, unrelated classes |

When you own the classes, default to an ABC. The full `DataSource` example, with a GeoTIFF
source, is in [Designing for Change](../designing_for_change.md#example).

In both cases, the code using a data source names the interface in its type hints
(`data_source: DataSource`), never an implementation. That is what lets you swap
implementations: the type checker verifies that every implementation fits, and the code only
calls `load()`.

## Functions as strategies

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

## When not to use it

There is only one way to do the task, and no second one in sight.

## Further reading

- [Strategy](https://refactoring.guru/design-patterns/strategy) (refactoring.guru)
- [Protocols](https://typing.python.org/en/latest/spec/protocol.html) (Python typing
    specification)
