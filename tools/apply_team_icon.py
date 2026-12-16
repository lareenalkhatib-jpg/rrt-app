"""Apply a team icon variant (default 3, emergency red) to web + Android icons."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import cairosvg
from team_icon import team_svg
v = int(sys.argv[1]) if len(sys.argv) > 1 else 3
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
res = os.path.join(root, 'android/app/src/main/res')
png = lambda svg, p, n: cairosvg.svg2png(bytestring=svg.encode(), write_to=p, output_width=n, output_height=n)
for n, name in ((192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png')):
    png(team_svg(v, 0), os.path.join(root, name), n)
open(os.path.join(root, 'icon.svg'), 'w').write(team_svg(v, 0))
empty = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"></svg>'
for d, n in {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}.items():
    png(team_svg(v, 112), os.path.join(res, f'mipmap-{d}/ic_launcher.png'), n)
    big = n * 108 // 48
    png(team_svg(v, 0, bg=False, scale=0.7), os.path.join(res, f'mipmap-{d}/ic_launcher_foreground.png'), big)
    # background = the gradient only
    s = team_svg(v, 0).split('<g transform')[0] + '</svg>'
    png(s, os.path.join(res, f'mipmap-{d}/ic_launcher_background.png'), big)
open(os.path.join(res, 'mipmap-anydpi-v26/ic_launcher.xml'), 'w').write(
    '<?xml version="1.0" encoding="utf-8"?>\n<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
    '    <background android:drawable="@mipmap/ic_launcher_background" />\n'
    '    <foreground android:drawable="@mipmap/ic_launcher_foreground" />\n</adaptive-icon>\n')
p = os.path.join(res, 'values/ic_launcher_background.xml')
if os.path.exists(p): os.remove(p)
print('applied team icon variant', v)
