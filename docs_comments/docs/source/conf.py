import os
import sys
sys.path.insert(0, os.path.abspath('../../src'))

project = 'Sales'
copyright = '2026, Ira'
author = 'Ira'
release = '0.0.1'

extensions = [
    'myst_parser',
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.autosummary',
    'sphinx.ext.viewcode',
]

source_suffix = {
    '.rst': None,
    '.md': None,
}

autosummary_generate = True
html_theme = 'alabaster'
