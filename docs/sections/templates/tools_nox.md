# Running QA Sessions with Nox

[The lab advanced template](https://github.com/RolnickLab/lab-advanced-template) uses [Nox](https://nox.thea.codes/en/stable/) to centralize and manage QA automation.

The configurations can be found in the [noxfile.py](https://github.com/RolnickLab/lab-advanced-template/blob/main/noxfile.py) file.

In your projects, feel free to modify the contents of existing sessions, as well as add new ones.

It would be best to avoid renaming existing ones as the Makefile of the advanced template expects the
current session names unless you also plan to override the existing Makefile targets
that use them.

## How Nox works

With the `nox` tool, individual _commands_ are called sessions, and can be executed using
the following syntax:

```shell
nox -s <session_name>
```

- Main `nox` sessions:

    - No session specified; executing `nox` : Runs the pre-commit configuration
    - `check` Runs all checks on the code base without modifying the code
    - `fix` : Runs the ruff, docformatter and flynt tools on the code base
    - `ruff-lint` : Check lint using the `ruff` linter. This linter is stricter than `flake8`, but less than `pylint`
    - `ruff-fix` : Check lint using the `ruff` linter and automatically fix the
        warnings that can be fixed by `ruff`
    - `ruff-format` : Format the code using the `ruff` formatter
    - `pylint` : Runs the pylint static code analyzer
    - `flynt` : Runs the `f-string` formatter
    - `mdformat` : Runs the Markdown formatter
    - `docformatter` : Runs the docstring formatter
    - `mypy` : Runs the Mypy type checker
    - `test` : Runs tests found in the `tests/` folder with `pytest`

All of these nox sessions are available through the makefile linting targets.
