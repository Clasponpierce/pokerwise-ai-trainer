"""Generates the README hero in two forms from one description:

  assets/banner.svg              animated, CSS keyframes only, no scripts, system font stack
  design/marketing/banner.html   the same SVG inlined, with the Apple families named first
                                 (rendered to assets/banner.png by design/render.py)

Run from the repo root:  python design/marketing/gen_banner.py

Animation (10 s loop): the finished answer is the resting state (so a viewer that shows only the
first frame still gets the whole picture). It fades out, the question bubble arrives, three dots
think, the answer appears in chunks, the three bars grow, and everything holds to the end.
State at 100 % equals state at 0 %, so the loop is seamless.
"""
from pathlib import Path

root = Path(__file__).resolve().parents[2]

SYS = "-apple-system,BlinkMacSystemFont,'SF Pro Display','Segoe UI',Inter,'Helvetica Neue',Arial,sans-serif"
MOCK = "'SF Pro'," + SYS                      # banner.html only: the render pipeline supplies SF Pro locally
BG, PANEL, PANEL2, LINE, LINE2 = '#0a0e15', '#111824', '#162030', '#1d2737', '#28354a'
TEXT, TEXT2, TEXT3 = '#e8eef6', '#9eabbd', '#5f6d82'
ACC, SOFT, ACCLINE, TRACK, MUTE = '#7dd3fc', '#13283a', '#23435a', '#1a2433', '#46566d'
DUR = 10                                     # seconds
OUT0, OUT1 = 7, 11                           # the finished thread fades out between these percents, then replays

css = []


def fade(name, a, b, prop='opacity'):
    """Element is visible at rest, leaves with the thread, then comes back between a % and b %."""
    css.append(f".{name}{{animation:{name} {DUR}s linear infinite}}"
               f"@keyframes {name}{{0%,{OUT0}%{{{prop}:1}}{OUT1}%,{a:g}%{{{prop}:0}}{b:g}%,100%{{{prop}:1}}}}")


def grow(name, a, b, x):
    """Bar fill is full at rest, fades out with the thread, then grows again from the left edge x between a % and b %."""
    css.append(f".{name}{{transform-box:view-box;transform-origin:{x:g}px 0;animation:{name} {DUR}s ease-in-out infinite}}"
               f"@keyframes {name}{{0%,{OUT0}%{{transform:scaleX(1);opacity:1}}{OUT1}%{{transform:scaleX(1);opacity:0}}"
               f"{OUT1 + 1}%{{transform:scaleX(0);opacity:0}}{OUT1 + 2}%,{a:g}%{{transform:scaleX(0);opacity:1}}"
               f"{b:g}%,100%{{transform:scaleX(1);opacity:1}}}}")


# ---- thread: bubble, avatar, thinking dots, answer chunks, sub line ----
fade('bub', 15, 19)
fade('av', 21, 24)
css.append(f".dots{{animation:dots {DUR}s linear infinite}}"
           "@keyframes dots{0%,21%{opacity:0}23%,30%{opacity:1}32%,100%{opacity:0}}")
for i in range(3):
    css.append(f".d{i}{{animation:d{i} .9s linear infinite}}"
               f"@keyframes d{i}{{0%,100%{{fill-opacity:.3}}{10 + i * 30}%,{30 + i * 30}%{{fill-opacity:1}}}}")
CHUNKS = [('Your small blind', TEXT), (' loses ', TEXT), ('38 bb per', ACC), (' 100 hands', ACC), ('.', TEXT)]
for i in range(len(CHUNKS)):
    fade(f'c{i}', 32 + i * 2.5, 35 + i * 2.5, 'fill-opacity')
fade('sub', 45, 49)

# ---- three bars ----
BARS = [('Limped pots', '−14', 14, ACC), ('Folding to re-raises', '−11', 11, ACC), ('Everything else', '−13', 13, MUTE)]
X0, COLW, GAP, BY = 124, 339, 37.5, 284
bars = ''
for i, (label, val, n, col) in enumerate(BARS):
    x = X0 + i * (COLW + GAP)
    fade(f'bl{i}', 51 + i * 1.5, 54 + i * 1.5)
    grow(f'bf{i}', 54 + i * 3, 62 + i * 3, x)
    fade(f'bv{i}', 60 + i * 3, 63 + i * 3)
    bars += (f'\n  <g class="bl{i}"><text x="{x:g}" y="{BY + 14}" font-size="17" fill="{TEXT2}">{label}</text>'
             f'<rect x="{x:g}" y="{BY + 28}" width="{COLW}" height="12" rx="4" fill="{TRACK}"/></g>'
             f'\n  <rect class="bf{i}" x="{x:g}" y="{BY + 28}" width="{round(COLW * n / 14, 1):g}" height="12" rx="4" fill="{col}"/>'
             f'\n  <text class="bv{i}" x="{x + COLW:g}" y="{BY + 14}" font-size="19" font-weight="600" fill="{TEXT}" text-anchor="end">{val}</text>')

