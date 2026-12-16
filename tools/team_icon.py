"""RRT team icon (navy, three staff, red arc and heartbeat) and its variations.
team_svg(variant, rx) returns SVG text. Variants: 1 full, 2 no subtitle, 3 red, 4 white, 5 simple, 6 teal."""

def team_svg(v=1, rx=0, bg=True, scale=1.0):
    navy = '#0e2b63'
    pal = {  # background stops, figure fill, figure shade, outline, accent (arc+ECG), text
        1: ('#1c4a96', '#0a2357', '#ffffff', '#eef2f8', navy, '#e3262f', '#ffffff'),
        2: ('#1c4a96', '#0a2357', '#ffffff', '#eef2f8', navy, '#e3262f', '#ffffff'),
        3: ('#e0293a', '#a50b20', '#ffffff', '#fbe9ec', '#8a0a1d', '#ffffff', '#ffffff'),
        4: ('#ffffff', '#eef2f8', '#14397a', '#1c4a96', '#ffffff', '#e3262f', '#0e2b63'),
        5: ('#1c4a96', '#0a2357', '#ffffff', '#eef2f8', navy, '#e3262f', '#ffffff'),
        6: ('#13878b', '#0a4f52', '#ffffff', '#e8f6f6', '#0a4f52', '#ffd23f', '#ffffff'),
    }[v]
    b0, b1, fg, fg2, ol, acc, tx = pal
    people = f'''
    <g><path d="M86 336 C88 284 108 262 150 254 C192 262 212 284 214 336 Z" fill="{fg2}"/>
      <path d="M128 256 L150 284 L172 256" fill="none" stroke="{ol}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M118 196 C112 222 116 244 124 250 L132 228 Z" fill="{fg2}"/>
      <ellipse cx="150" cy="206" rx="31" ry="38" fill="{fg2}"/>
      <path d="M116 190 C116 160 184 160 184 190 L182 198 C160 190 140 190 118 198 Z" fill="{fg}" stroke="{ol}" stroke-width="3"/>
      <path d="M150 166 v20 M140 176 h20" stroke="{ol}" stroke-width="5" stroke-linecap="round"/></g>
    <g><path d="M298 336 C300 284 320 262 362 254 C404 262 424 284 426 336 Z" fill="{fg2}"/>
      <path d="M340 256 L362 286 L384 256" fill="none" stroke="{ol}" stroke-width="5" stroke-linejoin="round"/>
      <path d="M386 292 h16" stroke="{ol}" stroke-width="4" stroke-linecap="round"/>
      <ellipse cx="362" cy="206" rx="32" ry="40" fill="{fg2}"/></g>
    <g stroke="{ol}" stroke-width="7"><path d="M168 340 C170 268 196 232 256 222 C316 232 342 268 344 340 Z" fill="{fg}"/>
      <ellipse cx="256" cy="164" rx="44" ry="46" fill="{fg}"/></g>
    <rect x="236" y="200" width="40" height="24" fill="{fg}"/>
    <path d="M222 226 L256 270 L290 226" fill="none" stroke="{ol}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M214 236 C200 262 200 290 214 306 M298 236 C312 262 312 284 304 300" fill="none" stroke="{ol}" stroke-width="5" stroke-linecap="round"/>
    <circle cx="304" cy="308" r="10" fill="none" stroke="{ol}" stroke-width="5"/><circle cx="214" cy="310" r="5" fill="{ol}"/>'''
    arc = f'<path d="M66 270 A190 226 0 0 1 446 270" fill="none" stroke="{acc}" stroke-width="9" stroke-linecap="round"/>'
    ecg = f'<path d="M40 350 H206 L218 338 L230 352 L244 300 L258 382 L270 322 L280 356 L290 344 L300 350 H472" fill="none" stroke="{acc}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    font = 'font-family="Inter, DejaVu Sans, sans-serif"'
    if v == 1 or v in (3, 4, 6):
        body = arc + people + ecg + f'<text x="256" y="450" text-anchor="middle" {font} font-weight="900" font-size="112" fill="{tx}">RRT</text><text x="256" y="490" text-anchor="middle" {font} font-weight="700" font-size="34" fill="{tx}">Rapid Response Team</text>'
        inner = f'<g transform="translate(256 256) scale(.92) translate(-256 -262)">{body}</g>'
    elif v == 2:
        body = arc + people + ecg + f'<text x="256" y="478" text-anchor="middle" {font} font-weight="900" font-size="138" fill="{tx}">RRT</text>'
        inner = f'<g transform="translate(256 256) scale(.92) translate(-256 -262)">{body}</g>'
    else:  # 5 simple: arc, big RRT, heartbeat
        inner = (f'<path d="M120 172 A140 112 0 0 1 392 172" fill="none" stroke="{acc}" stroke-width="14" stroke-linecap="round"/>'
                 f'<text x="256" y="310" text-anchor="middle" {font} font-weight="900" font-size="150" fill="{tx}">RRT</text>'
                 f'<path d="M60 380 H196 L212 362 L228 382 L246 320 L264 430 L280 350 L294 390 L306 372 L318 380 H452" fill="none" stroke="{acc}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    inner = f'<g transform="translate(256 256) scale({scale}) translate(-256 -256)">{inner}</g>'
    defs = f'<defs><radialGradient id="bg" cx="50%" cy="38%" r="75%"><stop offset="0" stop-color="{b0}"/><stop offset="1" stop-color="{b1}"/></radialGradient></defs>'
    back = f'<rect width="512" height="512" rx="{rx}" fill="url(#bg)"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">{defs}{back}{inner}</svg>'
