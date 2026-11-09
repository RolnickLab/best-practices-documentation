---
description: project and user instruction files, and skills.
---

# Writing Agent Instructions

!!! info "Last reviewed: 2026-10"

    Tools and practices in this area can change quickly. Check the date before relying on specifics.

Instruction files hold the context you would otherwise repeat in every prompt. The agent loads
them at the start of each session. Skills hold specialized knowledge the agent loads only when
relevant.

!!! tip "Lab starter skills"

    The lab maintains a set of [_starter skills_ for Claude Code](https://github.com/RolnickLab/lab-starter-skills).

The instructions below are to help you understand what they are, how to use them, and how to create your own.

## Step 1: Understand the files

An instruction file is a plain Markdown file that the agent reads automatically at the start of
every session.

Its content is added to the agent's context, as if you had pasted it into your
first prompt.

The agent treats it as guidance, not as enforced rules, so keep checks that must
never fail in your tests and quality tools.

There are two levels:

<div class="grid cards" markdown>

- :material-folder-outline:{ .lg .middle } **Project file**

    ______________________________________________________________________

    - Lives at the root of your repository, next to `README.md`, and is committed with the code.

    - It holds facts about this project: stack, commands, goals, layout.

    - Everyone working on the repository, and their agents, get the same instructions.

    - Name it according to the tool you are using and/or personal preference.

- :material-account-cog-outline:{ .lg .middle } **User file**

    ______________________________________________________________________

    - Lives in your home directory, outside any repository.

    - It holds your personal workflow rules, applies to all your projects, and is not shared.

</div>

```text
~/.claude/CLAUDE.md             # user file: your workflow rules, all projects
my-project/
├── CLAUDE.md (or AGENTS.md)    # project file: committed and shared
├── README.md
├── src/
└── tests/
```

File names and locations per tool:

| Tool        | Project file                                             | User file             |
| ----------- | -------------------------------------------------------- | --------------------- |
| Claude Code | `CLAUDE.md`, or `AGENTS.md` if no `CLAUDE.md` exists     | `~/.claude/CLAUDE.md` |
| Gemini CLI  | `GEMINI.md`, or `AGENTS.md` if set in `context.fileName` | `~/.gemini/GEMINI.md` |
| Others      | Usually `AGENTS.md`                                      | See the tool's docs   |

In Claude Code, `/init` drafts a project file from your repository (review and shorten it), and
`/context` lists the instruction files loaded in the current session.

## Step 2: Write the project file

Every line costs context, so only write what the agent cannot find or guess. Cover four things:

| Section   | Content                  | Examples                                                |
| --------- | ------------------------ | ------------------------------------------------------- |
| **What**  | The stack                | uv, Ruff, geopandas, rasterio                           |
| **Why**   | The goals of the project | "Map wetland extent for a paper. Correctness first"     |
| **How**   | Hard constraints         | "Never use global variables", "always write docstrings" |
| **Where** | Pointers                 | Architecture docs, where data lives, where tests go     |

```markdown title="AGENTS.md"
# Project: wetland mapping from Sentinel-2

## What
- Python 3.12, managed with uv. Run commands with `uv run`.
- geopandas, rasterio, xarray. No new dependencies without asking.
- Ruff and Mypy must pass: `uv run nox -s check`. Tests: `uv run nox -s test`.

## Why
- Map seasonal wetland extent in Quebec for a publication.
  Correctness over speed.

## How
- Reproject to a metric CRS (EPSG:32618) before any distance or area
  computation.
- Use `pathlib.Path` for file paths. No hardcoded paths: use the config files.
- Google-style docstrings and type hints on all public functions.

## Where
- Architecture: docs/architecture.md
- Raw data: data/raw/ (read-only). Outputs: data/processed/
- Tests: tests/, mirroring src/
```

When the agent repeats a mistake, add one line that prevents it. Remove lines that no
longer apply.

## Step 3: Write your user file

Put the rules that keep you in control here, so they apply to every project. This is where the
lab's [hands-on approach](index.md#our-approach) comes into play:

```markdown title="~/.claude/CLAUDE.md"
# Workflow
- For changes spanning several files, write a plan in PLAN.md first.
  Wait for my approval.
- Implement one step at a time. After each step, stop, summarize and wait
  for my review.
- Ask me questions when the request is ambiguous. Do not guess.
- Say directly when something is wrong or poorly scoped, with specifics.
  No flattery.

# Code
- Build the simplest thing that works. Ask before adding a new class or
  abstraction.
- Comments explain why, never what.
```

## Step 4: Move specialized knowledge into skills

A skill is a folder with a `SKILL.md` file and optional reference files. In Claude Code, project
skills live in `.claude/skills/<name>/` and personal skills in `~/.claude/skills/<name>/`. The
agent always sees each skill's `description`, and reads the rest only when the description
matches the task.

Two kinds of skills are useful:

<div class="grid cards" markdown>

- :material-school-outline:{ .lg .middle } **Domain experts**

    ______________________________________________________________________

    Preferences and pitfalls for one domain, such as geospatial processing, system design or
    security.

- :material-flag-checkered:{ .lg .middle } **Outcome-focused**

    ______________________________________________________________________

    The definition of done, how to validate, and the verification strategy.

</div>

Example of a domain expert skill:

```markdown title=".claude/skills/geospatial/SKILL.md"
---
name: geospatial
description: >-
  Vector and raster processing, CRS handling and satellite imagery
  preprocessing. Use when working with geopandas, rasterio, xarray, GeoTIFF,
  GeoParquet, or Sentinel and Landsat data.
---

# Geospatial

## Core principles
- **CRS is law:** never assume a coordinate system. Check, define and
  transform it explicitly.
- **Lazy loading:** use windowed reads or Dask. Never load multi-GB rasters
  into memory.

## Preferences
- Vector: GeoParquet over Shapefiles. Vectorized geopandas methods, no row
  loops.
- Raster: write Cloud Optimized GeoTIFFs. Copy `src.profile` and `transform`
  when writing.
- Distances and areas: project to UTM or an equal-area CRS first.
- Imagery: L2A surface reflectance, not L1C top-of-atmosphere. Mask clouds
  and shadows.

## Forbidden patterns
- ❌ **Random train/test splits on spatial data:** use spatial block splits.
- ❌ **Analysis on unaligned CRS:** align and verify the CRS of all inputs first.

## References
- `references/crs.md`: CRS handling and EPSG codes
- `references/sensors.md`: sensor specifications and selection
```

!!! Info "Before you share a skill"

    Check that:

    - The `description` states what the skill does **and** when to use it, in the third person,
        with the key terms that should trigger it (libraries, file types).
    - Every line adds something the agent does not already know.
    - `SKILL.md` stays short (aim for under 50 lines). Details go in reference files linked
        directly from `SKILL.md`, not from other reference files.
    - It gives one default, not a list of options.
    - You tested it on a real task in a fresh session, with and without the skill, and it
        triggered and improved the result.

## Further reading

- [Anthropic: skill authoring best practices](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)
- [Claude Code: skills](https://code.claude.com/docs/en/skills)
- [Claude Code: how Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- [Gemini CLI: GEMINI.md files](https://geminicli.com/docs/cli/gemini-md/)