lead = ''.join(f'<tspan class="c{i}" fill="{col}">{txt}</tspan>' for i, (txt, col) in enumerate(CHUNKS))
BW, BH, BX1, BYT = 446, 48, 1216, 90          # question bubble: width, height, right edge, top
bx0 = BX1 - BW
bubble = (f'M{bx0 + 16} {BYT}H{BX1 - 16}a16 16 0 0 1 16 16V{BYT + BH - 4}a4 4 0 0 1-4 4H{bx0 + 16}'
          f'a16 16 0 0 1-16-16V{BYT + 16}a16 16 0 0 1 16-16z')


def svg(font):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="400" viewBox="0 0 1280 400" role="img" aria-labelledby="t d" font-family="{font}">
  <title id="t">Riverwise — free AI poker coach that answers questions about your own hand histories</title>
  <desc id="d">A question is asked: why do I lose so much from the small blind? Riverwise answers from the player's own hand database: your small blind loses 38 bb per 100 hands, with three bars showing where the losses come from.</desc>
  <style>
    {chr(10).join('    ' + c for c in css).strip()}
  </style>
  <rect width="1280" height="400" fill="{BG}"/>

  <!-- brand -->
  <g transform="translate(64 30) scale(1.3333)" fill="none" stroke="{ACC}" stroke-width="2">
    <rect x="1" y="1" width="22" height="22" rx="7"/>
    <path d="M6 15c2.2-2.4 4-2.4 6 0s3.8 2.4 6 0" stroke-linecap="round"/>
    <circle cx="12" cy="8.5" r="1.8" fill="{ACC}" stroke="none"/>
  </g>
  <text x="108" y="55" font-size="24" font-weight="700" fill="{TEXT}" letter-spacing="-.2">Riverwise</text>
  <text x="1216" y="54" font-size="18" fill="{TEXT2}" text-anchor="end"><tspan font-weight="600" fill="{TEXT}">Free AI poker coach</tspan> for your own hand histories</text>

  <!-- the question -->
  <g class="bub">
    <path d="{bubble}" fill="{PANEL2}" stroke="{LINE2}"/>
    <text x="{bx0 + BW / 2:g}" y="{BYT + 30.5:g}" font-size="19" fill="{TEXT}" text-anchor="middle">Why do I lose so much from the small blind?</text>
  </g>

  <!-- the answer -->
  <g class="av">
    <rect x="64.5" y="170.5" width="41" height="41" rx="11.5" fill="{SOFT}" stroke="{ACCLINE}"/>
    <path d="M74.5 195.5c3.5-3.9 7-3.9 10.5 0s7 3.9 10.5 0" fill="none" stroke="{ACC}" stroke-width="3.4" stroke-linecap="round"/>
    <circle cx="85" cy="184" r="3.3" fill="{ACC}"/>
  </g>
  <g class="dots" fill="{ACC}"><circle class="d0" cx="130" cy="191" r="4"/><circle class="d1" cx="146" cy="191" r="4"/><circle class="d2" cx="162" cy="191" r="4"/></g>
  <text x="124" y="207" font-size="48" font-weight="500" letter-spacing="-.5">{lead}</text>
  <text class="sub" x="124" y="248" font-size="21" fill="{TEXT2}">Winning players at your stakes lose about 22. Two habits make the difference.</text>

  <!-- where the losses come from -->{bars}

  <text x="124" y="368" font-size="15" fill="{TEXT3}">AI can be wrong. Numbers come from your own hand database. Local model, offline, after you play.</text>
</svg>
'''


(root / 'assets').mkdir(exist_ok=True)
(root / 'assets/banner.svg').write_text(svg(SYS), encoding='utf-8', newline='\n')
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Riverwise — README banner 1280×400 (generated by gen_banner.py; do not edit by hand)</title>
<style>html,body{{margin:0;width:1280px;height:400px;overflow:hidden;background:{BG}}}svg{{display:block}}</style>
</head>
<body>
{svg(MOCK)}</body>
</html>
'''
(root / 'design/marketing/banner.html').write_text(html, encoding='utf-8', newline='\n')
print('wrote assets/banner.svg', (root / 'assets/banner.svg').stat().st_size, 'bytes, design/marketing/banner.html')
