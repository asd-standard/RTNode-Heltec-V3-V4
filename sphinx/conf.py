project = "RTNode-Heltec V3/V4"
copyright = "2026, RTNode contributors"
author = "RTNode contributors"

version = "dev"
release = "dev"

extensions = [
    "myst_parser",
    "sphinx.ext.extlinks",
    "sphinx.ext.todo",
    "sphinx_copybutton",
]

root_doc = "index"
language = "en"
source_suffix = {
    ".md": "markdown",
    ".rst": "restructuredtext",
}

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "fieldlist",
    "tasklist",
]
myst_heading_anchors = 3

exclude_patterns = [
    "_build",
    "_generated",
    "api/_doxygen",
    "README.md",
    "Thumbs.db",
    ".DS_Store",
]

html_theme = "furo"
html_title = "RTNode documentation"
html_theme_options = {
    "source_repository": "https://github.com/asd-standard/RTNode-Heltec-V3-V4",
    "source_branch": "docs/sphinx",
    "source_directory": "sphinx/",
    "top_of_page_buttons": ["view", "edit"],
}

extlinks = {
    "src": (
        "https://github.com/asd-standard/RTNode-Heltec-V3-V4/blob/docs/sphinx/%s",
        "src/%s",
    ),
}

todo_include_todos = False
