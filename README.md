<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)"
    srcset="dist/logo/svg/open-conventions-logo-horizontal-color-on-dark.svg">
  <img alt="Open Conventions" width="340"
    src="dist/logo/svg/open-conventions-logo-horizontal-color-on-light.svg">
</picture>

# brand

**The logo and colours of Open Conventions.**<br>
An oak leaf whose veins form the letters O and C, in Ultramarine on Porcelain.

[Pick a file](#-quick-start) ·
[Guidelines](docs/guidelines.md) ·
[Rights](RIGHTS.md) ·
[Open&nbsp;Conventions][open-conventions]

</div>

## 🌱 What you get

- **[Logos](dist/logo/svg/).** Horizontal, stacked, symbol and wordmark, as SVG, PNG and PDF.
- **[Icons](dist/favicon/).** For browsers and [web apps](dist/app/web/).
- **[Pictures](dist/social/).** A profile image and a link preview.
- **[Colours](dist/tokens/).** As design tokens and CSS, light and dark.

## 🚀 Quick start

| For | Take |
| --- | --- |
| a page or header | [Horizontal logo](dist/logo/svg/open-conventions-logo-horizontal-color-on-light.svg) |
| a cover | [Stacked logo](dist/logo/svg/open-conventions-logo-stacked-color-on-light.svg) |
| a profile | [Profile image](dist/social/open-conventions-avatar-800.png) |

Every logo also comes for dark backgrounds, with `on-dark` in its name. To compare them all,
download the repository and open `dist/preview/index.html` in a browser.

## 🧭 How it works

A script draws the logos from [coordinates](src/drawing.json) and [colours](src/tokens.json).
[brand-base] turns them into the release in `dist/`. Repositories copy it from a release tag,
together with its [manifest](dist/manifest.json).

## 🤝 Contribute

`scripts/build` draws and builds everything, `scripts/check` is the gate, both in the Nix dev shell.
Start with [AGENTS.md](AGENTS.md).

`scripts/release` makes the release of the version in `VERSION`: `--dry-run` tries it, and only
`--publish` pushes the tag and publishes.

## 📜 Licence

The artwork is [reserved](RIGHTS.md): you may use the unchanged logo to name the project and pass it
on with our repositories. The colour values are free. Texts are under CC BY 4.0, scripts and
configuration under Apache-2.0. Details: [`REUSE.toml`](REUSE.toml).

[open-conventions]: https://github.com/openconventions
[brand-base]: https://github.com/openconventions/brand-base
