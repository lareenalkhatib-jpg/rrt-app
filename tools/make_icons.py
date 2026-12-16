"""Render the RRT app icons for web and Android from icon.svg.
Usage: python3 tools/make_icons.py [A-H]   (A = current clean white design)
Needs: pip install cairosvg
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import cairosvg
from icon_variants import icon2 as icon, V

k = (sys.argv[1] if len(sys.argv) > 1 else 'A').upper()
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(root, 'android/app/src/main/res')
png = lambda svg, path, n: cairosvg.svg2png(bytestring=svg.encode(), write_to=path, output_width=n, output_height=n)
art = 1.0 if k in 'DGH' else 1.2

# Web / iOS: full-bleed squares (the phone rounds them itself)
for n, name in ((192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')):
    png(icon(k, 0, art), os.path.join(root, name), n)

# Android legacy launcher icons: rounded corners, transparent outside
for d, n in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    png(icon(k, 112, art), os.path.join(res, f'mipmap-{d}/ic_launcher.png'), n)
    # Adaptive icon foreground: 108dp canvas, art kept inside the 66dp safe zone
    png(icon(k, 0, 0.75 * art, bg=False), os.path.join(res, f'mipmap-{d}/ic_launcher_foreground.png'), n * 108 // 48)

bg = {'B': '#c8102e', 'D': '#c8102e', 'E': '#141a26', 'F': '#e0352b', 'G': '#ffffff', 'H': '#0f6e72'}.get(k) or V[k][0]
os.makedirs(os.path.join(res, 'mipmap-anydpi-v26'), exist_ok=True)
open(os.path.join(res, 'values/ic_launcher_background.xml'), 'w').write(
    f'<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">{bg}</color>\n</resources>\n')
open(os.path.join(res, 'mipmap-anydpi-v26/ic_launcher.xml'), 'w').write(
    '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@color/ic_launcher_background" />\n'
    '    <foreground android:drawable="@mipmap/ic_launcher_foreground" />\n</adaptive-icon>\n')
print('icons written for option', k)
