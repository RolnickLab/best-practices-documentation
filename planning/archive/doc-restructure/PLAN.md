# Documentation Restructure Plan

## Goal

Organize the site by topic so related pages live together. Apply Diátaxis per page
(one doc type per page, title signals it), not as top-level sections.

## Problems addressed

- Sections mix two axes (doc type vs. topic), so page placement is arbitrary.
- DRAC content is spread across 3 sections and 6+ pages.
- `templates/` holds general Python and cluster pages unrelated to the templates.
- `user-guides/` is a grab bag of unrelated pages.
- `index.md` carries ~20 external Mila/DRAC links that belong in a cluster section.

## Target structure

Filenames are kept to limit churn; only folders change, except for merged pages.

| Section (folder)                         | Pages (in nav order)                                                                                                    |
| ---------------------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| Home (`index.md`)                        | Onboarding journey, Slack channels, tech talks, useful repositories                                                     |
| Compute Clusters (`clusters/`)           | `setting_up_drac_account`, `which_cluster_should_i_use`, `env_creation_mila`, `env_creation_drac`, `env_drac_jobs`      |
| Python Development (`python/`)           | `pkg_uv`, `pkg_poetry`, `env_creation_conda`, `managing_paths_and_folders_in_your_code`, `python_programming_resources` |
| Lab Templates (`templates/`)             | `template_basic`, `template_advanced`, `config_management`, `tools_nox`                                                 |
| Research Projects (`research-projects/`) | `project_planning`, `how_to_write_a_good_readme`, `how_to_anonymize_your_code`, `hosting_datasets_for_publications`     |
| Data Storage & Discovery (`data/`)       | `introduction_google_cloud_storage`, `hugging_face`, `pystac`                                                           |

Removed by merge (Phase 2): `env_migrating_to_drac`. Renamed (Phase 2):
`managing_drac_deps_with_uv` to `env_drac_jobs`.
Removed folders: `tech-resources/`, `user-guides/`.

## Starting point

Branch `refactor-doc-structure` has an uncommitted reshuffle (`documentation/` split into
`tech-resources/` and `user-guides/`). Phase 1 builds on that working tree; its moves are
superseded, so no separate commit is needed for it.

## Validation (every phase)

- `properdocs build --strict` passes (catches broken internal links and nav errors).
- `grep -rn "tech-resources\|user-guides\|sections/documentation" docs/` returns nothing (after Phase 1).
- `make preview-docs`: check nav order and section index pages render.

## Phase 1: Moves and navigation

No prose changes beyond link fixes.

1. `git mv` pages into the target folders.
2. Write one short `index.md` per section (purpose in one sentence; no page list, the nav
    already shows it). Exception: `data/index.md` lists each page with a "use this when"
    line, since its pages are named after tools newcomers may not know.
3. Retitle `data/` pages task-first with the tool in the title (the nav uses the H1).
4. Move the Mila/DRAC external links from `docs/index.md` ("Useful documentation",
    "Monitoring your jobs", "Cheat Sheet") into `clusters/index.md`.
5. Update `docs/index.md` journey links to the new paths.
6. Rewrite `docs/SUMMARY.md`: explicit page order for `clusters/` (account, choose
    cluster, Mila env, DRAC env), with `[Title](path)` entries since literate-nav rejects
    bare paths; wildcards are fine elsewhere.
7. Fix all relative links (~61 internal `.md` links) and image paths.
8. Update the directory table in `README.md` (contributor guide).

Checkpoint: validate, summarize, wait for approval and commit.

## Phase 2: DRAC consolidation

Goal: DRAC environment content lives in two pages, one task each:
`env_creation_drac.md` (create the env, manage dependencies) and `env_drac_jobs.md`
(use the env inside a job).

1. Merge `env_migrating_to_drac` into `env_creation_drac` as a "Before you start" section.
    Delete the source page.
2. `git mv managing_drac_deps_with_uv.md env_drac_jobs.md` and rewrite it as "How to Use
    Your Environment in DRAC Jobs" (sync from cache, copy `.venv` to `$SLURM_TMPDIR`). Drop
    first-person lab-notes tone; keep the "lightly tested" caveat as a warning.
3. Move DRAC-specific content from `pkg_uv.md` ("DRAC problems with uv venv", "Installing
    DRAC custom wheels", `index-strategy`) and `pkg_poetry.md` ("Version concerns on DRAC")
    into `env_creation_drac`. Keep the source headings (existing anchors are linked) with a
    one-line link.
4. Move the "DRAC Specific Installation Directives" (identical in both template pages) into
    `env_creation_drac`. Replace the "Cluster-Specific Setup" sections in `template_basic`
    and `template_advanced` with links to `clusters/`.
5. Content fixes found while merging:
    - Remove the stale Cedar claim (`env_creation_drac`).
    - Template pages and `managing_drac_deps_with_uv` contradict each other on whether
        Rorqual compute nodes have internet: use neutral wording pointing to the cluster wiki.
    - Copy-venv script: the original `sed` on `^VIRTUAL_ENV=` matches nothing with recent
        `virtualenv` (21.x), so jobs silently ran the original env over the network
        filesystem. Replaced with a rewrite of the original path in all text files of
        `.venv/bin/` (fixes `activate` and console script shebangs), tested locally.

Checkpoint: validate, summarize, wait for approval and commit.

## Phase 3: Cleanup

1. Fill the empty "What is" and "Why and how can it be useful" sections in `hugging_face.md`
    and `pystac.md` (2 to 3 sentences each, lab use cases). This also settles whether
    `hugging_face.md` is worth keeping.
2. Titles signal doc type: how-to titles name the task ("How to X" or "Doing X"),
    explanations and references do not.
3. Add an entry under "Unreleased" in `CHANGES.md` describing the restructure.
4. Fix the broken anchor `template_basic.md#-choosing-your-flavor-uv-vs-poetry` in
    `pkg_uv.md` (reported as INFO, so `--strict` does not catch it).
5. Cross-link `hugging_face.md` and `hosting_datasets_for_publications.md`: add a link from
    `hugging_face.md` to the hosting guide, and replace the "see this page" link text in
    `hosting_datasets_for_publications.md` with descriptive text.
6. Move `tools_nox.md` from `python/` to `templates/`: it documents the advanced template's
    `noxfile.py` and Makefile sessions (misplaced in Phase 1).
7. Add `pystac-client` to `pystac.md`: STAC API search needs it, and the `data/` index
    promises search.

Checkpoint: validate, summarize, wait for approval and commit.

## Open decisions

- **Redirects for old URLs:** every moved page gets a new URL, so external bookmarks and
    Slack links break. Option: add `mkdocs-redirects` (compatibility with ProperDocs not yet
    verified). Default: no redirects; mention the change in `CHANGES.md`.
- **`hugging_face.md`:** expand or delete (Phase 3).
- **Section names:** "Research Projects" is a placeholder.
