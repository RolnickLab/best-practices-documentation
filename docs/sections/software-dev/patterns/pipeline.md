---
description: processing steps with a shared interface, run in order and easy to reorder.
---

# Pipeline

**Problem:** data goes through several processing steps, and you keep adding, removing or
reordering them. In one long script, every change risks breaking the rest, and nothing records
which steps produced a result.

**Solution:** make each step an object with the same interface, and run them in order. The
output of one step is the input of the next.

```mermaid
flowchart LR
    raw[(data/raw)] --> rename[RenameFilesStep] --> renamed[(1_renamed)]
    renamed --> units[ConvertUnitsStep] --> converted[(2_units)]
    converted --> regrid[RegridStep] --> regridded[(3_regridded)]
```

## Example

=== "Steps"

    ```python
    from abc import ABC, abstractmethod
    from pathlib import Path


    class Step(ABC):
        """Reads the files in a directory, writes its results to another."""

        def __init__(self, output_dir: Path) -> None:
            self.output_dir = output_dir

        @abstractmethod
        def run(self, input_dir: Path) -> Path:
            """Processes the files in `input_dir`, returns the results directory."""


    class ConvertUnitsStep(Step):
        def __init__(self, output_dir: Path, target_units: str) -> None:
            super().__init__(output_dir=output_dir)
            self.target_units = target_units

        def run(self, input_dir: Path) -> Path:
            self.output_dir.mkdir(parents=True, exist_ok=True)
            for path in sorted(input_dir.glob("*.nc")):
                # Convert the variables in `path` to `self.target_units`,
                # then save them to `self.output_dir`
                ...
            return self.output_dir


    def run_pipeline(input_dir: Path, steps: list[Step]) -> Path:
        current_dir = input_dir
        for step in steps:
            current_dir = step.run(input_dir=current_dir)
        return current_dir
    ```

    Other steps follow the same shape.

=== "Usage"

    ```python
    work_dir = Path("data/processed")
    steps = [
        RenameFilesStep(output_dir=work_dir / "1_renamed"),
        ConvertUnitsStep(
            output_dir=work_dir / "2_units", target_units="kg m-2 s-1"
        ),
        RegridStep(output_dir=work_dir / "3_regridded", resolution_degrees=0.5),
    ]
    result_dir = run_pipeline(input_dir=Path("data/raw"), steps=steps)
    ```

______________________________________________________________________

The step list is a record of what was done to the data, and each step keeps its output. You can
inspect intermediate results, and rerun from any step.

The Pipeline combines other patterns: each step is a command (an action stored as an object) and
a [strategy](strategy.md) for its stage.

## When not to use it

A few steps that never change: call plain functions one after the other. For many files with
caching and cluster scheduling, use a workflow manager such as
[Snakemake](https://snakemake.readthedocs.io/).

## Further reading

- [Pipes and Filters](https://learn.microsoft.com/en-us/azure/architecture/patterns/pipes-and-filters)
    (Azure Architecture Center)
- [Command](https://refactoring.guru/design-patterns/command) (refactoring.guru)
