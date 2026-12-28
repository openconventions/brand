# AGENTS.md – Open Conventions

The Open Conventions brand has sources in `src/`, the release in `dist/`.

Read `.agents/handbook.md` first: it is the handbook of the project, vendored in
`external/handbook/`. Before you change a convention, read the
[roadmap](https://github.com/openconventions/handbook/blob/main/docs/roadmap.md) and the
[decisions](https://github.com/openconventions/handbook/blob/main/docs/decisions/README.md) too.

@.agents/handbook.md

## Commands

- `python3 external/brand-base/tools/brand.py check .` – validates sources and contrast.
- `python3 external/brand-base/tools/brand.py build .` – builds from current SVGs.
- `python3 external/brand-base/tools/brand.py build . --check` – checks the release.
- `scripts/release` – makes the release of the version in `VERSION` after the gate; `--dry-run`
  tries it, and only `--publish` pushes the tag and publishes.

## Local workflow

Run commands inside the Nix dev shell. Follow [the guidelines](docs/guidelines.md).

- Edit `src/drawing.json` for curves and letter positions, `scripts/artwork.py` for layout,
  `src/tokens.json` for colour and `src/identity.json` for export metadata.
- Run `scripts/build` to regenerate the SVG sources and release. Never edit either by hand.
- Open `dist/preview/index.html` and inspect the actual favicon sizes and the circular avatar.
- To update the base, change the tag in `vendir.yml`, run `vendir sync` and rebuild.
  Keep the lock and vendored release together. Never edit `external/` by hand.
- Record changes under Unreleased in the changelog. Run `scripts/check` before committing.
  This includes verification of both releases and a byte comparison of the generated files.

## Deviations from the handbook

Deviations of this repository are in `repository.toml`.
