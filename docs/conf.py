# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'UrbanAnalytics'
copyright = '2027, Kamyar Hasanzadeh'
author = 'Kamyar Hasanzadeh'
release = '2027'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = ['nbsphinx']

templates_path = ['_templates']
# Draft material from earlier course versions is kept in the repo but not built
# until the site is released (March 2027).
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'course-info', 'final-project', 'lectures']



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_last_updated_fmt = "%d %B %Y"
html_logo = "static/logo/urban-lytics.png"
html_css_files = ["custom.css"]
html_short_title = "UrbanAnalytics"
html_title = "Urban Analytics and Spatial Statistics"

html_theme = "sphinx_book_theme"


html_theme_options = {
    "collapse_navigation": False,
    'nosidebar': True,
    "launch_buttons": {
        "binderhub_url": "https://mybinder.org",
        "notebook_interface": "classic"
    },
    "path_to_docs": "docs",
    "repository_branch": "main",
    "repository_url": "https://github.com/Urban-Analytics-Course/site",
    "use_edit_page_button": False,
    "use_repository_button": False,


}
html_static_path = ['_static']

nb_execution_mode = "force"
nb_execution_timeout = 120  # needed, e.g., when matplotlib updates its font cache
nb_execution_show_tb = True  # show errors
nbsphinx_allow_errors = True
