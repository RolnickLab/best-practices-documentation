---
description: use your environment inside DRAC jobs, including syncing from the uv cache.
---

# How to Use Your Environment in DRAC Jobs

DRAC recommends using pre-built Python wheels and
[building your virtual environment inside each job](https://docs.alliancecan.ca/wiki/Python#Creating_virtual_environments_inside_of_your_jobs).
That works when all your dependencies are available as
[pre-built wheels](env_creation_drac.md#pre-built-python-wheels-and-available-modules).

If your project needs newer or missing versions, and your cluster's compute nodes have no
internet access (check the cluster's page on the
[DRAC wiki](https://docs.alliancecan.ca/wiki/National_systems)), you can't install them
inside a running job. Instead, build an environment on a login node and reuse it in your
jobs. This page describes two ways to do that.

!!! warning "Lightly tested"

    Both approaches are lightly validated. Check the results on your own project before
    relying on them.

## Prerequisites

- An environment created with `virtualenv`, as described in
    [How to Create a Virtual Environment on DRAC](env_creation_drac.md). Do not create it
    with `uv venv`: these workflows fail with uv-created environments.
- Dependencies installed on the login node with `uv sync`. This also populates your `uv`
    cache, which the first approach relies on.

To try the approaches with a test project:

```shell
module load python/3.12
mkdir -p test-uv && cd test-uv
virtualenv --no-download .venv
uv init --package --build-backend hatch -p 3.12
uv add torch numpy
uv sync
```

## Sync from the uv cache

This approach creates a new environment in `$SLURM_TMPDIR` and installs dependencies
from your `uv` cache with `uv sync --offline`.

`UV_PROJECT_ENVIRONMENT` tells `uv sync` to install into the job's environment instead
of the project's `.venv` (see
[`UV_PROJECT_ENVIRONMENT`](https://docs.astral.sh/uv/reference/environment/#uv_project_environment)).

```bash
#!/bin/bash
#SBATCH --account=ctb-drolnick
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --mem-per-cpu=8G
#SBATCH --cpus-per-task=1
#SBATCH --time=0-01:15
#SBATCH --tmp=5G
#SBATCH --output=sync-env-%j.txt
set -euo pipefail

module load python/3.12

# Create and activate a venv in SLURM_TMPDIR
virtualenv --no-download $SLURM_TMPDIR/.venv
source $SLURM_TMPDIR/.venv/bin/activate

# Install from the uv cache. Change the path below to your repository.
cd ~/git-repositories/test-uv && \
    UV_PROJECT_ENVIRONMENT=$SLURM_TMPDIR/.venv uv sync --no-progress --link-mode=copy --offline

# Test the installation
python3 --version
python3 -c "import torch; print(torch.cuda.is_available()); t = torch.rand(10, 10).cuda(); print(t.device)"
```

Known issues:

- The install step sometimes hangs. The cause is unknown; heavy read/write load from
    other users on the same nodes or drives is a possibility.
- With a full dependency list, installation can take 45 minutes or more.

## Copy a pre-built `.venv` to `$SLURM_TMPDIR`

This approach copies an existing environment into the job. In testing, it took a few
minutes even with a full dependency list.

First, on the login node, zip the environment from the root of your repository:

```shell
zip -ry venv.zip .venv
```

Then, in your job script, copy and unzip it. The copied scripts in `../../../../.venv/bin`
(`activate`, `pip` and other console scripts) still contain the original path, so the
script rewrites that path to the new location:

```bash
#!/bin/bash
#SBATCH --account=ctb-drolnick
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --mem-per-cpu=8G
#SBATCH --cpus-per-task=1
#SBATCH --time=0-00:30
#SBATCH --tmp=5G
#SBATCH --output=copy-env-%j.txt
set -euo pipefail

# Change the path below to your repository.
REPO_DIR=~/git-repositories/test-uv
ORIGINAL_VENV=$REPO_DIR/.venv

module load python/3.12

# Copy and unzip the environment
cp $REPO_DIR/venv.zip $SLURM_TMPDIR/venv.zip
unzip -q $SLURM_TMPDIR/venv.zip -d $SLURM_TMPDIR/
rm $SLURM_TMPDIR/venv.zip

# Point the copied scripts to the new location (text files only, symlinks are skipped)
grep -lI --directories=skip "$ORIGINAL_VENV" $SLURM_TMPDIR/.venv/bin/* \
    | xargs -r sed -i "s#$ORIGINAL_VENV#$SLURM_TMPDIR/.venv#g"
source $SLURM_TMPDIR/.venv/bin/activate

# Fail instead of silently running the original environment over the network
if [[ "$VIRTUAL_ENV" != "$SLURM_TMPDIR/.venv" ]]; then
    echo "Wrong environment active: $VIRTUAL_ENV" >&2
    exit 1
fi

# Test the installation
python3 --version
python3 -c "import torch; print(torch.cuda.is_available()); t = torch.rand(10, 10).cuda(); print(t.device)"
```

!!! warning "Check the active environment"

    Recent versions of `virtualenv` hardcode the original path in `activate` and only fall
    back to the copied location if the original no longer exists. On DRAC, the original
    still exists on the shared filesystem, so without the path rewrite your job silently
    runs the original environment over the network. The `VIRTUAL_ENV` check above stops
    the job if that happens.
