# -*- coding: utf-8 -*-

"""
Reject inputs the generated project cannot work with, before anything is written.
"""

import re
import sys

# The generated project pins requires-python, its classifiers and its CI matrix
# to these versions; mise.toml must use one of them.
SUPPORTED_PYTHON_VERSIONS = ["3.11", "3.12", "3.13", "3.14"]

dev_python_version = "{{ cookiecutter.dev_python_version }}"

if dev_python_version not in SUPPORTED_PYTHON_VERSIONS:
    print(
        f"ERROR: dev_python_version must be one of "
        f"{', '.join(SUPPORTED_PYTHON_VERSIONS)}, got {dev_python_version!r}."
    )
    sys.exit(1)

# The site is https://<kb_subdomain>.<kb_domain>, deployed to the Cloudflare
# Pages project kb_pages_project (mise.toml KB_DOMAIN, KB_SUBDOMAIN,
# KB_PAGES_PROJECT).
kb_domain = "{{ cookiecutter.kb_domain }}"
kb_subdomain = "{{ cookiecutter.kb_subdomain }}"
kb_pages_project = "{{ cookiecutter.kb_pages_project }}"

errors = []
# A DNS label: lowercase letters, digits and inner hyphens.
dns_label = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?$")
if not all(dns_label.match(part) for part in kb_domain.split(".")) or "." not in kb_domain:
    errors.append(f"kb_domain must be a domain such as example.com or pages.dev, got {kb_domain!r}.")
if not dns_label.match(kb_subdomain) or len(kb_subdomain) > 63:
    errors.append(
        f"kb_subdomain must be one DNS label (lowercase letters, digits, inner hyphens), got {kb_subdomain!r}."
    )
# Cloudflare Pages project names: lowercase letters, digits and hyphens, at most 58 characters.
if not dns_label.match(kb_pages_project) or len(kb_pages_project) > 58:
    errors.append(
        f"kb_pages_project must be lowercase letters, digits and inner hyphens, "
        f"at most 58 characters, got {kb_pages_project!r}."
    )
if kb_domain == "pages.dev" and kb_subdomain != kb_pages_project:
    errors.append(
        f"With kb_domain pages.dev the site is https://<kb_pages_project>.pages.dev, so kb_subdomain "
        f"({kb_subdomain!r}) must equal kb_pages_project ({kb_pages_project!r})."
    )
if errors:
    for error in errors:
        print(f"ERROR: {error}")
    sys.exit(1)

# Not an error: some zones have three labels (example.co.uk). But the usual
# mistake is the full site address typed as the domain.
if kb_domain != "pages.dev" and kb_domain.count(".") >= 2:
    print(
        f"WARNING: kb_domain {kb_domain!r} looks like a full host name. "
        f"The site will be https://{kb_subdomain}.{kb_domain}. "
        f"If you meant https://{kb_domain}, use kb_domain "
        f"{kb_domain.split('.', 1)[1]!r} and kb_subdomain {kb_domain.split('.', 1)[0]!r}."
    )
