"""Generate a tiled eight-point star mosaic using only the standard library."""
import argparse
import math
from pathlib import Path

PALETTES = {
    "fes": ("#faf2dc", "#16345b", "#10847f", "#e6ad47"),
    "marrakech": ("#fff1dc", "#793934", "#ca6241", "#24948a"),
}


def star(radius):
    points = []
    for i in range(16):
        angle = i * math.pi / 8
        r = radius if i % 2 == 0 else radius * 0.55
        points.append(f"{r * math.cos(angle):.2f},{r * math.sin(angle):.2f}")
    return " ".join(points)


def mosaic(size=6, palette="fes"):
    if not 1 <= size <= 50:
        raise ValueError("Choose a size from 1 to 50")
    grout, dark, light, accent = PALETTES[palette]
    side = size * 100
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {side} {side}" width="800" height="800">
  <title>Eight-point star mosaic</title>
  <defs>
    <pattern id="tile" width="100" height="100" patternUnits="userSpaceOnUse">
      <rect width="100" height="100" fill="{dark}"/>
      <g transform="translate(50 50)" stroke="{grout}" stroke-width="1.6">
        <path d="M-50 0 L0 -50 50 0 0 50Z" fill="{accent}"/>
        <polygon points="{star(46)}" fill="{light}"/>
        <polygon points="{star(25)}" transform="rotate(22.5)" fill="{dark}"/>
        <path d="M0 -10 L10 0 0 10 -10 0Z" fill="{accent}"/>
      </g>
    </pattern>
  </defs>
  <rect width="100%" height="100%" fill="url(#tile)"/>
</svg>
"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--palette", choices=PALETTES, default="fes")
    parser.add_argument("--size", type=int, default=6, help="Tiles per side (1-50)")
    parser.add_argument("--output", type=Path, default=Path("mosaic.svg"))
    args = parser.parse_args()
    try:
        svg = mosaic(args.size, args.palette)
        with args.output.open("x", encoding="utf-8") as file:
            file.write(svg)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print(f"Saved {args.output}")
