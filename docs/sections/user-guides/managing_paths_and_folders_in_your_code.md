# Managing Paths and Other File and Folder Wizardry

## Managing Paths

[Pathlib](https://docs.python.org/3/library/pathlib.html) is strongly recommended for everything that is path manipulation, getting filenames, extensions, parent folder, etc.

It is highly effective and streamlined compared to manually manipulating strings, and takes care of Operating System related particularities. It also makes the code simpler to understand, cleaner and more portable.

Pathlib also comes with glob functionalities to find files and search directories.

### The importance of dynamically created paths

Relative paths are fragile and hard coded paths don't work for other people/environments.

Using dynamically created paths allow everyone in a project to use internally created variables that work for everyone, regardless of their environment or setup.

Here is an example of how it is used in the [lab's templates](https://github.com/RolnickLab/lab-basic-template/blob/main/src/__init__.py), which make the variables usable anywhere in your package AND usable by different users without customization.

```python
#
# src/__init__.py
#
from pathlib import Path

# APP_ROOT is the src/ folder in the lab template, resolved based on the full path of the __init__.py file
APP_ROOT = Path(__file__).resolve().parent

# PROJECT_ROOT is the root of the repository, one level above the src/ module
PROJECT_ROOT = APP_ROOT.parent

# The rest are paths for the different folders of the repository
DATA_DIR = PROJECT_ROOT / "data"
CONFIGS_PATH = PROJECT_ROOT / "configs"
SCRIPTS_DIR = PROJECT_ROOT / "scripts"

# This is not present in the lab template, but can be a way to share the same
# variable in a project, as long as everyone in the project has access to `$SCRATCH`
# and stores their dataset folder in the same way 
BASE_DATA_PATH = Path(os.getenv("$SCRATCH", DATA_DIR))
DATASET_PATH = BASE_DATA_PATH / "project_dataset_folder"
DOWNLOAD_PATH = DATASET_PATH / "Download"

#
# src/utils.py
#
from src import SCRIPTS_DIR

my_script_path = SCRIPTS_DIR / "my_script.sh"

script_list = SCRIPTS_DIR.rglob("*.sh")
```

## Symbolic links, or how to link your $SCRATCH to your repository's `data/` folder

Handling relative paths like above works well inside a repository, but this doesn't help us for datasets.

Datasets tend to be stored in a variety of places and differ from person to person. Sometimes, the precise location can even vary for a single user if they work both on a local computer and on a SLURM compute cluster.

Datasets are large and on the various research clusters, we can't store then in our home drives. The same can be true on workstations, where data storage can be handled through mounted server drives.

This is where [symbolic links](https://en.wikipedia.org/wiki/Symbolic_link), of Symlinks, come into play!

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

All team members will then be able to use the following in their code, and it will work for everyone, without the need to customize the paths or adapt the code for different environment:

```python
from src import DATA_DIR

dataset_name = "my_dataset"
dataset_path = DATA_DIR / dataset_name

# Do something with dataset_path
```

The same could also be done for individual files.

Yes, individual team members will need to create their own symlinks to start working, but it is only necessary once per environment and extremely easy to document.

One single shell command line during a project's onboarding is a small price to pay for a code base that will just work everywhere, for everyone in a project 😄 !

For more information on how to use symlink, [see this tutorial](https://www.freecodecamp.org/news/symlink-tutorial-in-linux-how-to-create-and-remove-a-symbolic-link/).
