# brand

The Amarelo Performativo mark: a yellow square in quotation marks. The marks are Space Grotesk's own, at weight 700, drawn as outlines, so no file needs the font to show.

## Files

| File                  | What it is                                                                 |
| --------------------- | -------------------------------------------------------------------------- |
| `mark.svg`            | The mark on a near-black tile (`#18181B`), marks and square in `#FFD60A`.   |
| `mark-light.svg`      | On a paper tile (`#FAFAFA`): dark marks, yellow square.                     |
| `mark-small.svg`      | For 32 px and below: single marks and a larger square.                      |
| `mark-mono.svg`       | One colour, `currentColor`, no tile.                                        |
| `lockup-dark.svg`     | The mark beside the name, for a dark surface.                               |
| `lockup-light.svg`    | The mark beside the name, for a light surface.                              |
| `avatar-1024.png`     | `mark.svg` as an image, for profile pictures.                               |
| `fonts/`              | Space Grotesk as latin WOFF2, with its OFL licence.                         |
| `tools/build-mark.py` | Regenerates the SVG files from the font.                                    |

## Rebuild

```sh
uv run --with fonttools --with brotli python brand/tools/build-mark.py
rsvg-convert -w 1024 brand/mark.svg -o brand/avatar-1024.png
```
