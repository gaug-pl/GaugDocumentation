# Gaug documentation

- The site is the top level of this folder: `index.html`, `style.css`, `site.js`, `404.html`, `search.json`, `syntax/`, `v1/`, `v1.0.1/` (and `downloads/` once you add installers). Upload the whole folder to your host as it is. Links are relative, so it also works in a GitHub project repo (`user.github.io/repo/`).
- Preview: run `python -m http.server 8000` in this folder and open http://localhost:8000/ (opening the HTML files directly with file:// won't follow folder links).
- `source/` and this README can stay in the repo or be left out.
- URLs: `/` and `/syntax/` are general. Each version has its own tree: `/v1.0.1/`, `/v1.0.1/types/`, `/v1/`, `/v1/types/`, and so on.

## Editing

`source/` regenerates the pages in this folder: `python source/build.py`.

- `source/docs.html` holds the shared reference text. Both versions currently use it.
- To document a difference, add an HTML fragment at `source/content/<version>/<page>.html` (for example `content/v1/types.html`; `index.html` is the version overview). It replaces that page for that version only.
- Versions, labels and the v1 notice banner are listed at the top of `source/build.py`. Delete the `note` for v1 once its pages are real.
- The gray icon is temporary: replace the inline SVG in `build.py` (`logo`, `icon`).

## Installers (the Installation page)

Each version has an Installation page (`/v1.0.1/installation/`, `/v1/installation/`).

1. Put the files in `source/downloads/<version>/` (for example `source/downloads/v1.0.1/gaug-1.0.1-windows-x64.zip`).
2. Run `python source/build.py`. The files are copied to `downloads/<version>/`, grouped by system, and listed with size and SHA-256.
3. Upload the changed files again.

The system is detected from the file name (`win`, `linux`, `mac`) or extension (`.exe`, `.msi`, `.dmg`, `.pkg`, `.deb`, `.rpm`, `.AppImage`, `.tar.gz`, `.zip`, `.7z`). Anything else is listed under Other. To override a file's group, give it a label or add a note, edit `source/downloads/installs.json`:

    {"v1.0.1": {"gaug-setup.exe": {"platform": "Windows", "label": "Installer", "note": "Recommended"}}, "v1": {}}

A version with no files shows "not available yet". Check your host's file-size limits for large installers.
