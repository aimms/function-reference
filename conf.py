"""Sphinx configuration of Function Reference.

Only what is particular to this site. Everything else (extensions, intersphinx,
linkcheck, spelling, analytics, the theme options) is shared by all aimms help sites
and lives in sphinx-aimms-theme (sphinx_aimms_theme/site.py): change it there, for
every site at once. The pipeline fails on anything else in this file.
"""
from sphinx_aimms_theme.site import site_config

globals().update(site_config(
    title='Function Reference',
    url='https://documentation.aimms.com/functionreference/',
    parent_site='https://documentation.aimms.com/',
    home_page_title='AIMMS Function Reference',
    home_page_description='Find all predeclared AIMMS Language functions and identifiers',
    home_search_suggestions='Card, Element, StringToElement, CurrentToString, GMP, Dialog',
    section_icons={
        'elementary-computational-operations/index': 'calc',
        'algorithmic-capabilities/index': 'bars',
        'model-handling/index': 'tree',
        'data-management/index': 'database',
        'user-interface-related-functions/index': 'dialog',
        'development-support/index': 'bug',
        'system-interaction/index': 'terminal',
        'predefined-identifiers/index': 'tag',
        'suffices/index': 'suffix',
        'deprecated/index': 'deprecated',
    },
    numbered_figures=True,
    repo_url='https://github.com/aimms/function-reference',
    linkcheck_ignore=[
        'https://web.imt-atlantique.fr/x-info/sdemasse/gccatold/titlepage.html',
        'https://www.gurobi.com/documentation/9.1/refman/configuration_parameters.html',
        'https://www.gurobi.com/documentation/9.1/refman/parameters.html#sec:Parameters',
    ],
))
