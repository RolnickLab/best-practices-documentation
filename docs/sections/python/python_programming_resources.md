---
description: curated references for Python development.
---

# Python Resources

_All videos linked on this page are from the [ArjanCodes](https://www.youtube.com/@ArjanCodes) YouTube channel. It is a gold mine if you want to dive deeper into Python._

## Getting started

1. [Manage your project with uv](pkg_uv.md): the lab's default tool for environments and dependencies
2. [Fullstack Deep Learning course](https://fullstackdeeplearning.com/course/2022/): the full lifecycle of an ML project, beyond model training
3. [How to Write Your First Tests](../software-dev/howto/first_tests.md): write your first tests with `pytest`
4. [Learn Git Branching](https://learngitbranching.js.org/): interactive exercises for branching, merging and rebasing
5. [Your new best friend - How to use a debugger](https://www.youtube.com/watch?v=XmpIBsnc3xU)

## Already set up in the lab-uv-template

Projects started from the [lab-uv-template](../templates/template_basic.md) get these by default.

| Practice                       | In the template                                                                       |
| :----------------------------- | :------------------------------------------------------------------------------------ |
| Packaging and environment      | `uv` and `uv.lock`; `src/core/` installed in editable mode                            |
| Dependency groups              | `dev` group (`pytest`, `mypy`); optional `ml` and `hydra` extras                      |
| Scripts vs. modules            | [`scripts/`][uv-scripts] and [`src/core/`][uv-src], each with a README                |
| Linting and formatting         | [pre-commit][uv-pre-commit]: `ruff`, `docformatter`, `flynt`, `mdformat`, file checks |
| Type checking                  | `mypy`, run manually: `uv run --extra ml mypy src tests`                              |
| Tests                          | `pytest` in `tests/`: `uv run --extra ml pytest`                                      |
| Configuration                  | Typed env, app and experiment layers: [Configuration Management][config]              |
| Paths                          | `DATA_DIR` set per machine in `.env`, used as `from core import DATA_DIR`             |
| Logging                        | `create_logger` in `core.utils`, level set in `configs/app_ini.yaml`                  |
| Design, docstrings, type hints | Lab conventions in [`CONTRIBUTING.md`][uv-contributing]                               |
| Pull requests and issues       | Templates in [`.github/`][uv-github]                                                  |

## Rules to live by

!!! tip "Commit often, commit small"

    If you can't clearly describe your commit in a single, concise sentence, your commit is probably too big.

!!! tip "Branches are free"

    Implement different ideas or approaches in different branches. The same goes for trying different
    solutions or workarounds for the same problem.

!!! tip "Keep scripts out of your package"

    Reusable code belongs in `src/`. Standalone scripts belong in an explicit `scripts/` folder, not directly with your package modules. Keep your project organized and structured.

!!! tip "Keep linting tools out of package dependencies"

    Put tools like `ruff` in a development dependency group, not alongside runtime dependencies like `pytorch`.

!!! tip "Add a module docstring"

    Start each `.py` file with a docstring explaining, at a high level, what the module does.
    See [How to document your code](https://www.youtube.com/watch?v=L7Ry-Fiij-M) (video).

!!! warning "Never work directly in `main`"

    Follow [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow).

!!! warning "Never use hardcoded paths"

    See [Managing paths and folders](howto/managing_paths_and_folders_in_your_code.md), and the [configs section of the templates](https://github.com/RolnickLab/lab-uv-template/blob/main/README.md#-project-usage).

## Packaging and dependencies

- Building a package
    - [uv](pkg_uv.md): from our lab's guide, recommended for new projects
    - [Poetry](pkg_poetry.md): from our lab's guide, a well-established alternative
    - [Setuptools](https://setuptools.pypa.io/en/latest/setuptools.html): the standard build backend, no extra tool needed
- Dependency groups in `pyproject.toml`
    - [uv](https://docs.astral.sh/uv/concepts/projects/dependencies/): `[dependency-groups]` and optional dependencies
    - [Poetry](https://realpython.com/dependency-management-python-poetry/#group-dependencies-and-add-extras): groups and extras
    - [Setuptools](https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html): declaring dependencies and optional dependencies

## Quality assurance and code quality tools

- Linting and formatting tools
    - [ruff](https://docs.astral.sh/ruff/): Highly customizable linter and formater to enforce best practices
    - [mypy](https://mypy.readthedocs.io/en/stable/): Static type checker to catch errors before runtime
    - [flynt](https://github.com/ikamensh/flynt/tree/master): Convert string formatting to `f-strings`
    - [docformatter](https://github.com/PyCQA/docformatter): Format docstrings
    - [mdformat](https://github.com/hukkin/mdformat): Format Markdown files
- Tests
    - [pytest](https://docs.pytest.org/en/stable/index.html): Testing framework
- Automating QA tools
    - [Pre-commit](https://pre-commit.com/): run checks automatically before each commit (used by both lab templates)
    - [Nox](https://nox.thea.codes/en/stable/): run lint, format and test sessions with one command (used by the lab-advanced-template, see [Running QA Sessions with Nox](../templates/tools_nox.md))

## Writing better code

- [Writing Good Code](../software-dev/index.md): the lab's guide to design, readability, design patterns, testing, refactoring and code review
- Design patterns
    - [Python-Patterns.guide](https://python-patterns.guide/): classic patterns, and which ones Python makes unnecessary
    - [Refactoring Guru](https://refactoring.guru/design-patterns/python): illustrated catalog with Python examples
    - [The Factory Pattern](https://www.youtube.com/watch?v=s_4ZrtQs8Do&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) (video): separating creation from use
    - [Replacing if/else chains](https://www.youtube.com/watch?v=g7EGMWvJ1fI) (video): a pattern for replacing long `if`/`elif` chains
    - [Why use design patterns when Python has functions](https://www.youtube.com/watch?v=vzTrLpxPF54&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) (video): functions vs classes, when to use each
- Software design principles
    - [SOLID Principles: Improve Object-Oriented Design in Python](https://realpython.com/solid-principles-python/): each principle with Python examples
    - [SOLID: Writing better Python without overengineering](https://www.youtube.com/watch?v=uxwjXLjJOoM) (video): applying SOLID pragmatically
    - [Dependency injection vs inversion](https://www.youtube.com/watch?v=2ejbLVkCndI&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) (video): What are these patterns and what are their uses
    - [Composition vs inheritance](https://www.youtube.com/watch?v=0mcP8ZpUR38&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) (video): why composition is usually the better solution
    - [Functions vs classes](https://www.youtube.com/watch?v=txRTzljmV0Q&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) (video): when to use which
    - Writing better Python code (videos):
        - [Part 1](https://www.youtube.com/watch?v=eiDyK_ofPPM&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N): cohesion and coupling
        - [Part 2](https://www.youtube.com/watch?v=Kv5jhbSkqLE&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N): dependency inversion
        - [Part 3](https://www.youtube.com/watch?v=WQ8bNdxREHU&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N): strategy pattern
- Refactoring and code smells
    - [Code smells playlist](https://www.youtube.com/watch?v=zmWf_cHyo8s&list=PLC0nd42SBTaNILCJRCd4DvzNueVN_Sr5R) (videos): recognizing common problems before it's too late
    - [10 Python anti-patterns](https://www.youtube.com/watch?v=ts38mSIUPSg&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) (video): habits to unlearn
    - Refactoring data science code (videos):
        - [Part 1](https://www.youtube.com/watch?v=ka70COItN40&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N): abstraction and composition
        - [Part 2](https://www.youtube.com/watch?v=Tx4AxbQNv3U&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N): the information expert
        - [Part 3](https://www.youtube.com/watch?v=8fFqakxhW84&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N): configuration cleanup
- Type hints
    - [Type hinting on Real Python](https://realpython.com/lessons/type-hinting/): syntax basics
    - [5 reasons why you should use type hints in Python](https://www.youtube.com/watch?v=dgBCEB2jVU0) (video): what you gain from type hints

## Testing

- [Testing Research Code](../software-dev/testing_research_code.md): why and what to test in ML projects
- [Getting started with tests](https://realpython.com/pytest-python-testing/): Intro to `pytest`
- [Tests in an ML context](https://fullstackdeeplearning.com/course/2022/lecture-3-troubleshooting-and-testing/): testing data, models and training code
- [Software testing theory](https://www.youtube.com/watch?v=K47pr6lPxsA) (video): testing concepts, and a few less obvious techniques
- Writing tests for existing code (videos):
    - [Part 1](https://www.youtube.com/watch?v=ULxMQ57engo): adding tests to existing Python code
    - [Part 2](https://www.youtube.com/watch?v=NI5IGAim8XU): refactoring code to make testing easier
- [Minimal testing approach](https://www.youtube.com/watch?v=jxqGsJEhiAg&list=PLC0nd42SBTaPYSgBqtlltw328zuafaCzA) (video): a lean `pytest` setup
- [Test-driven development in Python](https://www.youtube.com/watch?v=B1j6k2j2eJg&list=PLC0nd42SBTaPYSgBqtlltw328zuafaCzA) (video): the red-green-refactor cycle

## Debugging

- [VSCode debugging documentation](https://code.visualstudio.com/docs/editor/debugging): official VSCode debugger documentation
- [How to use a debugger](https://www.youtube.com/watch?v=XmpIBsnc3xU)

## Git

- [Learn Git Branching](https://learngitbranching.js.org/): interactive exercises for branching, merging and rebasing
- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow): recommended workflow with git
- Clean up regularly: delete dead and merged branches from your repository.

## Configuration

- [Configuration Management](../templates/config_management.md): how the lab templates structure configuration
- [General good advice and intro to Hydra](https://www.youtube.com/watch?v=tEsPyYnzt8s) (video): structuring configs for data science projects

## Profiling and optimizing ML

- Profiling
    - [Profiling your PyTorch module](https://pytorch.org/tutorials/beginner/profiler.html): find which parts of a model are slow
    - [PyTorch profiler recipe](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html): CPU, GPU and memory profiling with `torch.profiler`
    - [PyTorch Lightning basic profiler](https://lightning.ai/docs/pytorch/stable/tuning/profiler_basic.html): quick timing of Lightning training steps
    - [PyTorch Lightning advanced profiler](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.profilers.PyTorchProfiler.html): `torch.profiler` integrated in Lightning
- Data, dataloaders and memory
    - [Dask best practices](https://docs.dask.org/en/latest/array-best-practices.html): working with arrays larger than memory
    - [NumPy memory mapping](https://numpy.org/doc/stable/reference/generated/numpy.memmap.html): access large arrays on disk without loading them
    - [Using workers with PyTorch](https://pytorch.org/docs/stable/data.html): parallel data loading with `num_workers`
- General memory optimization strategies
    - Data chunking and sharding
        - [What is chunking](<https://en.wikipedia.org/wiki/Chunking_(computing)>)
        - [What is sharding](<https://en.wikipedia.org/wiki/Shard_(database_architecture)>) (database concept that also applies to some data formats)
        - [Using chunks with xarray](https://docs.xarray.dev/en/stable/user-guide/dask.html): lazy, chunked computation through Dask
        - [Chunking and sharding using the Zarr format](https://zarr.readthedocs.io/en/latest/user-guide/performance/#chunk-size-and-shape): choosing chunk size and shape
    - Batch processing and loading
    - Close files reliably: use the `with` statement instead of manually opening and closing files
    - Use data modules and dataloaders (like PyTorch's) that already handle batching and chunking
    - Keep only the required data in memory, and save only what you need

## Courses and curated lists

- [Fullstack Deep Learning course](https://fullstackdeeplearning.com/course/2022/): **highly recommended!**
- [Awesome GIS](https://github.com/sshuair/awesome-gis): geospatial tools and resources

[config]: ../templates/config_management.md
[uv-contributing]: https://github.com/RolnickLab/lab-uv-template/blob/main/CONTRIBUTING.md
[uv-github]: https://github.com/RolnickLab/lab-uv-template/tree/main/.github
[uv-pre-commit]: https://github.com/RolnickLab/lab-uv-template/blob/main/.pre-commit-config.yaml
[uv-scripts]: https://github.com/RolnickLab/lab-uv-template/tree/main/scripts
[uv-src]: https://github.com/RolnickLab/lab-uv-template/tree/main/src
