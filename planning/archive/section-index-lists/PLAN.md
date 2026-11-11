# Generated Section Index Lists

## Goal

`../../../docs/SUMMARY.md` is the only place that sets page order. Section index pages stop
hand-maintaining their list of subpages.

## Contract

- Each subpage has front matter `description: <one line>` (also used by Material as the HTML
    meta description).
- An index page puts `<!-- subpages -->` on its own line where the list goes.
- `../../../hooks/subpages.py` (registered with `hooks:` in `properdocs.yml`), in `on_page_markdown`:
    if the page is a section and contains the marker, replace it with one line per child in
  nav order: `- [<nav title>](<relative .md path>): <description>`. A child without a
  description gets a link only.
- The hook reads children's front matter from their source files, since children are not
    yet parsed when their index page is.
- Index pages without the marker are untouched (`templates/index.md` stays hand-written).

## Steps

1. Hook, `../../../properdocs.yml`, mdformat front matter support (`mdformat-frontmatter` in
    `.pre-commit-config.yaml`, `frontmatter` in `.mdformat.toml`, otherwise mdformat rewrites
   front matter into a rule and a heading), Python section converted. Build. Review.
2. Data, Research Projects, Coding Agents converted; Clusters gets a list. `../../../README.md`
    authoring note (replaces the stale "alphabetical order" note). Build. Review.

## Validation

- `make build-docs` has no new warnings.
- Generated list order matches the sidebar.
- `pre-commit run` on changed files passes and leaves front matter intact.
