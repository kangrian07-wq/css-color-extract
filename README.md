# css-color-extract

Extract the color palette your CSS **actually** uses: hex (normalized
to `#rrggbb`), `rgb()`/`rgba()`, `hsl()`/`hsla()`, and named colors,
sorted by frequency. Made for design audits — and for finding the
eleven slightly-different grays hiding in a stylesheet. Comments are
ignored. Zero dependencies.

## Try it in 1 minute

```bash
git clone https://github.com/kangrian07-wq/css-color-extract
cd css-color-extract
python3 css_color_extract.py examples/site.css
python3 css_color_extract.py src/*.css --min 3   # only recurring colors
```

## Tests

```bash
python3 -m unittest -v
```
