---
description: create a Python virtual environment on the Mila cluster.
---

# How to Create a Virtual Environment on the Mila Cluster

On the Mila cluster, both `venv` and `virtualenv` can be used to create a virtual
environment.

First, load the python module:

```
module load python/3.10
```

Then, for `venv`:

```
python3 -m venv <PATH_TO_ENV>
```

or for `virtualenv`:

```
virtualenv <PATH_TO_ENV>
```

where `<PATH_TO_ENV>` is where the environment will be created. It normally
should be inside your project's folder (but ignored by git), and is commonly named,
`.venv`.

- _On a side note, `.env` is generally reserved for a text file listing
    environment variables, used by various tools like `python-dotenv` and `docker compose`_

You can then activate your environment using the following commandline:

```
source <PATH_TO_ENV>/bin/activate
```

You can also directly use `poetry` or `uv` to manage and create virtual
environments that require other versions of python.
(See [pkg_uv.md](../../python/pkg_uv.md) and [pkg_poetry.md](../../python/pkg_poetry.md))
