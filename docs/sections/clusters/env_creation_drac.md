# How to Create a Virtual Environment on DRAC

Read the [DRAC Python documentation](https://docs.alliancecan.ca/wiki/Python).

If you are also new to using Slurm clusters, please read
[Getting started with DRAC](https://docs.alliancecan.ca/wiki/Getting_started) and
[How to run jobs on the DRAC cluster](https://docs.alliancecan.ca/wiki/Running_jobs)

Below are simplified steps on how to create and manage a virtual environment on the
DRAC cluster. To use that environment inside a running job, see
[How to Use Your Environment in DRAC Jobs](env_drac_jobs.md).

## Before you start

Working on multiple clusters requires careful management of project dependencies.
Different versions of the same libraries can have different secondary dependencies and
their behavior can change.

While usually only true for major version changes (i.e. version X.2.1, where "X" is the
number that changes), sometimes minor version changes (i.e. 2.X.0) can also introduce
breaking changes, like function names changing, functions not working the same way or
even being removed. If you can't reproduce your environment reliably, moving between
clusters will be a lot harder.

If your project has been initiated somewhere else, either on your own workstation
or on the Mila cluster, chances are you are using the most recent (at the time of your
project's creation) versions of your Python libraries.

The first things to consider are therefore: Are those versions available in DRAC's
[pre-built wheels](#pre-built-python-wheels-and-available-modules), and do I need to use
these pre-built versions?

If downgrading a library to match the version available on DRAC requires drastic changes
to your code because of breaking changes between those versions, you might be better off
not using the DRAC version if you don't have the time to make these changes (or don't
want to break your code in other environments outside DRAC).

## Creating an environment on the DRAC cluster

The preferred method of creating a virtual environment for the DRAC cluster is
with `virtualenv`.

A Python module is loaded by default on DRAC.

To see the available modules:

```shell
module avail python
```

To load a particular module (assuming 3.12 is available):

```shell
module load python/3.12
```

Then create and activate the environment:

```shell
virtualenv --no-download <PATH_TO_ENV>
source <PATH_TO_ENV>/bin/activate
```

!!! warning "Do not use `uv venv` on DRAC"

    Creating an environment with `uv venv` on DRAC can cause problems, most probably
    because of the custom indexing and Python wheels (exact reason not confirmed yet).
    Create the environment with `virtualenv` as shown above, then use `uv` to manage
    dependencies inside it.

## Recommended build tool on DRAC

For the time being, [uv](../python/pkg_uv.md) works better and faster on DRAC than
[poetry](../python/pkg_poetry.md). You can still use `poetry`, but expect to use
workarounds to get things working.

### Poetry version concerns

As of this writing (March 2026), newer versions of `poetry`, `>=2.0.0` can cause
problems on DRAC when trying to resolve dependencies when installing projects and adding
new dependencies.

For example, installing `numpy` with `poetry>=2.0.0` fails on Rorqual because of limitations
on running processes on login nodes, but works on Fir, albeit slower.

If you encounter such issues, reinstall `poetry` at a lesser version:

```shell
pipx install "poetry<2.0.0"
```

## Pre-built Python wheels and available modules

DRAC offers pre-built Python wheels for commonly used libraries. You can consult the [pre-built Python wheels list](https://docs.alliancecan.ca/wiki/Available_Python_wheels).

However, many libraries, or newer versions of those libraries, are not available through
those wheels.

For some libraries, like Pytorch or scientific libraries like Numpy, it can be
better/simpler to use the pre-built versions.

For secondary or simple utility libraries, like `pytest`, `ruff` or `requests`, using
versions from the pre-built wheels might not be critical or even preferred, as using
the latest versions might be better overall.

While there are generally no problems with building your virtual environment with
Pypi versions of the libraries on DRAC, sometimes this can lead to poorer performance and/or
runtime errors. What's more, if your cluster's compute nodes have no internet access
(check the cluster's page on the [DRAC wiki](https://docs.alliancecan.ca/wiki/National_systems)),
you won't be able to install PyPI packages inside your job
([as recommended here](https://docs.alliancecan.ca/wiki/Python#Creating_virtual_environments_inside_of_your_jobs)).
See [How to Use Your Environment in DRAC Jobs](env_drac_jobs.md) for workarounds.

Do note that building your environment inside your job can help with some performance
issues, but it is not required.

**Important note**
While working on DRAC with pre-built Python wheels, the use of the `poetry.lock` file is not recommended;
use [Tilde requirements](https://python-poetry.org/docs/dependency-specification/#tilde-requirements)
instead to ensure reproducibility across different environments.

## Managing dependencies on DRAC

### The three choices

- Don't use pre-built wheels at all
- Limit yourself exclusively to DRAC's pre-built wheels, and code anything that's
    missing yourself.
- Use a mix of the 2.

The first two approaches are simple, but using a mix of dependency sources will
require careful tracking and documentation.

Dependencies intended to be installed from pre-built wheels should go in the main
dependency section of the `pyproject.toml` file, while other
dependencies should be added to an optional dependency group, which can then be installed
with `poetry` or `uv`.

For example, in a project using `poetry`, dependencies intended to be installed from
DRAC's pre-built wheels should be added manually in the `[tool.poetry.dependencies]`
section of the `pyproject.toml` file.

### Installing pre-built wheels with pip

This follows the official [DRAC documentation](https://docs.alliancecan.ca/wiki/Python#Creating_and_using_a_virtual_environment)
for offline installation from pre-built wheels.

With your environment active, install your package and its dependencies from the
cluster's wheelhouse using `pip` with the `--no-index` flag, from the root of your
repository:

```shell
pip install -e . --no-index
```

Limitations of this method:

- This `pip` command only installs your **main dependencies** (from the
    `[project.dependencies]` section of `pyproject.toml`).
- It **cannot install optional dependency groups** (like `dev` or `docs`). You must
    manually install any required development tools (like `pytest`) using the same
    `pip install <tool> --no-index` command.

### Installing pre-built wheels with uv

To install dependencies from DRAC's wheelhouse with `uv`, use the `--offline` flag, with
either `sync` or `add`:

```shell
uv sync --offline
```

You should also consider updating your `pyproject.toml` file with the following:

```toml
[tool.uv]
python-preference = "system"

## From https://docs.astral.sh/uv/reference/settings/#index-strategy:
## "Only use results from the first index that returns a match for a given package name."
## In other words: only get the package from PyPI if there isn't a version of it in the DRAC wheelhouse.
# index-strategy = "first-index"

## "Search for every package name across all indexes, exhausting the versions from the first index before
##  moving on to the next"
## In other words: Only get the package from PyPI if the requested version is higher than the version
## in the DRAC wheelhouse.
# index-strategy = "unsafe-first-match"

## "Search for every package name across all indexes, preferring the "best" version found.
##  If a package version is in multiple indexes, only look at the entry for the first index."
## In other words: Consider all versions of the package DRAC + PyPI, and use the version that best matches
## the requested version. In a tie, choose the DRAC wheel.
index-strategy = "unsafe-best-match"

[[tool.uv.index]]
name = "drac-gentoo2023-x86-64-v3"
url = "/cvmfs/soft.computecanada.ca/custom/python/wheelhouse/gentoo2023/x86-64-v3"
format = "flat"

[[tool.uv.index]]
name = "drac-gentoo2023-generic"
url = "/cvmfs/soft.computecanada.ca/custom/python/wheelhouse/gentoo2023/generic"
format = "flat"

[[tool.uv.index]]
name = "drac-generic"
url = "/cvmfs/soft.computecanada.ca/custom/python/wheelhouse/generic"
format = "flat"
```

### Reproducibility

If using any dependencies from the DRAC pre-built wheels, you will still need to
document the versions in a way that users outside DRAC can still use your code.

For example, the requests library *on July 24th, 2024*

- Version available on DRAC : `2.31.0`
- Full version name (what we see with `pip list`) : `requests==2.31.0+computecanada`
    - This version is not available outside DRAC
- How to add it to the pyproject.toml:
    - If not on DRAC, you can use poetry to add it using `poetry add "requests>=2.31.0,<2.32.0"`
    - If on DRAC, add it manually to the pyproject.toml file under the `[tool.poetry.dependencies]` section :
        `requests = ">=2.31.0,<2.32.0"`

This will help ensure reproducibility between environments even when using pre-built
wheel versions of Python dependencies.
