import re, cairosvg, sys
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__))),'icon.svg')).read()
inner=src[src.index('<g transform="translate(256 256)'):src.rindex('</g>')+4]
def art(m):
    g=inner
    for a,b in m.items(): g=g.replace(a,b)
    return g
V={
 'A':('#ffffff',{}),
 'B':('#c8102e',{'#e4e8ea':'#a30c25','fill="#fff"':'fill="#c8102e"','#c8102e"/>\n    <rect x="322" y="268" width="122" height="22" rx="11" fill="#e2384f"':'#ffffff"/>\n    <rect x="322" y="268" width="122" height="22" rx="11" fill="#f3f3f3"','#9e0b23':'#d8d8d8'}),
 'C':('#0f6e72',{'#e4e8ea':'#0b5558','#126a6e':'#7fd0d2','#1b8a8f':'#a8e6e7'}),
}
def icon(k,bg_rx=0,scale=1.0,bg=True):
    if k=='D':
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{'<rect width="512" height="512" rx="%d" fill="#c8102e"/>'%bg_rx if bg else ''}
<g transform="translate(256 256) scale({scale}) translate(-256 -256)">
<text x="256" y="310" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="150" fill="#ffffff" letter-spacing="4">RRT</text>
<path d="M96 380 H200 L222 350 L250 420 L282 336 L304 380 H416" fill="none" stroke="#ffffff" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="206" y="92" width="100" height="74" rx="16" fill="#ffffff"/><rect x="236" y="76" width="40" height="22" rx="8" fill="none" stroke="#ffffff" stroke-width="10"/><rect x="250" y="106" width="12" height="46" rx="3" fill="#c8102e"/><rect x="233" y="123" width="46" height="12" rx="3" fill="#c8102e"/>
</g></svg>'''
    bgc,m=V[k]
    g=art(m)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{"<rect width=\"512\" height=\"512\" rx=\"%d\" fill=\"%s\"/>"%(bg_rx,bgc) if bg else ""}<g transform="translate(256 256) scale({scale}) translate(-256 -256)">{g}</g></svg>'

import re as _re
def _wrap(bg, body, rx, scale, bgon=True, defs=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs>{defs}</defs>'
            + (f'<rect width="512" height="512" rx="{rx}" fill="{bg}"/>' if bgon else '')
            + f'<g transform="translate(256 256) scale({scale}) translate(-256 -256)">{body}</g></svg>')

def icon2(k, bg_rx=0, scale=1.0, bg=True):
    if k == 'E':  # night shift: dark navy, glowing red bag
        g = art({'#e4e8ea': '#26324a'})
        return _wrap('url(#n)', g, bg_rx, scale, bg, '<linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#22304a"/><stop offset="1" stop-color="#0e131d"/></linearGradient>')
    if k == 'F':  # white silhouette on red-orange gradient
        g = inner.replace('fill="#fff"', 'fill="CROSS"')
        g = _re.sub(r'(fill|stroke)="#[0-9a-fA-F]{6}"', r'\1="#ffffff"', g)
        g = g.replace('fill="CROSS"', 'fill="#e0352b"').replace('<ellipse cx="290" cy="418" rx="170" ry="14" fill="#ffffff"/>', '<ellipse cx="290" cy="418" rx="170" ry="14" fill="#ffffff" opacity=".25"/>')
        return _wrap('url(#f)', g, bg_rx, scale, bg, '<linearGradient id="f" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#c8102e"/><stop offset="1" stop-color="#ff7a3d"/></linearGradient>')
    if k == 'G':  # the emergency bag alone, big
        b = ('<ellipse cx="256" cy="430" rx="150" ry="16" fill="#e4e8ea"/>'
             '<rect x="226" y="70" width="14" height="90" rx="5" fill="#4a4f55"/><rect x="272" y="70" width="14" height="90" rx="5" fill="#4a4f55"/>'
             '<rect x="210" y="56" width="92" height="26" rx="13" fill="#2d3136"/>'
             '<rect x="126" y="150" width="260" height="262" rx="44" fill="#c8102e"/>'
             '<rect x="126" y="150" width="260" height="46" rx="23" fill="#e2384f"/>'
             '<rect x="126" y="372" width="260" height="40" rx="20" fill="#9e0b23"/>'
             '<rect x="232" y="222" width="48" height="128" rx="8" fill="#fff"/><rect x="192" y="262" width="128" height="48" rx="8" fill="#fff"/>'
             '<circle cx="170" cy="420" r="26" fill="#2d3136"/><circle cx="170" cy="420" r="10" fill="#9aa1a8"/>'
             '<circle cx="342" cy="420" r="26" fill="#2d3136"/><circle cx="342" cy="420" r="10" fill="#9aa1a8"/>')
        return _wrap('#ffffff', b, bg_rx, scale, bg)
    if k == 'H':  # teal badge: white bag crossed by a heartbeat
        b = ('<rect x="196" y="112" width="120" height="50" rx="22" fill="none" stroke="#fff" stroke-width="20"/>'
             '<rect x="112" y="150" width="288" height="230" rx="50" fill="#fff"/>'
             '<path d="M60 268 H170 L196 226 L232 330 L272 196 L300 268 H452" fill="none" stroke="#0f6e72" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/>'
             '<path d="M60 268 H112 M400 268 H452" stroke="#fff" stroke-width="22" stroke-linecap="round"/>'
             '<text x="256" y="452" text-anchor="middle" font-family="DejaVu Sans" font-weight="bold" font-size="56" fill="#fff" letter-spacing="6">RRT</text>')
        return _wrap('#0f6e72', b, bg_rx, scale, bg)
    return icon(k, bg_rx, scale, bg)
