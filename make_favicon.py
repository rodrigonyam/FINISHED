"""
make_favicon.py

Converts `favicon.svg` into a multi-size `favicon.ico` for older browsers.

Usage:
  1) Install dependencies:
     pip install pillow cairosvg

  2) Run:
     python make_favicon.py

This script will produce `favicon.ico` in the current directory.
"""
from pathlib import Path
import sys

SVG = Path(__file__).with_name('favicon.svg')
OUT = Path(__file__).with_name('favicon.ico')
TMP_PNG = Path(__file__).with_name('favicon_tmp.png')

if not SVG.exists():
    print(f"Source SVG not found at {SVG}. Put favicon.svg beside this script.")
    sys.exit(2)

try:
    import cairosvg
except Exception as e:
    print("cairosvg is required to convert SVG to PNG. Install with: pip install cairosvg")
    sys.exit(2)

try:
    from PIL import Image
except Exception:
    print("Pillow is required to write the .ico file. Install with: pip install pillow")
    sys.exit(2)

# Render SVG to a PNG at 256x256 for quality, then save as multi-size ICO.
print(f"Rendering {SVG} -> temporary PNG ({TMP_PNG})...")
try:
    cairosvg.svg2png(url=str(SVG), write_to=str(TMP_PNG), output_width=256, output_height=256)
except Exception as e:
    print("Failed to render SVG to PNG:", e)
    sys.exit(3)

print("Saving multi-size ICO (256, 128, 64, 32, 16)...")
try:
    im = Image.open(TMP_PNG).convert('RGBA')
    sizes = [(256,256),(128,128),(64,64),(32,32),(16,16)]
    icons = [im.resize(s, Image.LANCZOS) for s in sizes]
    # Pillow expects the first image and sizes list when saving ico
    icons[0].save(OUT, format='ICO', sizes=[(s[0], s[1]) for s in sizes])
    print(f"Created {OUT}")
finally:
    try:
        TMP_PNG.unlink()
    except Exception:
        pass
