# AGENTS.md – Open Conventions

The Open Conventions brand has sources in `src/`, the release in `dist/`.

## Commands

- `python3 external/brand-base/tools/brand.py check .` – validates sources and contrast.
- `python3 external/brand-base/tools/brand.py build .` – builds from current SVGs.
- `python3 external/brand-base/tools/brand.py build . --check` – checks the release.

## Local workflow

Read the project handbook roadmap and decisions first. Write in English.
Run commands inside the Nix dev shell. Follow [the guidelines](docs/guidelines.md).

- Edit `src/drawing.json` for curves and letter positions, `scripts/artwork.py` for layout,
  `src/tokens.json` for colour and `src/identity.json` for export metadata.
- Run `scripts/build` to regenerate the SVG sources and release. Never edit either by hand.
- Open `dist/preview/index.html` and inspect the actual favicon sizes and the circular avatar.
- To update the base, change the tag in `vendir.yml`, run `vendir sync` and rebuild.
  Keep the lock and vendored release together. Never edit `external/` by hand.
- The pages for people follow
  [the look of our pages](https://github.com/openconventions/handbook/blob/main/docs/look.md).
- Record changes under Unreleased in the changelog. Run `scripts/check` before committing.
  This includes verification of both releases and a byte comparison of the generated files.
- Commit, push, tag or publish only on the operator's explicit instruction.
