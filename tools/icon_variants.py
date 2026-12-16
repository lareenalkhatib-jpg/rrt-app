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
