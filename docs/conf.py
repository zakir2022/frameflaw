"""Sphinx configuration for the FrameFlaw manual."""

import frameflaw

project = "FrameFlaw"
author = "Zakir Ullah"
copyright = "2026, Zakir Ullah"
release = frameflaw.__version__
version = ".".join(release.split(".")[:2])

extensions = [
    "myst_nb",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.mathjax",
    "sphinx_copybutton",
]
myst_enable_extensions = ["colon_fence", "dollarmath", "deflist"]
nb_execution_mode = "off"  # tutorials are executed locally and stored with outputs
autodoc_member_order = "bysource"
autodoc_typehints = "description"
autodoc_mock_imports = ["reticore", "mace", "torch"]
exclude_patterns = ["_build", "tutorials/*.py", "**.ipynb_checkpoints"]
html_theme = "furo"
html_title = f"FrameFlaw {release}"
latex_documents = [("index", "frameflaw.tex", "FrameFlaw User Manual", author, "manual")]
