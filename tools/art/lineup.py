#!/usr/bin/env python3
"""Render every asset in data/asset_sizes.json at true scale, next to the hero, one row per group.
Usage: python3 tools/art/lineup.py [data/asset_sizes.json] [docs/art/size_lineup.png]
Run from the repo root. Re-run whenever the table or the art changes."""
import json, sys, os, glob
from PIL import Image, ImageDraw, ImageFont

spec = sys.argv[1] if len(sys.argv) > 1 else 'data/asset_sizes.json'
out = sys.argv[2] if len(sys.argv) > 2 else 'docs/art/size_lineup.png'
S = json.load(open(spec)); PPM = S['scale']['px_per_m']; Z = 3; MAXW = 820  # game px per row before wrapping
FD = '/usr/share/fonts/truetype/dejavu/'
F = ImageFont.truetype(FD + 'DejaVuSans.ttf', 11); FB = ImageFont.truetype(FD + 'DejaVuSans-Bold.ttf', 12)
FT = ImageFont.truetype(FD + 'DejaVuSans-Bold.ttf', 20)

def load(path, frame=None, show=0):
    im = Image.open(path).convert('RGBA')
    if frame: im = im.crop((show*frame, 0, (show+1)*frame, frame))
    bb = im.getbbox()
    return im.crop(bb) if bb else im

def scaled(im, k):
    return im.resize((max(1, round(im.width*k)), max(1, round(im.height*k))), Image.BOX)

hero_row = next(a for a in S['assets'] if a['id'] == 'warden')
hero = load(hero_row['file'], hero_row.get('frame'))
hero = scaled(hero, round(hero_row['h_m']*PPM)/hero.height)
ghost = hero.copy(); px = ghost.load()
for y in range(ghost.height):
    for x in range(ghost.width):
        if px[x, y][3] > 40: px[x, y] = (230, 120, 200, 110)

items = []  # (group, label, sublabel, image)
for a in S['assets']:
    im = load(a['file'], a.get('frame'), a.get('show_frame', 0))
    tgt = max(a.get('min_px', 0), round(a[a['fit']+'_m']*PPM))
    g = scaled(im, tgt/(im.height if a['fit'] == 'h' else im.width))
    dim = f"{a[a['fit']+'_m']} m {'tall' if a['fit'] == 'h' else 'wide'}"
    items.append((a['group'], a['id'], dim, g))
for k in S.get('kits', []):
    for f in sorted(glob.glob(k['dir'] + '/*.png')):
        im = Image.open(f).convert('RGBA'); bb = im.getbbox(); im = im.crop(bb) if bb else im
        items.append((k['id'] + f" (kit, {k['src_px_per_m']} src px/m)", '', '', scaled(im, PPM/k['src_px_per_m'])))

# lay out rows: group by group, wrap at MAXW
rows = []; cur = None
for grp, lab, sub, g in items:
    kit = lab == ''
    gap = 4 if kit else 14
    if cur is None or cur['grp'] != grp or cur['x'] + max(g.width, 34) > MAXW:
        cur = {'grp': grp, 'x': hero.width + 24, 'items': [], 'h': 0, 'kit': kit}; rows.append(cur)
    slot = g.width if kit else max(g.width, 34)  # room for the label under small items
    cur['items'].append((cur['x'] + (slot - g.width)//2, lab, sub, g)); cur['x'] += slot + gap
    cur['h'] = max(cur['h'], g.height)

W = MAXW + 60
blocks = []
for r in rows:
    mh = max(r['h'], hero.height) + 8
    lab_h = 0 if r['kit'] else 52
    canvas_h = mh*Z + 30 + lab_h
    img = Image.new('RGB', (W*Z, canvas_h), (22, 24, 30)); d = ImageDraw.Draw(img)
    gy = 30 + mh*Z  # ground line in output px
    for m in range(0, 20):
        y = gy - m*PPM*Z
        if y < 30: break
        d.line([(34, y), (W*Z, y)], fill=(48, 52, 62)); d.text((4, y-7), f'{m} m', font=F, fill=(130, 140, 155))
    hy = gy - round(hero_row['h_m']*PPM)*Z
    for xx in range(34, W*Z, 12): d.line([(xx, hy), (xx+6, hy)], fill=(230, 120, 200), width=2)
    d.text((8, 6), r['grp'], font=FB, fill=(240, 200, 120))
    layer = Image.new('RGBA', (W, mh), (0, 0, 0, 0))
    layer.alpha_composite(ghost, (12, mh-ghost.height))
    for x, lab, sub, g in r['items']: layer.alpha_composite(g, (x, mh-g.height))
    img.paste(layer.resize((W*Z, mh*Z), Image.NEAREST), (0, 30), layer.resize((W*Z, mh*Z), Image.NEAREST))
    d.line([(34, gy), (W*Z, gy)], fill=(200, 200, 210), width=2)
    if not r['kit']:
        for i, (x, lab, sub, g) in enumerate(r['items']):
            cx = (x + g.width/2)*Z; y0 = gy + 6 + (i % 2)*0  # labels
            d.text((cx, y0), lab, font=FB, fill=(235, 235, 240), anchor='ma')
            d.text((cx, y0+16), sub, font=F, fill=(170, 180, 195), anchor='ma')
            d.text((cx, y0+30), f'{g.width}x{g.height} px', font=F, fill=(120, 200, 160), anchor='ma')
    blocks.append(img)

head = Image.new('RGB', (W*Z, 64), (22, 24, 30)); d = ImageDraw.Draw(head)
d.text((12, 8), 'Dark Deco: asset sizes at true scale', font=FT, fill=(240, 240, 245))
d.text((12, 38), f"{PPM} game px per metre ({S['scale']['reference']}). Pink: the hero's outline and height. "
       f"Source: {spec}. Regenerate with tools/art/lineup.py.", font=F, fill=(170, 180, 195))
H = 64 + sum(b.height + 6 for b in blocks)
sheet = Image.new('RGB', (W*Z, H), (14, 15, 20)); sheet.paste(head, (0, 0)); y = 64
for b in blocks: sheet.paste(b, (0, y)); y += b.height + 6
os.makedirs(os.path.dirname(out), exist_ok=True); sheet.save(out)
print(out, sheet.size, len(items), 'items')
