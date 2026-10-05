# Project Templates - Basic

## 🚀 Description

Repository templates that focus on simplicity and ease of use. This is ideal for quick projects, experiments, or code publication.

The purpose of these templates is to help with **code quality**, **project structure**, and **reproducibility**.

These templates are not intended for large-scale libraries or applications that will be maintained over time. Several things are missing (like detailed change logs, issue templates, and advanced coding standards), though they can be expanded for such uses.

## ✨ Features

- **Modern Tooling:** Pre-configured for a fast, modern stack.
    - **Dependency Management:** Your choice of `uv` or `Poetry`.
    - **Linting & Formatting:** Integrated tools for instant feedback and formatting.
    - **Automation:** Includes a simple `pre-commit` configuration to enforce quality.
- **Reproducibility:** Strong focus on lock files to ensure consistent environments.
- **Cluster-Ready:** Includes detailed documentation for challenging environments like the DRAC and Mila clusters.

## ⚖️ Choosing Your Flavor: `uv` vs. `Poetry`

Going forward (September 2026), only the `uv` template will be maintained.

`Poetry` - the tool - can still be used, and converting from `uv` to `poetry` is now relatively
simple since the standardization of the `pyproject.toml` file format
(see [PEP621](https://peps.python.org/pep-0735/) and [PEP621](https://peps.python.org/pep-0621/)),
as well as the use of coding agents like Claude Code.

`Poetry` is still a very valid and useful tool, but for new projects, `uv` is recommended as
it fits our lab's use cases well.

If your project requires the use of `conda` environments, also consider the [lab-advanced-template](template_advanced.md).

- [UV version](https://github.com/RolnickLab/lab-uv-template)
- [Poetry version](https://github.com/RolnickLab/lab-poetry-template)

To help you choose, here is a comparison:

| Feature              | `uv`                                                                | `poetry`                                                                                                                                                                        |
| :------------------- | :------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Maturity**         | Newer. Still evolving, potential for breaking changes.              | Mature, stable, and feature-complete.                                                                                                                                           |
| **Speed**            | **Extremely fast.** A key design goal.                              | Slower, but generally acceptable for most projects.                                                                                                                             |
| **Primary Use**      | Excellent all-in-one replacement for `pip`, `pip-tools`, `venv`.    | Strong, established workflow for **building and publishing** libraries.                                                                                                         |
| **Environment Sync** | `uv sync` is the primary mechanism. Cannot sync with a `conda` env. | `poetry install` works well with most virtual envs (conda, pyenv, etc.).                                                                                                        |
| **Python Version**   | **Manages Python versions** itself (e.g., `uv python install`).     | **Up until recently did not** manage Python versions, requiring an external tool (`pyenv`, `conda`). Newer versions allow similar functionality (e.g., `poetry python install`) |
| **Adoption**         | Very strong adoption.                                               | Still extremely popular and a community standard.                                                                                                                               |

**Recommendation:**

- Use **`uv`** for speed, simplicity, and all-in-one tooling, especially if you are not publishing a library.
- Use **`poetry`** for its mature ecosystem, especially if you plan to publish your package to PyPI.

______________________________________________________________________

## 🏁 Getting Started

Follow the *Template Initialization* steps found in each repository's README.md to get your project up and running.

### 1. Set Up Your Environment

Your project requires a virtual environment to manage dependencies.

**Python Version Management**

You must have a specific version of Python available to create your environment.

- On **compute clusters** (Mila, DRAC), you can load different Python versions using `module load python/...`.
- You can also use `uv`, `poetry`, `conda` or even `pyenv` to manage your available Python versions.

#### Choosing your package manager

Once you have a base environment (or a base Python install), you need to install `uv` or `poetry`.

- [How to install uv](../python/pkg_uv.md#install-uv)
- [How to install poetry](../python/pkg_poetry.md#installing-poetry)
    - **Cluster Users:** Please read the [Poetry on a cluster](../python/pkg_poetry.md#considerations-when-using-poetry-in-a-compute-cluster-environment) guide.

### 2. Environment Creation Guides

For detailed instructions on creating a base environment in different systems, see the documentation:

- [How to Create a Conda Environment](../python/env_creation_conda.md)
- [How to Create a Virtual Environment on the Mila Cluster](../clusters/env_creation_mila.md)
- [How to Create a Virtual Environment on DRAC](../clusters/env_creation_drac.md)

### Using Conda with the Poetry Template

If you need to install non-Python dependencies alongside your Python packages, you can combine Conda and Poetry. This method is common if you already use `conda` or `mamba` as your primary environment manager.

1. **Create the Environment:**
    First, ensure you edit the `environment.yml` file in your repository to set your desired environment name.

    ```bash
    # Create the environment (mamba is recommended, but conda works too)
    mamba env create -f environment.yml
    ```

2. **Activate the Environment:**
    Activate your newly created environment (replace `core` with your chosen name if changed):

    ```bash
    mamba activate core
    ```

3. **Install Dependencies with Poetry:**
    Use `poetry` within the active Conda environment to manage your Python packages. Avoid installing Python dependencies with Conda to prevent conflicts.

    ```bash
    # This will install dependencies from pyproject.toml into the active conda env
    poetry install
    ```

4. **Install Pre-Commit Hooks:**

    ```bash
    # Set up git hooks for automatic code linting/formatting
    pre-commit install
    ```

See the [Using conda with poetry](../python/pkg_poetry.md#using-conda-with-poetry) guide for more details on managing conflicts and edge cases.

### 3. Install Dependencies

With your environment active and your build tool installed, install the project dependencies.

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

## 🖥️ Cluster-Specific Setup (Mila & DRAC)

Working on compute clusters often requires special considerations. See the
[Compute Clusters](../clusters/index.md) section, in particular:

- [How to Create a Virtual Environment on the Mila Cluster](../clusters/env_creation_mila.md)
- [How to Create a Virtual Environment on DRAC](../clusters/env_creation_drac.md),
    including installing dependencies from DRAC's pre-built wheels with `pip` or `uv`
- [How to Use Your Environment in DRAC Jobs](../clusters/env_drac_jobs.md)
