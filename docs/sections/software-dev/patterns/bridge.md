---
description: separate families of classes, combined by composition instead of inheritance.
---

# Bridge

**Problem:** two things vary independently, and inheritance turns every combination into a
class. Two data formats and two models make four trainers. A third format adds two more.

**Solution:** split the choices into separate families, each with its own
[interface](strategy.md#defining-the-interface). A third class, the bridge, holds one member of
each family, and only talks to them through their interfaces.

=== "Bad"

    One class per combination:

    ```mermaid
    classDiagram
        Trainer <|-- GeoTiffLinearTrainer
        Trainer <|-- GeoTiffMlpTrainer
        Trainer <|-- Hdf5LinearTrainer
        Trainer <|-- Hdf5MlpTrainer
    ```

    ```python
    class GeoTiffLinearTrainer(Trainer): ...
    class GeoTiffMlpTrainer(Trainer): ...
    class Hdf5LinearTrainer(Trainer): ...
    class Hdf5MlpTrainer(Trainer): ...
    ```

=== "Better"

    Two families, combined in `Trainer`:

    ```mermaid
    classDiagram
        direction LR
        class Trainer {
            data_source: DataSource
            model: nn.Module
            train()
        }
        class DataSource {
            <<interface>>
            load() DataFrame
        }
        class Module["nn.Module"] {
            <<interface>>
            forward(pixels) Tensor
        }
        class Linear["nn.Linear"]
        Trainer o-- DataSource : uses
        Trainer o-- Module : uses
        DataSource <|-- GeoTiffSource
        DataSource <|-- Hdf5Source
        Module <|-- PixelMlp
        Module <|-- Linear
    ```

    ```python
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

## Why this works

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

Each family is a set of [strategies](strategy.md), so Bridge and Strategy usually come
together. The same idea, applied to features instead of families, is in
[Prefer composition to inheritance](../designing_for_change.md#prefer-composition-to-inheritance).

## When not to use it

Only one thing varies. A single strategy is enough.

## Further reading

- [Bridge](https://refactoring.guru/design-patterns/bridge) (refactoring.guru)
