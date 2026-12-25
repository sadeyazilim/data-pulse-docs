# Data Pulse — user guide

End-user documentation for the Data Pulse platform, in English and Turkish, built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

This repository holds only the documentation site. It explains **how to use** the platform; it must not describe internal design, architecture or backend behaviour.

## Layout

```text
mkdocs.base.yml      shared theme, features and Markdown extensions
mkdocs.en.yml        English site: navigation and docs/en
mkdocs.tr.yml        Turkish site: navigation and docs/tr
docs/en/, docs/tr/   pages (same file names in both languages)
overrides/           home page template, stylesheet, logo
landing/index.html   root page that sends visitors to /en/ or /tr/
build.py             builds both languages into site/
```

## Build and preview

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Windows
# .venv/bin/python -m pip install -r requirements.txt     # macOS / Linux

.venv/Scripts/python build.py          # builds site/en, site/tr and site/index.html
.venv/Scripts/python build.py serve    # builds, then serves http://127.0.0.1:8000
```

Run the commands with the `.venv` Python (or activate the environment first); the system Python does not have MkDocs.

While writing a single language you can also use live reload:

```bash
.venv/Scripts/python -m mkdocs serve -f mkdocs.en.yml
```

(The language switch only works on the full build.)

## Publish

Every push to `main` builds the site and publishes it to GitHub Pages. This needs **Settings → Pages → Source** set to **GitHub Actions** once.

To host it elsewhere, copy the contents of `site/` to any static web server. The site works from the web root or from a sub-folder.

## Writing guidelines

- Write for people who use the web application, not for developers.
- Quote UI labels exactly as the application shows them — English from `en.json`, Turkish from `tr.json` of the frontend.
- Describe what the user sees and does. Do not explain how or why the platform works internally, and do not mention libraries, services or infrastructure.
- Keep both languages in step: when you add or change an English page, update the Turkish page with the same file name, and add it to both `nav` sections.
- Follow the page pattern: short introduction → Prerequisites → Steps → Example → Reading the result → Troubleshooting → Related pages.
- Headings that other pages link to with an anchor carry an explicit id (`## Heading {#id}`) in Turkish so links stay stable.
