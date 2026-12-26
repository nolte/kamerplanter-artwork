---
title: Dokumentation bauen und veröffentlichen
audience: [contributor]
content_mode: how-to
track: developer-docs
last_updated: 2026-12-26
---

# Dokumentation bauen und veröffentlichen

So arbeitest du an dieser Dokumentation.

## Lokale Vorschau

```bash
task docs:serve
```

Die Seite läuft mit Live-Reload unter `http://localhost:8000`.

## Den strikten Build ausführen

```bash
task docs
```

Das führt `mkdocs build --strict` aus, denselben Befehl wie die CI bei jedem Pull Request. Eine Warnung lässt den Build scheitern – auch ein defekter Link oder eine Seite, die nur in einer Sprache existiert.

## Eine Seite ergänzen

1. Lege die Seite unter `docs/en/` **und** unter `docs/de/` mit demselben Pfad an. Englisch ist die Standardsprache; fehlt eine Seite in einem Baum, bricht der Build.
2. Beginne jede Datei mit dem Frontmatter-Block und genau einer `# H1`, die `title` entspricht:

    ```yaml
    ---
    title: Seitentitel
    audience: [contributor]
    content_mode: how-to
    track: developer-docs
    last_updated: 2026-12-26
    ---
    ```

3. Trage den Pfad unter `nav:` in `mkdocs.yml` ein. Die Beschriftung stammt aus dem `title` der jeweiligen Sprache.
4. Führe `task docs` aus.

## Eine Doku-Abhängigkeit ändern

Die Versionen sind in der Gruppe `docs` in `pyproject.toml` fest gepinnt. Aktualisiere nach einer Änderung beide Lockfiles:

```bash
uv lock
task docs:lock
```

`task docs:lock` exportiert `docs/requirements.lock.txt`, das gehashte Installationsset für das Deployment. Die CI schlägt fehl, wenn diese Datei von `uv.lock` abweicht.

## Veröffentlichen

Der Workflow `release-cd-deliver-docs` veröffentlicht die Seite auf GitHub Pages. Er läuft, wenn ein Release veröffentlicht wird, oder auf Anforderung:

```bash
gh workflow run release-cd-deliver-docs.yml --ref develop
```

Der Workflow baut die Seite und schiebt sie auf den Branch `gh-pages`.
