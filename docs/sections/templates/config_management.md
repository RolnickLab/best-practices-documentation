# Configuration Management

The [lab-uv-template](https://github.com/RolnickLab/lab-uv-template) and the
[lab-advanced-template](https://github.com/RolnickLab/lab-advanced-template) split project
configuration into three layers. This page explains what each layer is for and how to
decide where a value belongs. For step-by-step instructions, follow the links to each
template's own documentation.

## The three layers

| Layer          | File                             | Loaded by          | Committed? | Holds                                                    |
| :------------- | :------------------------------- | :----------------- | :--------- | :------------------------------------------------------- |
| **Env**        | `.env`                           | `EnvSettings`      | No         | Per-machine values: data paths, credentials, API keys.   |
| **App**        | `configs/app_ini.yaml`           | `AppSettings`      | No         | Per-user behavior that does not affect results: logging. |
| **Experiment** | `configs/experiment/<name>.yaml` | `ExperimentConfig` | Yes        | Per-run machine learning (ML) parameters.                |

All three are typed [pydantic](https://docs.pydantic.dev/) models. A wrong type or an
unknown key fails when the config loads, not halfway through a training run.

## Why separate them

Each layer answers a different question:

- **Env:** *Where am I running?* The same code runs on your laptop, on Mila and on DRAC.
    Paths and credentials change between machines; the code should not.
- **App:** *How should the project behave for me?* A log level changes what you see, not
    what you compute.
- **Experiment:** *What am I training?* These values change results, so they are committed,
    reviewed, and logged with every run.

Mixing them causes concrete problems. A data path in an experiment file breaks the run on
every other machine. A learning rate in `.env` never appears in code review or in the run's
logs. A secret in `configs/` ends up in git history.

### Where does a value go?

Ask these questions in order:

1. Is it a secret, or does it differ between machines/collaborators? Put it in `.env`.
2. Does it change the results of a run? Put it in `configs/experiment/`.
3. Otherwise, put it in `configs/app_ini.yaml`.

## Env layer

`.env` is a git-ignored file at the project root. Each machine has its own copy, created
from the committed `.env.example`.

```bash
# .env
DATA_DIR="/network/scratch/u/username/my_project"
WANDB_API_KEY="your-wandb-api-key"
```

Values your code reads get a typed field on `EnvSettings`. `DATA_DIR` ships with the
template and is re-exported as a `pathlib.Path`:

```python
from core import DATA_DIR

checkpoint = DATA_DIR / "checkpoints" / "run_01.pt"
```

The template also loads `.env` into `os.environ`, so tools that read environment variables
directly, like `wandb` or GDAL, see the values without extra code.

See [`.env.example`][uv-env-example] and the docstring of
[`src/core/settings.py`][uv-settings] to add a variable.

## App layer

`configs/app_ini.yaml` is a git-ignored copy of the committed `app_ini.yaml.example`. It
holds settings that tune how the project behaves for you, such as the log level:

```yaml
# configs/app_ini.yaml
logging:
  log_level: debug
```

```python
from core.settings import get_app_settings

level = get_app_settings().logging.log_level
```

The rule for this layer: **an app setting must not change results.** If it does, it is an
experiment parameter.

See the docstring of [`src/core/settings.py`][uv-settings] to add a parameter.

## Experiment layer

Each file in `configs/experiment/` describes one run. Shared building blocks live in group
folders (`model/`, `dataset/`, `optimizer/`, `tracking/`), and an experiment picks them in
its `defaults:` list, then overrides only what it changes:

```yaml
# configs/experiment/linear_cifar10_lr1e4.yaml
defaults:
  - model: linear_example
  - dataset: cifar10_example
  - optimizer: adam_example
  - tracking: none_example
  - _self_           # keys below win over the groups

experiment_name: "linear_cifar10_lr1e4"
seed: 42

optimizer:
  lr: 0.0001
```

You run it by name, so a run always states which config it used:

```shell
$ uv run run-experiment linear_cifar10_lr1e4
```

Three properties make this layer safer than a plain dictionary:

- **Schema first.** A YAML key must exist as a field in
    [`src/core/experiment_config.py`][uv-experiment-config]. A typo fails at load time instead
    of silently training with the default.
- **Frozen.** The loaded config cannot be modified during the run.
- **Logged.** The fully merged config is logged at startup, so every run's output records
    exactly what it used.

!!! warning "The training code is a placeholder"

    `src/core/experiment.py` shows where each config group lands in training code, but it
    trains a linear layer on random tensors. Replace it with your own model, data and loop.

### Moving to Hydra

The file layout follows [Hydra](https://hydra.cc/docs/intro/)'s conventions, but the
built-in loader needs no extra dependency and supports only a subset of Hydra's
`defaults:` syntax. Switch to Hydra when you need command line overrides or `--multirun`
sweeps. Your YAML files and `ExperimentConfig` stay the same.

See [`configs/experiment/README.md`][uv-experiment-readme] for adding experiments, shared
blocks and parameters, enabling tracking, and switching to Hydra.

## Differences between templates

The configuration code is identical in both templates. Only the install and run commands
differ:

| Task                    | lab-uv-template                    | lab-advanced-template                           |
| :---------------------- | :--------------------------------- | :---------------------------------------------- |
| Install ML dependencies | `uv sync --extra ml`               | `make install-ml`                               |
| Run an experiment       | `uv run run-experiment <name>`     | `run-experiment <name>` (activated environment) |
| Install Hydra           | `uv sync --extra ml --extra hydra` | See the template's experiment README            |

## Template documentation

| Topic                           | lab-uv-template                                         | lab-advanced-template                                    |
| :------------------------------ | :------------------------------------------------------ | :------------------------------------------------------- |
| Overview of the layers          | [`README.md`][uv-readme]                                | [`README.md`][adv-readme]                                |
| Config folder                   | [`configs/README.md`][uv-configs-readme]                | [`configs/README.md`][adv-configs-readme]                |
| Experiment configs (full guide) | [`configs/experiment/README.md`][uv-experiment-readme]  | [`configs/experiment/README.md`][adv-experiment-readme]  |
| Env and app settings code       | [`src/core/settings.py`][uv-settings]                   | [`src/core/settings.py`][adv-settings]                   |
| Experiment schema               | [`src/core/experiment_config.py`][uv-experiment-config] | [`src/core/experiment_config.py`][adv-experiment-config] |
| Env variables                   | [`.env.example`][uv-env-example]                        | [`.env.example`][adv-env-example]                        |

[adv-configs-readme]: https://github.com/RolnickLab/lab-advanced-template/blob/main/configs/README.md
[adv-env-example]: https://github.com/RolnickLab/lab-advanced-template/blob/main/.env.example
[adv-experiment-config]: https://github.com/RolnickLab/lab-advanced-template/blob/main/src/core/experiment_config.py
[adv-experiment-readme]: https://github.com/RolnickLab/lab-advanced-template/blob/main/configs/experiment/README.md
[adv-readme]: https://github.com/RolnickLab/lab-advanced-template/blob/main/README.md#configuration-layers
[adv-settings]: https://github.com/RolnickLab/lab-advanced-template/blob/main/src/core/settings.py
[uv-configs-readme]: https://github.com/RolnickLab/lab-uv-template/blob/main/configs/README.md
[uv-env-example]: https://github.com/RolnickLab/lab-uv-template/blob/main/.env.example
[uv-experiment-config]: https://github.com/RolnickLab/lab-uv-template/blob/main/src/core/experiment_config.py
[uv-experiment-readme]: https://github.com/RolnickLab/lab-uv-template/blob/main/configs/experiment/README.md
[uv-readme]: https://github.com/RolnickLab/lab-uv-template/blob/main/README.md#configuration-layers
[uv-settings]: https://github.com/RolnickLab/lab-uv-template/blob/main/src/core/settings.py
