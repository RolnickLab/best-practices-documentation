# Best Practices Documentation

Documentation for software and ML engineering best practices

You can access the published Github Pages here: [https://rolnicklab.github.io/best-practices-documentation/](https://rolnicklab.github.io/best-practices-documentation/)

For additions, modifications or mistake correction, [please open an issue here](https://github.com/RolnickLab/best-practices-documentation/issues), or implement it yourself by [opening a pull request](https://github.com/RolnickLab/best-practices-documentation/pulls)

## Wiki

Most of the sensitive information is contained in this [repository's Wiki here!](https://github.com/RolnickLab/best-practices-documentation/wiki)

## ProperDocs files

In this repository, the markdown files behind the lab's ProperDocs documentation Github Pages.

## 🐍 Python Version

This project uses **Python 3.12** and relies on a `Makefile` for standardized, reproducible commands.

You can read more about the makefile [here](.make/README.md).

## 📦 Package & Environment Management

- **Environment & Dependency Management:** **[uv](https://docs.astral.sh/uv/)** is the **recommended default** tool for fast, reliable dependency installation and virtual environment creation.
- **Configuration:** Review the project-level configurations in [Makefile.variables](Makefile.variables) or set individual preferences in `Makefile.private`.

## ⚡ Quick Start

First, make sure that either the project's [Makefile.variables](Makefile.variables) or your copy of the `Makefile.private` file ([Makefile.private.example](Makefile.private.example)) reflect your choice of configuration.

You can review your current active configurations using this command:

```bash
make info
```

You can list the available targets using this command:

```bash
make targets
```

### Install System Tools

If needed, run the command corresponding to your chosen stack to install the necessary system tools (e.g., `uv`, `poetry`, or `mamba`).

<details open>
<summary><strong>Stack: uv (Default)</strong></summary>

```bash
make uv-install
```

</details>

### 📦 Installing the Project

Once your tools are configured and installed, run the universal install command. This will create the environment and install all dependencies defined in pyproject.toml.

```bash
make install
```

### 🔌 Activating the Environment

```bash
# Works for uv, poetry, and conda configurations
eval $(make uv-activate)
```

## 🌐 Environment & Portability Note

This template is designed for reproducibility using the `lock` files (`uv.lock`).

## 🛠️ Development Workflow

### 📰 Adding content to the ProperDocs Pages

Follow these steps to update documentation or add new guides.

#### 1. Create a Branch

Create a new branch for your changes.

#### 2. Add or Modify Content

Navigate to the relevant directory and create/update your Markdown (`.md`) files.

| Directory                          | Content                                               |
| :--------------------------------- | :---------------------------------------------------- |
| `docs/index.md`                    | Landing page.                                         |
| `docs/sections/clusters/`          | Mila and DRAC accounts, cluster choice, environments. |
| `docs/sections/python/`            | Package managers, environments, Python resources.     |
| `docs/sections/templates/`         | Lab project templates, their configuration and tools. |
| `docs/sections/research-projects/` | Project planning and publication preparation.         |
| `docs/sections/data/`              | Data storage, sharing and discovery tools.            |
| `docs/sections/coding-agents/`     | Recommendations for using coding agents.              |

When adding a page:

- List it in `docs/SUMMARY.md`. That order sets the sidebar, the previous/next footer and
    the section index list.
- Start it with a one-line summary in front matter. Section index pages put
    `<!-- subpages -->` where the generated list of pages and summaries should go.

```markdown
---
description: the recommended package manager for new projects.
---

# Guide to uv
```

#### 3. Local Validation

Before committing, ensure the site builds correctly and passes linting checks ([See pre-commit below](#pre-commit)).

**Preview changes:**

```bash
make preview-docs
```

#### 4. Create and merge your Pull Request

Merging the pull request does not deploy it. The live GitHub page is deployed when a maintainer releases a new
version: `make bump` creates the release commit and tag, then `git push --follow-tags` triggers the deployment.

### Adding Dependencies

To add new dependencies, see the [Contributing guidelines](CONTRIBUTING.md#adding-dependencies).

### Pre-commit

This project uses `pre-commit` for automated code formatting and linting. The hooks are defined in `.pre-commit-config.yaml`.

- **Installation:** The `pre-commit install` command installs git hook that run automatically before each commit. It is run automatically when you run the `make install` command. It can also be installed manually with the `make install-precommit` command.
- **Automatic Fixes:** When you `git commit`, `pre-commit` will run. It will automatically fix many formatting issues (like `black`). If it makes changes, your commit will be aborted. Simply `git add .` the changes and commit again.
- **Manual Run:** You can run all checks on all files manually at any time:
    ```bash
    make precommit
    ```
- **Uninstalling:** To remove the git hooks:
    ```bash
    make uninstall-precommit
    ```

**Note about `markdown-link-check`**:

This pre-commit uses a tool called [markdown-link-check](https://github.com/tcort/markdown-link-check). It's a great tool to make sure all your links are up and accessible. Il you need to modify the exception list, say, because you are linking to a private repository and the check keeps failing, add it to the ignore patterns [here](.markdown-link-check.json).

### Contributing

Please read and follow the [Contributing guidelines](CONTRIBUTING.md) for details on submitting code, running tests, and managing dependencies.
