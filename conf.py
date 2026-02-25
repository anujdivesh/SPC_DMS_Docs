# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Ocean Data Management System'
copyright = '2026, Ocean Prediction and Monitoring'
author = 'Anuj Divesh'
release = '0.0.1'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

import os


extensions = [
    "sphinx.ext.duration",
    "sphinx.ext.doctest",
    "sphinx.ext.autodoc",
    "sphinx.ext.autosummary",
    "sphinx.ext.intersphinx",
]

# In some environments (common on macOS with certain Python builds, or behind a
# corporate proxy), fetching remote intersphinx inventories fails SSL
# verification and emits warnings during `make html`.
#
# Default: disable remote inventory fetching (clean builds).
# Opt-in: set SPHINX_INTERSPHINX=1 to enable.
_ENABLE_INTERSPHINX = os.environ.get("SPHINX_INTERSPHINX") == "1"

intersphinx_mapping = (
    {
        "rtd": ("https://docs.readthedocs.io/en/stable/", None),
        "python": ("https://docs.python.org/3/", None),
        "sphinx": ("https://www.sphinx-doc.org/en/master/", None),
    }
    if _ENABLE_INTERSPHINX
    else {}
)
intersphinx_disabled_domains = ["std"]

templates_path = ["_templates"]

# -- Options for EPUB output
epub_show_urls = "footnote"

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]


# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"
html_static_path = ['_static']

html_theme_options = {
    "collapse_navigation": False,
    "navigation_depth": 4,
    "titles_only": False,
}
