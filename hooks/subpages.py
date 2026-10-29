"""
ProperDocs hook that generates the list of subpages on section index pages.

An index page opts in by putting ``<!-- subpages -->`` on its own line. The marker is
replaced with one bullet per child page, in ``docs/SUMMARY.md`` order, using the child's
nav title and the ``description`` from its front matter.
"""

import posixpath

from properdocs.config.defaults import ProperDocsConfig
from properdocs.structure.files import Files
from properdocs.structure.pages import Page
from properdocs.utils.meta import get_data

MARKER = "<!-- subpages -->"


def on_page_markdown(markdown: str, *, page: Page, config: ProperDocsConfig, files: Files) -> str:
    """Replace the subpages marker on a section index page with its list of children."""
    if MARKER not in markdown or not page.is_section:
        return markdown

    lines = []
    for child in page.children:
        if not child.is_page:
            continue
        # Children after this page in the nav are not parsed yet, so read their front matter.
        _, meta = get_data(child.file.content_string)
        link = posixpath.relpath(child.file.src_uri, posixpath.dirname(page.file.src_uri))
        line = f"- [{child.title}]({link})"
        if description := meta.get("description"):
            line += f": {description}"
        lines.append(line)
    return markdown.replace(MARKER, "\n".join(lines))
