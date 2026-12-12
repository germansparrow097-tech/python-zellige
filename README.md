# Python Zellige

Draw a Moroccan-inspired mosaic of eight-point stars with Python 3.8+ and the standard library.

![Six rows of teal and gold stars on midnight blue](preview.svg)

## Make your own

```sh
python zellige.py
python zellige.py --palette marrakech --size 4 --output sunset.svg
```

Open `mosaic.svg` or `sunset.svg` in your browser. Choose a fresh filename for each run to protect existing drawings.

- `--size` sets the number of tiles per side, from 1 to 50. The default is 6.
- `--palette` accepts `fes` (default) or `marrakech`. Add a tuple of four hex colors to `PALETTES` to design your own.

The script alternates two radii around a circle to draw a star, then rotates a smaller copy by 22.5 degrees. SVG repeats one tile across the canvas, so even a 50 by 50 mosaic stays small.
