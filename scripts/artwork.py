"""Draws the artwork from src/drawing.json. All measurements are in local SVG units."""

import argparse
import json
from math import cos, radians, sin
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"


def group(transform, content):
    return f'<g transform="{transform}">\n{content}\n</g>'


def path(data):
    return f'<path d="{" ".join(data.split())}"/>'


def fork(drawing):
    """Cut the initials and veins as one path, with no overlapping seams."""
    spec = drawing["terminals"]
    outer, inner = spec["outer"], spec["inner"]
    o, c = spec["o"], spec["c"]
    half = spec["opening"] / 2

    def point(center, radius, angle):
        x, y = center
        a = radians(angle)
        return f"{x + radius * cos(a):.5f} {y + radius * sin(a):.5f}"

    # Each join touches the same circle as its arc. Both C ends lie
    # on mirrored radii, giving them identical thickness at any scale.
    return " ".join(drawing["branch"]).format(
        o_start=point(o, outer, 111),
        o_arc=f"A{outer} {outer} 0 1 1 {point(o, outer, 84)}",
        c_start=point(c, outer, 166),
        c_arc=(
            f"A{outer} {outer} 0 0 1 {point(c, outer, -half)} "
            f"L{point(c, inner, -half)} A{inner} {inner} 0 1 0 {point(c, inner, half)} "
            f"L{point(c, outer, half)} A{outer} {outer} 0 0 1 {point(c, outer, 140)}"
        ),
    )


def artwork():
    palette = json.loads((SRC / "tokens.json").read_text())["color"]["palette"]
    blue = palette["ultramarine"]["$value"]["hex"]
    porcelain = palette["porcelain"]["$value"]["hex"]
    drawing = json.loads((SRC / "drawing.json").read_text())
    # The base runs from (210, 582) to (244, 592). Its midpoint (227, 587)
    # plus the inward normal (5, -17) gives the fork tip (232, 570).
    leaf = drawing["leaf"]
    spec = drawing["terminals"]
    x, y = spec["o"]
    counter = f'<circle cx="{x}" cy="{y}" r="{spec["inner"]}"/>'
    mark = group("translate(-189 -72)", path(" ".join(leaf + [fork(drawing)])) + "\n" + counter)
    small = group("translate(-189 -72)", path(" ".join(leaf + drawing["small"])))
    word = "\n".join(group(f"translate({x} 7)", path(drawing["glyphs"][ch]))
                     for ch, x in zip("OpenConventions", drawing["positions"], strict=True))
    horizontal = (1180, 208, group("scale(.4)", mark) + group("translate(216 54)", word))
    stacked = (964, 955, group("translate(173 0) scale(1.54)", mark)
               + group("translate(0 848)", word))
    drawings = {"horizontal": horizontal, "stacked": stacked,
                "symbol": (450, 520, mark), "wordmark": (964, 107, word)}

    def svg(width, height, content, fill, background=None):
        tile = f'<rect width="{width}" height="{height}" fill="{background}"/>' if background else ""
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">\n'
                f'<title>Open Conventions</title>\n{tile}<g fill="{fill}" fill-rule="evenodd">\n'
                f'{content}\n</g>\n</svg>\n')

    for name, layout in drawings.items():
        for variant, fill in [("color", blue), ("reverse", porcelain), ("black", "#000000"),
                              ("white", "#ffffff"), ("grayscale", "#222222")]:
            yield f"logo/{name}-{variant}.svg", svg(*layout, fill)

    yield "web/favicon.svg", svg(560, 560, group("translate(55 20)", small), blue, porcelain)
    yield "web/app.svg", svg(730, 730, group("translate(140 105)", mark), blue, porcelain)
    yield "web/maskable.svg", svg(900, 900, group("translate(225 190)", mark), blue, porcelain)
    yield "web/monochrome.svg", svg(730, 730, group("translate(140 105)", mark), "#000000")
    yield "social/og.svg", svg(1200, 630, group("translate(98.5 227) scale(.85)", horizontal[2]),
                               porcelain, blue)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    for name, content in artwork():
        file = SRC / name
        if args.check:
            if not file.exists() or file.read_text() != content:
                raise SystemExit(f"{file} is stale. Run scripts/build.")
        else:
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(content)
