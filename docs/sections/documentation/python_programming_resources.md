# Python Programming Resources

## Getting the basics covered

- Building a package

    - UV, Poetry, Setuptools, etc.
        - [uv](../templates/pkg_uv.md)
        - [Poetry](../templates/pkg_poetry.md)
        - [Setuptools](https://setuptools.pypa.io/en/latest/setuptools.html)

- Requirements in pyproject.toml

    - Split Package dependencies (ex, pytorch), from development dependencies (ex. ruff) with groups
        - [uv](https://docs.astral.sh/uv/concepts/projects/dependencies/)
        - [Poetry](https://realpython.com/dependency-management-python-poetry/#group-dependencies-and-add-extras)
        - [Setuptools](https://setuptools.pypa.io/en/latest/userguide/pyproject_config.html)
    - Linting tools should be separate from package dependencies

- Automation for executing linting/formatting

    - [Nox](https://nox.thea.codes/en/stable/)
        - [Implementation example](https://github.com/RolnickLab/lab-advanced-template/blob/5fab426ef48d1342a610da1770681b47faa242a2/noxfile.py)
    - [Pre-commit](https://pre-commit.com/)

- Standalone scripts should be in an explicit `scripts/` folder, not directly with your package modules!

- Design Patterns in Python

    - [Python-Patterns.guide](https://python-patterns.guide/)
    - [Refactoring Guru](https://refactoring.guru/design-patterns/python)

- Software Design - How to write better code!

    - [SOLID Principles: Improve Object-Oriented Design in Python](https://realpython.com/solid-principles-python/)
    - [Video - SOLID: Writing Better Python Without Overengineering](https://www.youtube.com/watch?v=uxwjXLjJOoM)
    - [Video - Replacing if/else chains](https://www.youtube.com/watch?v=g7EGMWvJ1fI)
    - [Video - Code smells playlist](https://www.youtube.com/watch?v=zmWf_cHyo8s&list=PLC0nd42SBTaNILCJRCd4DvzNueVN_Sr5R)
    - Video - Refactoring Data Science code, [Part 1](https://www.youtube.com/watch?v=ka70COItN40&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N), [Part 2](https://www.youtube.com/watch?v=Tx4AxbQNv3U&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N), [Part 3](https://www.youtube.com/watch?v=8fFqakxhW84&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - Video - Writing better python code, [Part 1](https://www.youtube.com/watch?v=eiDyK_ofPPM&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N), [Part 2](https://www.youtube.com/watch?v=Kv5jhbSkqLE&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N), [Part 3](https://www.youtube.com/watch?v=WQ8bNdxREHU&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - [Video - Dependency Injection vs Inversion](https://www.youtube.com/watch?v=2ejbLVkCndI&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - [Video - Composition vs Inheritance](https://www.youtube.com/watch?v=0mcP8ZpUR38&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - [Video - The Factory Pattern](https://www.youtube.com/watch?v=s_4ZrtQs8Do&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N) - Separating creation from use
    - [Video - Functions vs Classes](https://www.youtube.com/watch?v=txRTzljmV0Q&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - [Video - Why use Design patterns when Python has functions](https://www.youtube.com/watch?v=vzTrLpxPF54&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - [Video - 10 Python Anti-Patterns](https://www.youtube.com/watch?v=ts38mSIUPSg&list=PLC0nd42SBTaNuP4iB4L6SJlMaHE71FG6N)
    - Type hints
        - [Type Hinting on Real Python](https://realpython.com/lessons/type-hinting/)
        - [Video - 5 Reasons Why You Should Use Type Hints In Python](https://www.youtube.com/watch?v=dgBCEB2jVU0)

- Tests

    - [Getting Started with tests](https://realpython.com/python-testing/)
    - [Tests in an ML context](https://fullstackdeeplearning.com/course/2022/lecture-3-troubleshooting-and-testing/)
    - [Video - Software Testing Theory](https://www.youtube.com/watch?v=K47pr6lPxsA)
    - [Video - Writing tests for existing code part 1](https://www.youtube.com/watch?v=ULxMQ57engo)
    - [Video - Writing tests for existing code part 2](https://www.youtube.com/watch?v=NI5IGAim8XU)
    - [Video - Minimal Testing Approach](https://www.youtube.com/watch?v=jxqGsJEhiAg&list=PLC0nd42SBTaPYSgBqtlltw328zuafaCzA)
    - [Video - Test Driven Development in Python](https://www.youtube.com/watch?v=B1j6k2j2eJg&list=PLC0nd42SBTaPYSgBqtlltw328zuafaCzA)

- Debugging with VSCode

    - [Official Documentation](https://code.visualstudio.com/docs/editor/debugging)
    - [Video - Everything You Need to Know about Debugging in VSCode](https://www.youtube.com/watch?v=XmpIBsnc3xU)

- Git

    - Branch cleanup - Remove Dead Branches and/or merged branches from your repository
    - [Learn Git Branching](https://learngitbranching.js.org/)
    - Commit often, commit small
        - If you can't clearly describe your commit in a single, concise sentence, your commit is probably too big.
    - Branches are free - different ideas/approaches should be implemented be in different branches
        - Same goes for trying different solutions/workarounds for the same problem
        - Never work directly in `main` branch, follow [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)

- Adding docstrings at Module level (top of each .py file) to explain, at a high level, what the module does

    - [Video - Writing good documentation for your code](https://www.youtube.com/watch?v=L7Ry-Fiij-M)

## Free structured courses

- [Fullstack Deep Learning course](https://fullstackdeeplearning.com/course/2022/) - **Highly recommended!**

## Geospatial Resources

- [Awesome GIS](https://github.com/sshuair/awesome-gis)

## Improving and Optimizing

- How to manage configurations better
    - [Video - General good advice and intro to Hydra](https://www.youtube.com/watch?v=tEsPyYnzt8s)
    - For a straightforward approach, the Python dictionaries and configuration file based approaches can be combined (using dictionaries in python files as configuration files)
- Profiling Machine Learning
    - [Pytorch profiler](https://pytorch.org/tutorials/beginner/profiler.html)
    - [Pytorch Lightning basic profiler](https://lightning.ai/docs/pytorch/stable/tuning/profiler_basic.html)
    - [Pytorch Lightning advanced profiler](https://lightning.ai/docs/pytorch/stable/api/lightning.pytorch.profilers.PyTorchProfiler.html)
    - [Tensorboard profiler](https://pytorch.org/tutorials/intermediate/tensorboard_profiler_tutorial.html)
- Optimizing Machine Learning
    - Data, dataloader and memory related
        - [Dask best practice](https://docs.dask.org/en/latest/array-best-practices.html)
        - [Pytorch ChunkDataset class](https://pytorch.org/cppdocs/api/classtorch_1_1data_1_1datasets_1_1_chunk_dataset.html)
        - [Numpy Memory Mapping](https://numpy.org/doc/stable/reference/generated/numpy.memmap.html)
        - [Using workers with Pytorch](https://pytorch.org/docs/stable/data.html)
        - General memory optimization strategies:
            - Data chunking and sharding
                - [What is chunking](<https://en.wikipedia.org/wiki/Chunking_(computing)>)
                - [What is sharding](<https://en.wikipedia.org/wiki/Shard_(database_architecture)>) (Database concept that also applies to some data formats)
                - [Using chunks with xarray](https://docs.xarray.dev/en/stable/user-guide/dask.html)
                - [Chunking and sharding using the Zarr format](https://zarr.readthedocs.io/en/latest/user-guide/performance/#chunk-size-and-shape)
            - Batch processing/loading
            - Good management of closing files (using the "with" statement instead of manually opening and closing files)
            - Using advanced data modules and dataloaders (like in the case of Pytorch) that already take batch/chunking into account
            - Making sure only required data/elements are kept in memory or saved
