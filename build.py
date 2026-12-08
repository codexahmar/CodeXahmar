# Embed fonts into SVGs for GitHub display
import base64, glob, io, os, re, sys

try:
    from fontTools import subset
    from fontTools.ttLib import TTFont
    HAS_FONTS = True
except ImportError:
    HAS_FONTS = False
    print('⚠ Note: fonttools not available. Fonts won\'t be embedded. Install with: pip install fonttools brotli')

MEDIA = 'fonts'  # fonts directory
FONTS = {'SG': 'SchibstedGrotesk.woff2', 'JB': 'JetBrainsMono.woff2'}
os.makedirs('img', exist_ok=True)

def face(name, text):
    f = TTFont(os.path.join(MEDIA, FONTS[name]))
    s = subset.Subsetter(subset.Options(flavor='woff2', layout_features=['kern']))
    s.populate(text=text); s.subset(f)
    b = io.BytesIO(); f.flavor = 'woff2'; f.save(b)
    return "@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:100 900}" % (name, base64.b64encode(b.getvalue()).decode())

for src in sorted(glob.glob('src/*.svg')):
    svg = open(src).read()
    text = ''.join(re.findall(r'>([^<>]+)<', re.sub(r'<style>.*?</style>', '', svg, flags=re.S))) + ' '
    used = [n for n in FONTS if f"'{n}'" in svg]
    if HAS_FONTS and used:
        svg = svg.replace('/*FONTS*/', ''.join(face(n, text) for n in used))
    out = 'img/' + os.path.basename(src)
    open(out, 'w').write(svg)
    print(f'✓ Generated {out}: {round(len(svg) / 1024)} KB')
