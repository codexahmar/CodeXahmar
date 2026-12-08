# Draws every card of the profile README into src/
# Run: GH_TOKEN=... python draw.py && python build.py
import datetime as dt, json, os, subprocess, urllib.request
from collections import defaultdict

HEAD = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{a}">
<style>
/*FONTS*/
.s{{font-family:'SG',-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.m{{font-family:'JB',ui-monospace,SFMono-Regular,Menlo,monospace}}
.up{{animation:up .7s cubic-bezier(.2,.8,.2,1) both}}
@keyframes up{{from{{opacity:0;transform:translateY(12px)}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
'''
DOTS = '<defs><pattern id="g" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="#1e1e25"/></pattern></defs>'

def card(w, h):
    return f'<rect width="{w}" height="{h}" rx="22" fill="#0a0a0a"/><rect width="{w}" height="{h}" rx="22" fill="url(#g)"/><rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="21.5" fill="none" stroke="#ff6b35"/>'

def w(name, s):
    with open(f'src/{name}.svg', 'w') as f:
        f.write(s)

# Hero section - Ahmar Yar Khan with orange theme
chips = [('MERN Stack', 1), ('Flutter Developer', 0), ('Full-Stack Engineer', 0)]
x, cs = 208, []
for i, (t, hot) in enumerate(chips):
    cw = len(t) * 8.4 + 30
    stroke_color = '#ff6b35' if hot else '#26262d'
    cs.append(f'<g class="up" style="animation-delay:{.45 + i*.08:.2f}s"><rect x="{x}" y="214" width="{cw:.0f}" height="36" rx="18" fill="#0e0e11" stroke="{stroke_color}"/><text x="{x + 15}" y="237" class="m" font-size="14" fill="#f1f1ec">{t}</text></g>')
    x += cw + 12

w('hero', HEAD.format(
    w=1200, h=300,
    a="Hi, I'm Ahmar Yar Khan, Software Engineer & Full-Stack Developer",
    css='.st{transform-box:fill-box;transform-origin:center;animation:st .6s cubic-bezier(.34,1.56,.64,1) .7s both}@keyframes st{from{opacity:0;transform:rotate(-14deg) scale(.6)}}'
) + DOTS + card(1200, 300) + f'''
<g class="up" transform="translate(40,52) scale(.72)">
<path d="M46 18 H154 V122 C154 152 130 170 100 182 C70 170 46 152 46 122 Z" fill="none" stroke="#ff6b35" stroke-width="9"/>
<clipPath id="crin"><path d="M62 34 H138 V120 C138 142 121 156 100 165 C79 156 62 142 62 120 Z"/></clipPath>
<g clip-path="url(#crin)"><rect x="62" y="50" width="34" height="150" fill="#ff6b35"/><path d="M104 50 H138 V94 L126 105 L138 116 V200 H104 Z" fill="#ff6b35"/><rect x="62" y="34" width="34" height="8" fill="#ff6b35"/><rect x="104" y="34" width="34" height="8" fill="#0e0e11"/></g>
</g>
<text x="206" y="118" class="s up" font-size="68" font-weight="800" letter-spacing="-2.4" fill="#f1f1ec" style="animation-delay:.1s">Hi, I'm</text>
<rect x="410" y="60" width="152" height="76" rx="12" fill="#ff6b35" class="up" style="animation-delay:.2s"/>
<text x="422" y="118" class="s up" font-size="68" font-weight="800" letter-spacing="-2.4" fill="#0a0a0a" style="animation-delay:.2s">Ahmar</text>
<text x="208" y="176" class="s up" font-size="23" fill="#b9b9c0" style="animation-delay:.3s">Software Engineer &bull; Full-Stack & Mobile Developer</text>
{''.join(cs)}
<g class="st"><g transform="rotate(-4 1040 70)"><rect x="958" y="44" width="170" height="50" rx="10" fill="#ff6b35"/><text x="1043" y="76" class="m" font-size="19" font-weight="700" fill="#0e0e11" text-anchor="middle">codexahmar.com</text></g></g>
</svg>''')

# Link buttons
for name, label, sub, hot in [('btn-site', 'codexahmar.com', '', 1),
                              ('btn-linkedin', 'LinkedIn', 'ahmaryarkhan', 0),
                              ('btn-x', 'X', '@codexahmar', 0),
                              ('btn-blog', 'Blog', 'Engineering insights', 0)]:
    bw = int(len(label) * 10.2 + (len(sub) * 8.4 + 14 if sub else 0) + 44)
    fg = '#ff6b35' if hot else '#f1f1ec'
    bg = '#ffb347' if hot else '#0a0a0a'
    bd = '#ff6b35' if hot else '#26262d'
    btn_text = f'<text x="22" y="29" class="m" font-size="17" font-weight="700" fill="{fg}">{label}</text>'
    if sub:
        btn_text += f'<tspan font-weight="400" fill="#9d9da5" font-size="14" dx="14">{sub}</tspan>'
    w(name, HEAD.format(w=bw, h=46, a=label, css='') + f'''
<rect x="1" y="1" width="{bw-2}" height="44" rx="12" fill="{bg}" stroke="{bd}"/> {btn_text}
</svg>''')

# Terminal - whoami info
lines = [('$', 'whoami', 'p'), ('', 'ahmar  ·  software engineer  ·  full-stack & mobile', 'b'),
         ('', '3+ years of experience building scalable apps', 'o'),
         ('$', 'cat skills.txt', 'p'), ('→', 'React, Flutter, Node.js, Firebase, Mobile apps', 'n'),
         ('→', 'Building reliable software across web and mobile', 'n'),
         ('→', 'Open to collaboration & new opportunities', 'n')]
y, out = 112, []
for i, (p, t, k) in enumerate(lines):
    if k == 'p' and i: y += 12
    d = .4 + i * .35
    pc = '#ff6b35' if p == '$' else '#7f7f88'
    tc = {'p': '#f1f1ec', 'b': '#f1f1ec', 'o': '#b9b9c0', 'n': '#d9d9d4'}[k]
    fw = '700' if k in 'pb' else '400'
    out.append(f'<g class="ty" style="animation-delay:{d:.2f}s">' + (f'<text x="64" y="{y}" class="m" font-size="18" font-weight="700" fill="{pc}">{p}</text>' if p else '') +
               f'<text x="{90 if p else 64}" y="{y}" class="m" font-size="18" font-weight="{fw}" fill="{tc}">{t}</text></g>')
    y += 34
H = y + 52
symbol_rect = f'<g class="ty" style="animation-delay:{.4 + len(lines)*.35:.2f}s"><text x="64" y="{y + 12}" class="m" font-size="18" font-weight="700" fill="#ff6b35">$</text><rect x="90" y="{y - 3}" width="11" height="20" fill="#ff6b35" class="bl"/></g>'
w('terminal', HEAD.format(w=1200, h=H + 20, a='whoami: Ahmar, software engineer and full-stack developer with 3+ years experience. Now: building mobile apps, working on Flutter projects, contributing to open source.',
  css='.ty{animation:ty .5s steps(18) both}@keyframes ty{from{clip-path:inset(0 100% 0 0)}}.bl{animation:bl 1.1s steps(1) infinite}@keyframes bl{50%{opacity:0}}') + DOTS + card(1200, H + 20) + f'''
<rect x="24" y="24" width="1152" height="{H - 28}" rx="14" fill="#0a0a0a" stroke="#ff6b35"/>
<circle cx="50" cy="52" r="6" fill="#ff6b35"/><circle cx="70" cy="52" r="6" fill="#26262d"/><circle cx="90" cy="52" r="6" fill="#ff6b35"/>
<text x="600" y="57" class="m" font-size="14" fill="#7f7f88" text-anchor="middle">ahmar@codex: ~</text>
<line x1="24" y1="76" x2="1176" y2="76" stroke="#26262d"/>
{''.join(out)}
{symbol_rect}
</svg>''')

# ---- live GitHub numbers ----
LOGIN = 'codexahmar'
token = os.environ.get('GH_TOKEN') or subprocess.run(['gh', 'auth', 'token'], capture_output=True, text=True).stdout.strip()
q = '{ user(login:"%s"){ contributionsCollection{ contributionCalendar{ totalContributions weeks{ contributionDays{ date contributionCount } } } } } }' % LOGIN
req = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': q}).encode(), headers={'Authorization': f'bearer {token}', 'User-Agent': 'profile-readme'})
cal = json.load(urllib.request.urlopen(req))['data']['user']['contributionsCollection']['contributionCalendar']
weeks = [[(dt.date.fromisoformat(d['date']), d['contributionCount']) for d in w['contributionDays']] for w in cal['weeks']]
days = [d for w in weeks for d in w]
today = days[-1][0]
fmt = lambda n: f'{n:,}'
mon = lambda d: d.strftime('%b')

months = defaultdict(int)
for d, n in days: months[(d.year, d.month)] += n
full = {k: v for k, v in months.items() if k != (today.year, today.month)}
bk = max(full, key=full.get)
stamp = f'redrawn every night · {today.day} {today.strftime("%b %Y")}'

# stats: 3 tiles
yr = [(d, n) for d, n in days if d > today - dt.timedelta(days=365)]
bd_day, bd_n = max(yr, key=lambda x: x[1])
tile1_num = fmt(cal['totalContributions'])
tile2_num = fmt(full[bk])
tile3_num = fmt(bd_n)
tile1_label1 = 'contributions in'
tile1_label2 = 'the last year'
tile2_label1 = 'most productive month'
tile2_label2 = dt.date(bk[0], bk[1], 1).strftime("%B %Y")
tile3_label1 = 'record for a single day'
tile3_label2 = f'{bd_day.day} {bd_day.strftime("%b %Y")}'

ts = []
# Tile 1 - hot (orange)
x = 48
ts.append(f'''<g class="up" style="animation-delay:.15s"><rect x="{x}" y="108" width="352" height="168" rx="16" fill="#0e0e11" stroke="#ff6b35"/>
<text x="{x+22}" y="182" class="s" font-size="66" font-weight="800" letter-spacing="-2.4" fill="#ff6b35">{tile1_num}</text>
<text x="{x+22}" y="220" class="m" font-size="14" fill="#9d9da5">{tile1_label1}</text><text x="{x+22}" y="242" class="m" font-size="14" fill="#9d9da5">{tile1_label2}</text></g>''')

# Tile 2
x = 48 + 1 * 376
ts.append(f'''<g class="up" style="animation-delay:.25s"><rect x="{x}" y="108" width="352" height="168" rx="16" fill="#0e0e11" stroke="#26262d"/>
<text x="{x+22}" y="182" class="s" font-size="66" font-weight="800" letter-spacing="-2.4" fill="#f1f1ec">{tile2_num}</text>
<text x="{x+22}" y="220" class="m" font-size="14" fill="#9d9da5">{tile2_label1}</text><text x="{x+22}" y="242" class="m" font-size="14" fill="#9d9da5">{tile2_label2}</text></g>''')

# Tile 3
x = 48 + 2 * 376
ts.append(f'''<g class="up" style="animation-delay:.35s"><rect x="{x}" y="108" width="352" height="168" rx="16" fill="#0e0e11" stroke="#26262d"/>
<text x="{x+22}" y="182" class="s" font-size="66" font-weight="800" letter-spacing="-2.4" fill="#f1f1ec">{tile3_num}</text>
<text x="{x+22}" y="220" class="m" font-size="14" fill="#9d9da5">{tile3_label1}</text><text x="{x+22}" y="242" class="m" font-size="14" fill="#9d9da5">{tile3_label2}</text></g>''')

w('stats', HEAD.format(w=1200, h=316, a=f"On GitHub: {tile1_num} contributions in the last year, {tile2_num} in my most productive month, {tile3_num} as my record for a single day.",
  css='') + DOTS + card(1200, 316) + f'''
<text x="48" y="72" class="s up" font-size="34" font-weight="800" letter-spacing="-1" fill="#f1f1ec">On GitHub</text>
<text x="1152" y="70" class="m up" font-size="14" fill="#7f7f88" text-anchor="end">{stamp}</text>
{''.join(ts)}
</svg>''')

# heatmap: last 26 weeks
last = weeks[-26:]
vals = sorted(n for w_ in last for _, n in w_ if n)
cut = [vals[int(len(vals) * f)] for f in (.25, .5, .75)] if vals else [1, 2, 3]
def shade(n):
    if not n: return '#17171c', '#3a3a42'
    lv = sum(n > c for c in cut)
    if lv == 0: return '#17171c', '#ff6b35'
    elif lv == 1: return '#ff6b35', '#ffa86a'
    elif lv == 2: return '#ffa86a', '#ffb347'
    else: return '#ffb347', '#fff500'

cells, labels, seen = [], [], set()
for ci, w_ in enumerate(last):
    x = 48 + ci * 42.4
    for d, n in w_:
        if d.month not in seen and (d.day <= 7 or ci == 0):
            seen.add(d.month); labels.append(f'<text x="{x:.1f}" y="112" class="m" font-size="14" fill="#9d9da5">{mon(d)}</text>')
        y = 128 + ((d.weekday() + 1) % 7) * 42.4
        bg, fg = shade(n)
        text_svg = f'<text x="{x+19:.1f}" y="{y+24:.1f}" class="m" font-size="{12 if n < 100 else 11}" font-weight="600" fill="{fg}" text-anchor="middle">{n}</text>' if n else ''
        cells.append(f'<g class="pop" style="animation-delay:{ci*.025:.3f}s"><rect x="{x:.1f}" y="{y:.1f}" width="38" height="38" rx="7" fill="{bg}"/>{text_svg}</g>')

six = sum(n for w_ in last for _, n in w_)
legend_colors = ['#17171c', '#ff6b35', '#ffa86a', '#ffb347', '#fff500']
legend = ''.join(f'<rect x="{1000 + k*22}" y="453" width="16" height="16" rx="4" fill="{c}"/>' for k, c in enumerate(legend_colors))
w('heatmap', HEAD.format(w=1200, h=490, a=f'{fmt(six)} contributions in the last 6 months, shown per day.', css='.pop{transform-box:fill-box;transform-origin:center;animation:pop .45s cubic-bezier(.34,1.56,.64,1) both}@keyframes pop{from{opacity:0;transform:scale(.4)}}') + DOTS + card(1200, 490) + f'''
<text x="48" y="72" class="s up" font-size="34" font-weight="800" letter-spacing="-1" fill="#ff6b35">{fmt(six)}<tspan fill="#f1f1ec" font-size="22" font-weight="600" letter-spacing="0" dx="10">contributions in the last 6 months</tspan></text>
{''.join(labels)}{''.join(cells)}
<text x="48" y="466" class="m" font-size="14" fill="#7f7f88">contributions per day</text>
<text x="990" y="466" class="m" font-size="14" fill="#7f7f88" text-anchor="end">less</text>{legend}<text x="1112" y="466" class="m" font-size="14" fill="#7f7f88">more</text>
</svg>''')

# months: last 12 months
keys = sorted(months)[-12:]
top = max(months[k] for k in keys) or 1
bars = []
for i, k in enumerate(keys):
    n = months[k]; h = max(3, 190 * n / top); x = 48 + i * 92.5; y = 300 - h
    hot = k == bk
    bar_fill = '#ff6b35' if hot else '#26262d'
    text_fill = '#ff6b35' if hot else '#d9d9d4'
    so_far = ''
    if k == (today.year, today.month):
        so_far = f'<text x="{x+45:.1f}" y="346" class="m" font-size="12" fill="#7f7f88" text-anchor="middle">so far</text>'
    bars.append(f'''<rect x="{x+12:.1f}" y="{y:.1f}" width="66" height="{h:.1f}" rx="6" fill="{bar_fill}" class="bar" style="animation-delay:{.1 + i*.06:.2f}s"/>
<text x="{x+45:.1f}" y="{y-10:.1f}" class="m up" font-size="14" font-weight="600" fill="{text_fill}" text-anchor="middle" style="animation-delay:{.5 + i*.06:.2f}s">{fmt(n)}</text>
<text x="{x+45:.1f}" y="326" class="m" font-size="14" fill="#9d9da5" text-anchor="middle">{dt.date(k[0], k[1], 1).strftime("%b")}</text>{so_far}''')

first = next(months[k] for k in keys if months[k])
w('months', HEAD.format(w=1200, h=370, a=f'Contributions per month over the last 12 months, from {first} to {fmt(full[bk])}.', css='.bar{transform-box:fill-box;transform-origin:bottom;animation:gr .9s cubic-bezier(.2,.8,.2,1) both}@keyframes gr{from{transform:scaleY(0)}}') + DOTS + card(1200, 370) + f'''
<text x="48" y="72" class="s up" font-size="34" font-weight="800" letter-spacing="-1" fill="#f1f1ec">From {first} to <tspan fill="#ff6b35">{fmt(full[bk])}</tspan> a month</text>
<line x1="48" y1="300.5" x2="1152" y2="300.5" stroke="#26262d"/>
{''.join(bars)}
</svg>''')

# followers (placeholder data - replace with real API if you have one)
grow = {
    'daily': [
        {'li_followers': 500, 'x_followers': 120},
    ]
}
def latest(k): return next(r[k] for r in reversed(grow['daily']))
for key, name, n, goal in [('li', 'LinkedIn', latest('li_followers'), 3500), ('x', 'X  @codexahmar', latest('x_followers'), 1000)]:
    pct = min(n / goal, 1)
    bw = max(28, 484 * pct)
    w(f'follow-{key}', HEAD.format(w=580, h=230, a=f'{n} followers on {name.strip()}, goal {goal:,} by the end of 2027. Follow.',
      css='.bar{transform-box:fill-box;transform-origin:left;animation:gr 1.2s cubic-bezier(.2,.8,.2,1) .4s both}@keyframes gr{from{transform:scaleX(0)}}') + DOTS + card(580, 230) + f'''
<text x="48" y="60" class="m up" font-size="14" font-weight="600" fill="#9d9da5" letter-spacing=".5">{name.upper()}</text>
<text x="46" y="128" class="s up" font-size="64" font-weight="800" letter-spacing="-2.4" fill="#f1f1ec" style="animation-delay:.1s">{fmt(n)}<tspan class="m" font-size="18" font-weight="400" letter-spacing="0" fill="#9d9da5" dx="14">followers</tspan></text>
<rect x="48" y="152" width="484" height="10" rx="5" fill="#1d1d23"/><rect x="48" y="152" width="{bw:.1f}" height="10" rx="5" fill="#ff6b35" class="bar"/>
<text x="48" y="194" class="m" font-size="14" fill="#7f7f88">{pct:.0%} of {goal:,} by the end of 2027</text>
<g class="up" style="animation-delay:.5s"><rect x="420" y="40" width="112" height="36" rx="10" fill="#ff6b35"/><text x="476" y="64" class="m" font-size="15" font-weight="700" fill="#0a0a0a" text-anchor="middle">follow →</text></g>
</svg>''')
print('✓ drawn', today, '| last year:', cal['totalContributions'], '| top month:', full[bk], '| followers:', latest('li_followers'), latest('x_followers'))
