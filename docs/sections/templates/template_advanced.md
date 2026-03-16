# Project Templates - Advanced

## 🚀 Description

The [lab advanced template](https://github.com/RolnickLab/lab-advanced-template) features automation and advanced tools. This is ideal for collaborative teams working on larger, more complex research projects.

The purpose of this template is to help with **code quality**, **project structure**, and **reproducibility** while enabling best practices for long-term maintenance.

This template is not intended for quick experiments or simple code publication. There is a steeper learning curve (though still accessible) associated with its advanced features, though they are necessary for ensuring high standards in professional, large-scale software development.

## ✨ Features

- **Modern Tooling:** Pre-configured for a fast, modern stack.
    - **Dependency Management:** Your choice of `uv` or `Poetry`.
    - **Easier Conda Management:** Baked in conda environment support - Never install your dependencies in the wrong environment again!
    - **Linting & Formatting:** Integrated tools for instant feedback and formatting.
    - **Automation:** Includes a simple `pre-commit` configuration to enforce quality, and multiple and more thorough QA tools managed with `nox`.
- **Practical Automation:** Integrated `Makefile` that abstracts the complicated bits in complex/long-term projects.
- **Reproducibility:** Strong focus on lock files to ensure consistent environments.
- **Cluster-Ready:** Includes detailed documentation for challenging environments like the DRAC and Mila clusters.

## 📋 Requirements

This project has only been tested in a Linux (Debian based) environment and assumes some basic tools for development are already installed.

The project uses a `Makefile` to automate most operations. If `make` is available on your machine there's a good chance this will work.

More information about the different targets [can be found here in the template](https://github.com/RolnickLab/lab-advanced-template/blob/main/.make/README.md).

## ⚖️ Choosing Your Flavor: `uv` vs. `Poetry`

This template comes in two flavors, each built around a different dependency management tool.

- [UV Version](https://github.com/RolnickLab/lab-uv-template)
- [Poetry version](https://github.com/RolnickLab/lab-poetry-template)

To help you choose, here is a comparison:

| Feature              | `uv`                                                                | `poetry`                                                                                                                                                                        |
| :------------------- | :------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Maturity**         | Newer. Still evolving, potential for breaking changes.              | Mature, stable, and feature-complete.                                                                                                                                           |
| **Speed**            | **Extremely fast.** A key design goal.                              | Slower, but generally acceptable for most projects.                                                                                                                             |
| **Primary Use**      | Excellent all-in-one replacement for `pip`, `pip-tools`, `venv`.    | Strong, established workflow for **building and publishing** libraries.                                                                                                         |
| **Environment Sync** | `uv sync` is the primary mechanism. Cannot sync with a `conda` env. | `poetry install` works well with most virtual envs (conda, pyenv, etc.).                                                                                                        |
| **Python Version**   | **Manages Python versions** itself (e.g., `uv python install`).     | **Up until recently did not** manage Python versions, requiring an external tool (`pyenv`, `conda`). Newer versions allow similar functionality (e.g., `poetry python install`) |
| **Adoption**         | Gaining adoption very rapidly.                                      | Still extremely popular and a community standard.                                                                                                                               |

**Recommendation:**

- Use **`uv`** for speed, simplicity, and all-in-one tooling, especially if you are not publishing a library.
- Use **`poetry`** for its mature ecosystem, especially if you plan to publish your package to PyPI.

> **💡 Note on Non-Python Dependencies:**
> If you have non-python dependencies, like [gdal](https://gdal.org/en/stable/), [CDO](https://code.mpimet.mpg.de/projects/cdo) or [ESMFpy](https://earthsystemmodeling.org/esmpy/#download-and-install) (generally related to geospatial packages in lab projects), it's usually much easier to install using `conda`. On the Mila cluster, it is often the only way to install them short of using Singularity containers. On the DRAC clusters, they are usually available as modules that can be loaded.
>
> If you do not have such requirements, both approaches (`uv` or `poetry`) are completely valid.

______________________________________________________________________

## 🏁 Getting Started

Follow the *Template Initialization* steps found in the repository's [README.md](https://github.com/RolnickLab/lab-advanced-template/blob/main/README.md) to get your project up and running.

### 1. Set Up Your Environment

Your project requires a virtual environment to manage dependencies.

**Python Version Management**

You must have a specific version of Python available to create your environment.

- On **compute clusters** (Mila, DRAC), you can load different Python versions using `module load python/...`.
- You can also use `uv`, `poetry`, `conda` or even `pyenv` to manage your available Python versions.

#### Choosing your package manager

Once you have a base environment (or even just a base Python install), you need to install `uv` or `poetry`.

- [How to install uv](uv.md#install-uv)
- [How to install poetry](poetry.md#installing-poetry)
    - **Cluster Users:** Please read the [Poetry on a cluster](poetry.md#considerations-when-using-poetry-in-a-compute-cluster-environment) guide.

### 2. Environment Creation Guides

For detailed instructions on creating a base environment in different systems, see the documentation:

- [How to create a Conda environment](conda.md)
- [How to create a virtual environment for the Mila cluster](environment_creation_mila.md)
- [How to create an environment for the DRAC cluster](environment_creation_drac.md)

### 3. Install Dependencies

There are a few installation targets available through the `Makefile`.

Generally, `make install` is the most useful, but the others can have their uses. For example, using `make install-package` is great for an environment where you will only be executing your code and do no development.

Alternatively, with your environment active and your build tool installed, you can install the project dependencies directly.

#### Method 1: Primary (Recommended)

This method uses the lock file (`uv.lock` or `poetry.lock`) to ensure a reproducible installation of all dependencies, including development tools.

1. Make sure your virtual environment is active.

2. Run the appropriate command for your chosen tool:

    ```bash
    # For UV
    uv sync

    # For Poetry
    poetry install
    ```

#### Method 2: Alternative (Editable Pip Install)

You can also install the package using `pip`. This is **not recommended for reproducibility** but can be useful in specific situations (like some cluster workflows).

1. Make sure your virtual environment is active.

2. Run the installation command:

    ```bash
    # For UV (use uv's pip)
    uv pip install -e .

    # For standard pip (if not using uv)
    pip install -e .
    ```

> **Warning: Understanding this Alternative**
>
> - **What it does:** Installs your local package in "editable" (symlinked) mode and installs its main dependencies.
> - **Con:** **This method IGNORES lock files.** `pip` will resolve dependencies from scratch, meaning you might get different package versions than your teammates or production, breaking reproducibility.
> - **Con:** This method **will not install "group" dependencies** (e.g., `dev` or `docs` groups defined in `pyproject.toml`). You would have to install tools like `pytest` or `ruff` manually.

______________________________________________________________________

## 🛠️ Useful Makefile Targets for Development

The integrated Makefile simplifies many common development tasks.

To run linting checks with `flake8`, `pylint`, `black`, `isort` and `docformatter`:

```shell
make check-lint
```

To fix linting with `autoflake`,`autopep8`,`black`, `isort`, `flynt` and `docformatter`:

```shell
make fix-lint
```

To run a `pre-commit` check before actually committing:

```shell
make precommit
```

To run tests:

```shell
make test
```

### The use of Nox

Behind the scenes, the targets in this section make use of the [Nox automation tool](https://nox.thea.codes/en/stable/).

The configurations can be found in the [noxfile.py](https://github.com/RolnickLab/lab-advanced-template/blob/main/noxfile.py) file.

For more information about how `nox` is used in this project, see [Nox session descriptions](nox.md).

### Experimental targets

The `ruff` tool is now also available in the makefile. This tool is not yet integrated into the `pre-commit` configuration and should be used, optionally, as a complement to the other code quality tools.

To run linting using `ruff`:

```shell
make ruff
```

To run linting using `ruff` and fix automatically fixable warnings:

```shell
make ruff-fix
```

To run code formatting using `ruff`:

```shell
make ruff-format
```

For more information of `ruff`, see its [official documentation here](https://docs.astral.sh/ruff/).

______________________________________________________________________

## 🖥️ Cluster-Specific Setup (Mila & DRAC)

Working on compute clusters often requires special considerations.

### General Cluster Documentation

- [Environment Creation on Mila](environment_creation_mila.md)
- [Environment Creation on DRAC](environment_creation_drac.md)
- [Migrating to DRAC](migrating_to_drac.md)

### DRAC Specific Installation Directives

This section applies if you are working on DRAC nodes, especially those **without internet access** and you want to build your environment inside a compute job. On nodes with internet (like on the Rorqual cluster), you can follow the standard `Getting Started` guide.

This process follows the official [DRAC documentation](https://docs.alliancecan.ca/wiki/Python#Creating_and_using_a_virtual_environment) for offline installation from pre-built wheels.

It is common practice, though not enforced, to re-create your Python environment inside your job submission script.

1. Create your environment as specified in [environment_creation_drac.md](environment_creation_drac.md). This typically involves loading a Python module and creating a `venv`.

2. Activate the environment.

3. Install your package and dependencies from the cluster's wheelhouse using `pip` with the `--no-index` flag.

    ```bash
    # Make sure your venv is active
    # source /path/to/your/venv/bin/activate

    # Install using pip from the pre-built wheels
    pip install -e . --no-index
    ```

    **Limitations of this method:**

    - This `pip` command will only install your **main dependencies** (from the `[project.dependencies]` section of `pyproject.toml`).
    - It **cannot install optional dependency groups** (like `dev` or `docs`). You must manually install any required development tools (like `pytest`) using the same `pip install <tool> --no-index` command.

Do note that there are also specific workarounds, both for `uv` and `poetry` instead of using `pip` like presented above.
