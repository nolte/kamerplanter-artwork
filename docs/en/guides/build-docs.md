---
title: Build and publish the docs
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Build and publish the docs

How to work on this documentation site.

## Preview locally

```bash
task docs:serve
```

The site is served with live reload at `http://localhost:8000`.

## Run the strict build

```bash
task docs
```

This runs `mkdocs build --strict`, the same command CI runs on every pull request. A warning fails the build, including a broken link or a page that exists in one language only.

## Add a page

1. Create the page under `docs/en/` **and** under `docs/de/` with the same path. English is the default language; a page missing in one tree breaks the build.
2. Start each file with the frontmatter block and one `# H1` that equals `title`:

    ```yaml
    ---
    title: Page title
    audience: [contributor]
    content_mode: how-to
    track: developer-docs
    last_updated: 2026-12-26
    ---
    ```

3. Add the path to `nav:` in `mkdocs.yml`. The label comes from each language's `title`.
4. Run `task docs`.

## Change a docs dependency

The versions are pinned in the `docs` group of `pyproject.toml`. After changing one, refresh both lock files:

```bash
uv lock
task docs:lock
```

`task docs:lock` exports `docs/requirements.lock.txt`, the hashed install set the deployment uses. CI fails when that file drifts from `uv.lock`.

## Publish

The site is published to GitHub Pages by the workflow `release-cd-deliver-docs`. It runs when a release is published, or on demand:

```bash
gh workflow run release-cd-deliver-docs.yml --ref develop
```

The workflow builds the site and pushes it to the `gh-pages` branch.
