.. _release_history:

Release and Version History
==============================================================================


Backlog (TODO)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
**Features and Improvements**

**Minor Improvements**

**Bugfixes**

**Miscellaneous**


1.1.0 (2026-12-13)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Seed repo changes: `1.1.0 (2026-12-13) <https://github.com/MacHu-GWU/cookiecutter_pywf_kb_site_demo-project/blob/1.1.0/release-history-seed-repo.rst#110-2026-12-13>`__

**Features and Improvements**

- New variables ``kb_subdomain`` and ``kb_pages_project``: the site is served at ``https://<kb_subdomain>.<kb_domain>`` and deployed to the Cloudflare Pages project ``kb_pages_project``, so the address readers type and the Pages project name are independent (for example ``kdxl.sanhe.me`` served by the project ``sanhe-me-kdxl``). ``kb_subdomain`` defaults to the package name as a slug; ``kb_pages_project`` defaults to ``<kb_domain with dots as dashes>-<kb_subdomain>``, or to ``kb_subdomain`` itself with ``kb_domain = pages.dev``.
- ``hooks/pre_gen_project.py`` now validates ``kb_domain``, ``kb_subdomain`` and ``kb_pages_project`` (DNS label rules, the 58 character Pages project limit, and ``kb_subdomain == kb_pages_project`` with ``pages.dev``), and warns when ``kb_domain`` looks like a full host name.
- ``hooks/post_gen_project.py`` runs ``uv lock`` in the generated project, so it ships with a ``uv.lock`` and the docs workflow's ``uv sync --locked`` works on the first push. Without ``uv`` or a network it only prints a warning.

**Minor Improvements**

- The ``kb_domain`` prompt now says it is the root domain (a Cloudflare zone such as ``example.com``), not the full site address.


1.0.0 (2026-11-23)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
Seed repo changes: `1.0.0 (2026-11-22) <https://github.com/MacHu-GWU/cookiecutter_pywf_kb_site_demo-project/blob/1.0.0/release-history-seed-repo.rst#100-2026-11-22>`__

**Features and Improvements**

- First release of the knowledge base site template, generated from the seed repo ``cookiecutter_pywf_kb_site_demo-project``.
- Variables: ``package_name``, ``github_username``, ``license`` (``MIT``, ``AGPL-3.0-or-later``, ``LicenseRef-Proprietary``), ``author``, ``author_email``, ``version``, ``dev_python_version``, ``kb_site_title``, ``kb_domain``, ``kb_docs_port``, and the ``home_secret.toml`` fields ``github_token_field``, ``codecov_token_field``, ``pypi_token_field``, ``cloudflare_account_id_field``, ``cloudflare_pages_upload_token_field``.
- The site is served at ``https://<package-name-slug>.<kb_domain>``; keep the default ``kb_domain = pages.dev`` for no custom domain.
- ``hooks/pre_gen_project.py`` validates the input; ``hooks/post_gen_project.py`` writes the ``LICENSE.txt`` of the chosen license.
- Preset ``preset/sanhe``: personal defaults for the author, GitHub account, ``kb_domain = sanhe.me`` and the secret fields.
