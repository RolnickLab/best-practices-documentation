---
description: use this when you need non-Python dependencies alongside your Python packages.
---

# How to Create a Conda Environment

Read the [Conda section](https://docs.mila.quebec/technical_reference/general_theory/python/#conda)
in Mila's documentation.

## Install Conda

If you still need to install a newer version of Conda, or if you want to install
it on your personal computer, we recommend `mamba`, which is a faster, lighter
package that shares the same interface as `conda`.

It allows access to the conda-forge channel. If you know how to use `conda`, you know
how to use `mamba`.

To install:

```bash
# Download
MINIFORGE_URL=https://github.com/conda-forge/miniforge/releases/latest/download
wget "$MINIFORGE_URL/Miniforge3-$(uname)-$(uname -m).sh"
bash Miniforge3-$(uname)-$(uname -m).sh -b -p $HOME/.miniforge3
```

```bash
# Adding [mamba] and [conda] to your '$HOME/.local/bin' directory
mkdir -p $HOME/.local/bin
ln -s $HOME/.miniforge3/condabin/conda $HOME/.local/bin/conda
ln -s $HOME/.miniforge3/condabin/mamba $HOME/.local/bin/mamba
```

```bash
# Add $HOME/.local/bin to PATH:
echo 'export PATH="$HOME/.local/bin:$PATH"' >> $HOME/.bashrc
```

```bash
# Cleanup
rm Miniforge3-$(uname)-$(uname -m).sh
```

After refreshing your shell, you should have access to the `mamba` CLI tool.

You can also initialize `mamba` for your shell using the following command. However,
you should NOT do this if you are installing mamba on the Mila Cluster, and please
DO NOT install mamba on the DRAC clusters.

To initialize `mamba` in your shell:

```
$HOME/.local/bin/mamba shell init --shell bash --root-prefix=$HOME/.mamba
```

## Environment Creation

To create a Conda Environment:

If you are on the Mila cluster and want to use the pre-installed `conda`:

```
module load anaconda/3
```

*If you decided to install miniforge, you can replace `conda` with `mamba` for all the commands below.*

Create an empty environment:

```
conda create -n <name_of_env> python=3.11
```

You can also create an environment from an environment file:

_environment.yml_

```
name: <name_of_environment>
channels:
  - conda-forge
dependencies:
  - python=3.12
```

And create the environment with the following command:

```
conda env create -f environment.yml
```

## Conda Environment Activation

Once created, the environment must be activated:

```
conda activate <name_of_environment>
```
