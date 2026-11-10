---
description: separate families of classes, combined by composition instead of inheritance.
---

# Bridge

**Problem:** two things vary independently, and inheritance turns every combination into a
class. Two file formats and two ways to cut an image into patches make four dataset classes. A
third format adds two more.

**Solution:** split the choices into separate families, each with its own
[interface](strategy.md#defining-the-interface). One class holds a member of each family, and only
talks to them through their interfaces.

In the original pattern, one family stays a class hierarchy (a dataset subclass per sampling
method) that holds the other. Passing both in, as below, is simpler in Python.

=== "Bad"

    One class per combination:

    ```mermaid
    classDiagram
        Dataset <|-- GeoTiffGridDataset
        Dataset <|-- GeoTiffRandomDataset
        Dataset <|-- ZarrGridDataset
        Dataset <|-- ZarrRandomDataset
    ```

    ```python
    class GeoTiffGridDataset(Dataset): ...
    class GeoTiffRandomDataset(Dataset): ...
    class ZarrGridDataset(Dataset): ...
    class ZarrRandomDataset(Dataset): ...
    ```

=== "Better"

    Two families, combined in `PatchDataset`:

    ```mermaid
    classDiagram
        direction LR
        class PatchDataset {
            reader: RasterReader
            sampler: PatchSampler
        }
        class RasterReader {
            <<interface>>
            read(window) ndarray
        }
        class PatchSampler {
            <<interface>>
            windows() list~Window~
        }
        PatchDataset o-- RasterReader : uses
        PatchDataset o-- PatchSampler : uses
        RasterReader <|-- GeoTiffReader
        RasterReader <|-- ZarrReader
        PatchSampler <|-- GridSampler
        PatchSampler <|-- RandomSampler
    ```

    ```python
    from abc import ABC, abstractmethod
    from pathlib import Path

    import numpy as np
    import rasterio
    import torch
    import zarr
    from rasterio.windows import Window
    from torch.utils.data import DataLoader, Dataset

    TILE_SIZE = 10980  # Pixels per side of a Sentinel-2 tile, at 10 m
    PATCH_SIZE = 256


    # Family 1, readers.
    # Interface: read() returns one patch, shaped (bands, rows, columns).
    # Readers open the file on each read, so each DataLoader worker gets its own handle.
    class RasterReader(ABC):
        def __init__(self, path: Path) -> None:
            self.path = path

        @abstractmethod
        def read(self, window: Window) -> np.ndarray: ...


    class GeoTiffReader(RasterReader):
        def read(self, window: Window) -> np.ndarray:
            with rasterio.open(self.path) as src:
                return src.read(window=window)


    class ZarrReader(RasterReader):
        def read(self, window: Window) -> np.ndarray:
            array = zarr.open_array(store=self.path, mode="r")
            rows, columns = window.toslices()
            return np.asarray(array[:, rows, columns])


    # Family 2, samplers. Interface: windows() returns the patches to read.
    class PatchSampler(ABC):
        def __init__(self, image_size: int, patch_size: int) -> None:
            self.image_size = image_size
            self.patch_size = patch_size

        @abstractmethod
        def windows(self) -> list[Window]: ...


    class GridSampler(PatchSampler):
        """Covers the whole image, patch after patch: for inference."""

        def windows(self) -> list[Window]:
            last_offset = self.image_size - self.patch_size
            offsets = list(range(0, last_offset + 1, self.patch_size))
            if offsets[-1] < last_offset:
                # The last patch overlaps the previous one, to reach the edge
                offsets.append(last_offset)
            windows = []
            for row in offsets:
                for column in offsets:
                    window = Window(
                        col_off=column,
                        row_off=row,
                        width=self.patch_size,
                        height=self.patch_size,
                    )
                    windows.append(window)
            return windows


    class RandomSampler(PatchSampler):
        """Patches at random positions: for training."""

        def __init__(
            self, image_size: int, patch_size: int, num_patches: int, seed: int
        ) -> None:
            super().__init__(image_size=image_size, patch_size=patch_size)
            self.num_patches = num_patches
            self.seed = seed

        def windows(self) -> list[Window]:
            rng = np.random.default_rng(seed=self.seed)
            max_offset = self.image_size - self.patch_size
            windows = []
            for _ in range(self.num_patches):
                row, column = rng.integers(
                    low=0, high=max_offset, endpoint=True, size=2
                )
                window = Window(
                    col_off=column,
                    row_off=row,
                    width=self.patch_size,
                    height=self.patch_size,
                )
                windows.append(window)
            return windows


    # Holds one member of each family, and only uses their interfaces.
    class PatchDataset(Dataset[torch.Tensor]):
        def __init__(self, reader: RasterReader, sampler: PatchSampler) -> None:
            self.reader = reader
            self.windows = sampler.windows()  # Any PatchSampler has windows()

        def __len__(self) -> int:
            return len(self.windows)

        def __getitem__(self, index: int) -> torch.Tensor:
            # Any RasterReader has read()
            patch = self.reader.read(window=self.windows[index])
            return torch.from_numpy(patch).float()


    # Training: random patches from a GeoTIFF
    train_dataset = PatchDataset(
        reader=GeoTiffReader(path=Path("data/sentinel2_tile.tif")),
        sampler=RandomSampler(
            image_size=TILE_SIZE, patch_size=PATCH_SIZE, num_patches=1000, seed=42
        ),
    )
    # Inference: the whole tile, from a Zarr store
    predict_dataset = PatchDataset(
        reader=ZarrReader(path=Path("data/sentinel2_tile.zarr")),
        sampler=GridSampler(image_size=TILE_SIZE, patch_size=PATCH_SIZE),
    )
    train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True)
    ```

______________________________________________________________________

## Why this works

- **`PatchDataset` depends on interfaces, never on implementations.** Its type hints name
    `RasterReader` and `PatchSampler`, and its code only calls `read()` and `windows()`.
- **Every member of a family respects its interface.** Python refuses to create an
    object from a `RasterReader` or `PatchSampler` subclass that lacks its abstract method.
- **So any reader works with any sampler.** You write one class per family member, not one per
    combination: three formats and three samplers are six classes, not nine. A new format is one
    new class, whatever the number of samplers.

An interface fixes method names and types, not everything: here, the sampler's `image_size`
must match the image the reader opens, or windows fall outside it. Check what the interface
cannot with a test.

PyTorch itself is built this way: a `Dataset`, the `Sampler` that picks its indices and the
`DataLoader` that batches them are independent families, combined by composition.
[TorchGeo](https://torchgeo.readthedocs.io/) splits geospatial datasets and samplers the same
way. With Lightning, a `LightningDataModule` creates these datasets: the pattern does not change.

Each family is a set of [strategies](strategy.md), so Bridge and Strategy usually come
together. The same idea, applied to features instead of families, is in
[Prefer composition to inheritance](../designing_for_change.md#prefer-composition-to-inheritance).

## When not to use it

Only one thing varies. A single strategy is enough.

## Further reading

- [Bridge](https://refactoring.guru/design-patterns/bridge) (refactoring.guru)
