# Open Conventions

![Open Conventions](dist/social/open-conventions-og-1200.png)

The project's own visual identity. A shared stem splits into the initials O and C.
[Choose a logo](docs/guidelines.md) or open the [local preview](dist/preview/index.html)
in a browser to compare all treatments.

## Use the artwork

- [Horizontal logo](dist/logo/svg/open-conventions-logo-horizontal-color-on-light.svg)
  for headers and the [stacked logo](dist/logo/svg/open-conventions-logo-stacked-color-on-light.svg)
  for covers.
- [Profile image](dist/social/open-conventions-avatar-800.png) for square and circular crops.
- [Browser icons](dist/favicon/), [app icons](dist/app/web/) and [colour tokens](dist/tokens/).

Use vendir to copy `dist/` from a release tag. Select files with the [manifest](dist/manifest.json)
and keep it with any selection. The [rights](RIGHTS.md) apply to the artwork.

## Work on the brand

Run these commands in the repository with Nix.

```sh
nix develop
scripts/build
scripts/check
```

[Drawing coordinates](src/drawing.json) and [colours](src/tokens.json) feed
[the SVG generator](scripts/artwork.py). The [identity file](src/identity.json)
lists the assets and web profiles. The vendored [brand-base](external/brand-base/spec/README.md)
builds the files in [dist](dist/). See [AGENTS.md](AGENTS.md) for the update process.
