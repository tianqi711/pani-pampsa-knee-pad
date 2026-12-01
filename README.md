# PANI–PAMPSA Adaptive Knee Pad

Design development, interactive prototypes and source archive for Tianqi Hu's PANI–PAMPSA knee-pad project.

## Explore the project

- **[Design progress](PROGRESS.md)** — design decisions, original-to-Beta changes, visualization development and remaining work.
- **[index.html](index.html)** — interactive website source: original knee-wrap model, Beta entry, assembly controls, impact/material animations, customization and research sections, and the realistic interactive opening.
- **[beta.html](beta.html)** — separate Beta model and assembly visualization.
- **[strip-layouts.js](strip-layouts.js)** — strip-layout definitions used by the website.
- **[Latest full archive](https://github.com/tianqi711/pani-pampsa-knee-pad/releases/latest)** — all locally collected files, including standalone user-edited variants, Blender projects, early presentations and the original website Git-history bundle.

## Run locally

Download or clone this repository, then run:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000 in Chrome. This is a static HTML/JavaScript project; no npm build is required. Keep `index.html`, `beta.html`, `strip-layouts.js` and `cover-player-v2.jpg` together.

## Modeling sources

`build_model.py` generates an early procedural model. `make_presentation.py` and `style_english.py` process early presentation assets. `viewer.html`, `presentation_meshes.json` and the GLB files preserve their associated source inputs/exports. The scripts use Python's standard library and write into their own directory: run them in a working copy. They reconstruct early stages, not every later feature of the current website. Some historical scripts depend on intermediate files; the archive preserves the available files without claiming that every past build is fully reproducible.

## Complete archive and history

The release archive `PANI-PAMPSA-All-Source-2026-12-01.zip` preserves these folders:

1. `01-Website-Source` — local website checkout snapshot and hosting configuration.
2. `02-Standalone-and-User-Variants` — Documents export, AS Computer Science version, College Application version and early standalone presentation, preserved separately.
3. `03-Modeling-and-Earlier-Versions` — Python scripts, Blender/GLB models, mesh data and early website iterations.
4. `04-Source-History` — original available website Git history in `website-history.bundle`, plus commit list. Restore it with `git clone website-history.bundle restored-website`.

**Version choice:** the website files in this repository are the available local website checkout snapshot. User-edited standalone variants are retained separately in the release archive; they were not merged or overwritten. The latest intended content deletions have not yet been reconciled. Dates in the archive indicate file/source snapshots, not fabricated retrospective commits.

`FILE-INVENTORY.json` records archive file paths, modification timestamps, sizes and SHA-256 hashes. The original archive also includes local provenance information; it is retained in this private repository's release.

## Attribution and scope

The scanned body model attribution and CC BY 4.0 link remain in the original pages (Artec 3D body scan). The cover uses generated photographic-style artwork and browser animation. The repository records a design and visualization prototype. Material response animations, layouts, dimensions, mass comparisons and injury scenarios should not be interpreted as validated device performance or clinical evidence.

No new open-source license is granted by this upload. Third-party assets retain their existing terms.

## Collection scope

This repository and its release consolidate the locally found project files and a summary of the design discussion. They are not a verbatim chat export and do not include unrelated application essays, papers or credentials. The original historical commit graph is archived in the bundle, rather than recreated as new dated commits.
