---
description: path handling with `pathlib`.
---

# How to Manage Paths and Other File and Folder Wizardry

## Managing Paths

[Pathlib](https://docs.python.org/3/library/pathlib.html) is strongly recommended for everything that is path manipulation, getting filenames, extensions, parent folder, etc.

It is highly effective and streamlined compared to manually manipulating strings, and takes care of Operating System related particularities. It also makes the code simpler to understand, cleaner and more portable.

Pathlib also comes with glob functionalities to find files and search directories.

### The importance of dynamically created paths

Relative paths are fragile and hard coded paths don't work for other people/environments.

Using dynamically created paths allow everyone in a project to use internally created variables that work for everyone, regardless of their environment or setup.

#### The lab-uv-template implementation

The [lab-uv-template](../../templates/template_basic.md) splits paths in two types:

| Type                                           | Where it is defined                                     | Example                                       |
| :--------------------------------------------- | :------------------------------------------------------ | :-------------------------------------------- |
| Fixed, relative to the repository              | `src/core/paths.py`                                     | `PROJECT_ROOT`, `CONFIGS_PATH`, `SCRIPTS_DIR` |
| Different on each machine (data, caches, etc.) | `.env`, read by `EnvSettings` in `src/core/settings.py` | `DATA_DIR`                                    |

Fixed paths are resolved from the location of the module itself, so they work wherever the repository is cloned:

```python
#
# src/core/paths.py
#
from pathlib import Path

# APP_ROOT is the package folder (src/core/),
# resolved from the full path of this file
APP_ROOT = Path(__file__).resolve().parent

# PROJECT_ROOT is the root of the repository, two levels above the package
PROJECT_ROOT = APP_ROOT.parent.parent

CONFIGS_PATH = PROJECT_ROOT / "configs"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"
```

Data usually lives somewhere else on each machine (`~/data` locally, `$SCRATCH` on a cluster), so `DATA_DIR` is set once per machine in your git-ignored `.env` file. If unset, it defaults to `<project_root>/data`.

```bash
# .env
DATA_DIR="/network/scratch/u/username/my_project"
```

All of these are importable from the package (`core` by default, or the name you gave it):

```python
from core import DATA_DIR, SCRIPTS_DIR

dataset_path = DATA_DIR / "my_dataset"
script_list = SCRIPTS_DIR.rglob("*.sh")
```

To add a new path, put it in `paths.py` if it is fixed, or add a field to `EnvSettings` if it changes per machine. See the [env layer of the configuration management page](../../templates/config_management.md#env-layer).

#### Quick and dirty implementation in existing projects

Adding and using variables like `APP_ROOT` and `DATA_DIR` is quite straightforward and inspiration can be taken from the lab templates (example in above).

As for using an `.env` file, you can get started with using the [pydotenv](https://github.com/theskumar/python-dotenv) library.

Ex:

```python
### .env
DATA_DIR = "/network/scratch/u/username/my_project"

### main module's __init__.py
from dotenv import load_dotenv

load_dotenv()

### model.py
import os
data_path = os.getenv("DATA_DIR")
```

## Symbolic links, or how to link your $SCRATCH to your repository's `data/` folder

Setting `DATA_DIR` in `.env` is the simplest option in projects based on the lab templates. Symbolic links are an alternative when you can't use it, for example in a project that doesn't follow the templates, or when a team wants every dataset to appear under the repository's `data/` folder.

Datasets tend to be stored in a variety of places and differ from person to person. Sometimes, the precise location can even vary for a single user if they work both on a local computer and on a SLURM compute cluster.

Datasets are large and on the various research clusters, we can't store them in our home drives. The same can be true on workstations, where data storage can be handled through mounted server drives.

This is where [symbolic links](https://en.wikipedia.org/wiki/Symbolic_link), or symlinks, come into play!

Let's examine a potential scenario:

- I have a dataset in a folder on my scratch partition, like so : `$SCRATCH/my_dataset`
- I have my repository cloned here on the cluster : `$HOME/projects/my_repository`
    - I have a `data/` folder in my repository : `$HOME/projects/my_repository/data`

To solve my data access problem, I can create a symlink between my dataset folder and my repository:

```bash
ln -s $SCRATCH/my_dataset $HOME/projects/my_repository/data
```

I will now have a new folder in my repository that links to my dataset on scratch `$HOME/projects/my_repository/data/my_dataset`:

```bash
$ ls $HOME/projects/my_repository/data

lrwxrwxrwx  1 user group      44 May 12 14:30 my_dataset -> $SCRATCH/my_dataset
```

Now, let's say that the whole project team agrees that by convention, where ever they choose to store their dataset, they will always store it in a folder named `my_dataset`, and always create a symbolic link to it in the project's `data/` folder.

Since our `DATA_DIR` in the template defaults to `<project_root>/data` when it is not set in `.env`, all team members will then be able to use the following in their code. It will work for everyone, without the need to customize the paths or adapt the code for different environment:

```python
from core import DATA_DIR

dataset_name = "my_dataset"
dataset_path = DATA_DIR / dataset_name

# Do something with dataset_path
```

The same can also be done for individual files.

Each team members will need to create their own symlinks to start working, but it is only necessary once per environment and straightforward to document.

For more information on how to use symlink, [see this tutorial](https://www.freecodecamp.org/news/symlink-tutorial-in-linux-how-to-create-and-remove-a-symbolic-link/).
