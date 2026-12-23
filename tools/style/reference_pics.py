"""The example drawings of the style guide's reference page (reference.py): small made-up places, drawn with the
classes of tokens.css, no game pictures. pics() -> {name: [panel]}; a panel is {svg, cap, ok, w}: the drawing, its
caption, right or wrong (or None for neither) and its width."""
import json, math, pathlib, random
TOK = json.loads((pathlib.Path(__file__).resolve().parents[2] / 'assets/style/tokens.json').read_text(encoding='utf-8'))
PAL = {k: v['value'] for k, v in TOK['palette'].items()}
HEIGHT = TOK['shading']['height']
THEME = {k: v['paper'] for k, v in TOK['themes'].items() if k != 'note'}
GROUND = ('#e3bd73', '#eac883')          # natural ground at the wall and further in: F-01, not in the tokens yet
def pct(name): return f'{PAL[name]} at {round(TOK["palette"][name]["opacity"] * 100)} %'
N, F = 'rm-s-wall_built', 'rm-f-floor_built'
def d(pts, close=False): return 'M' + 'L'.join(f'{x:g} {y:g}' for x, y in pts) + ('Z' if close else '')
def p(cls, dd, x=''): return f'<path class="{cls}" d="{dd}"{x}/>'
def line(cls, *pts, x=''): return p(cls, d(pts), x)
def area(cls, *pts, x=''): return p(cls, d(pts, True), x)
def rect(cls, x, y, w, h, e=''): return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}"{e}/>'
def text(cls, x, y, s, e=''): return f'<text class="{cls}" x="{x}" y="{y}"{e}>{s}</text>'
def use(n, x, y, w, h): return f'<use href="#rm-{n}" x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}"/>'
def smooth(pts, close=False, k=10):
    """Catmull-Rom through pts, as many short pieces."""
    n = len(pts); out = []
    g = (lambda i: pts[i % n]) if close else (lambda i: pts[min(max(i, 0), n - 1)])
    for i in range(n if close else n - 1):
        a, b, c, e = g(i - 1), g(i), g(i + 1), g(i + 2)
        for j in range(k):
            t = j / k
            out.append(tuple(round(.5 * (2 * b[m] + (c[m] - a[m]) * t + (2 * a[m] - 5 * b[m] + 4 * c[m] - e[m]) * t * t + (3 * b[m] - a[m] - 3 * c[m] + e[m]) * t ** 3), 1) for m in (0, 1)))
    return out + ([] if close else [pts[-1]])
def wob(pts, seed=1, close=False, amp=1.2, wmin=3, wmax=5):
    """The uneven natural wall: the token wobble (offset 1.2 px over 24 px, width 3 to 5 px over 60 px), as the maps have it."""
    r = random.Random(seed)
    if close: pts = pts + [pts[0]]
    tot = sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    def noise(wl):
        ws = [(r.uniform(.6, 1.6), r.uniform(0, 6.283)) for _ in range(4)]
        if close: ws = [(max(1, round(tot / wl * f)) * wl / tot, q) for f, q in ws]
        return lambda s: sum(math.sin(6.283185 * s / wl * f + q) for f, q in ws) / 2
    off, wid = noise(24), noise(60); D = []; acc = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        L = math.hypot(x1 - x0, y1 - y0); n = max(1, int(L / 3))
        D += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, acc + L * i / n) for i in range(n)]; acc += L
    if not close: D.append((*pts[-1], acc))
    A, B = [], []
    for i, (x, y, s) in enumerate(D):
        a = D[i - 1 if close else max(i - 1, 0)]; b = D[(i + 1) % len(D) if close else min(i + 1, len(D) - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        o = amp * off(s); h = (wmin + (wmax - wmin) * (min(1, max(-1, wid(s))) + 1) / 2) / 2
        A.append((round(x + nx * (o + h), 1), round(y + ny * (o + h), 1))); B.append((round(x + nx * (o - h), 1), round(y + ny * (o - h), 1)))
    return p('rm-f-ink', d(A, True) + d(B[::-1], True) if close else d(A + B[::-1], True), ' fill-rule="evenodd"')
def rgb(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]
def lum(c): return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
def tone(k, base=PAL['floor_built']):
    """The floor at step k (-1 lowest, 0 main floor, 1 highest), as compose.tone_colour has it: the low colour
    multiplied, but only so deep that floor stays `over_water` levels lighter than water; or white over it."""
    b, lo, mul = rgb(base), rgb(HEIGHT['low']), HEIGHT['opacity']
    if k > 0: c = [v + (255 - v) * HEIGHT['light_opacity'] * k for v in b]
    else:
        o = TOK['palette']['water_city']['opacity']; water = lum([p * (1 - o) + w * o for p, w in zip(rgb(PAL['paper']), rgb(PAL['water_city']))])
        deep = lum([v * (1 - mul + mul * l / 255) for v, l in zip(b, lo)]); reach = min(1, (lum(b) - water - HEIGHT['over_water']) / (lum(b) - deep)); q = -k; half = reach / 2
        if q > half: q = half + (q - half) * (reach - half) / (1 - half)
        c = [v * (1 - mul * q * (1 - l / 255)) for v, l in zip(b, lo)]; assert lum(c) > water
    return '#' + ''.join(f'{round(v):02x}' for v in c)
def tile(x, y, w, h, s=14):
    return f'<g class="rm-c-ink_deco" stroke-opacity=".28" fill="none">' + ''.join(f'<path d="M{x} {y + i * s}H{x + w}"/>' for i in range(1, math.ceil(h / s))) + ''.join(f'<path d="M{x + i * s + (j % 2) * s / 2:g} {y + j * s}v{min(s, h - j * s)}"/>' for j in range(math.ceil(h / s)) for i in range(int(w / s) + 1) if x + i * s + (j % 2) * s / 2 < x + w) + '</g>'
def pan(body, cap='', ok=None, w=280, h=150): return {'svg': f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{cap}"><rect class="rm-f-paper" width="{w}" height="{h}"/>{body}</svg>', 'cap': cap, 'ok': ok, 'w': w}

def pics():
    P = {}
    # walls
    cave = smooth([(0, 62), (40, 50), (78, 66), (112, 44), (150, 40), (190, 60), (232, 48), (280, 58)])
    P['walls'] = [pan(area(F, (0, 60), (110, 60), (110, 36), (280, 36), (280, 150), (0, 150)) + '<defs><clipPath id="wac"><path d="M0 60H110V36H280V150H0Z"/></clipPath></defs><g clip-path="url(#wac)">' + tile(0, 32, 280, 118) + '</g>' + line(N, (-4, 60), (110, 60), (110, 36), (284, 36)), 'Beside tile: straight, 3 px'),
                  pan(area('rm-f-floor_field', *cave, (280, 150), (0, 150)) + use('tuft', 60, 92, 24, 16) + use('tuft', 188, 104, 24, 16) + wob(cave, 4), 'Beside grass: uneven, 3 to 5 px')]
    fl = area(F, (40, 34), (150, 34), (150, 70), (240, 70), (240, 124), (40, 124))
    P['joins'] = [pan(fl + line(N, (40, 80), (40, 34), (150, 34), (150, 70), (240, 70), (240, 124), (40, 124), (40, 108)), 'Joined; open only where people walk through', True),
                  pan(fl + line(N, (40, 80), (40, 40)) + line(N, (48, 34), (150, 34), (150, 62)) + line(N, (158, 70), (240, 70), (240, 124), (112, 124)) + line(N, (92, 124), (40, 124), (40, 108)) + line(N, (100, 40), (100, 118)), 'Corners apart, a gap, and a wall across the way', False)]
    up = area(F, (0, 20), (280, 20), (280, 130), (0, 130))
    P['ledge'] = [pan(up + line(N, (-4, 20), (284, 20)) + line(N, (-4, 130), (284, 130)) + line(N, (0, 78), (120, 78), (120, 50), (280, 50)), 'A drop people cannot walk up has a line', True),
                  pan(up + line(N, (-4, 20), (284, 20)) + line(N, (-4, 130), (284, 130)) + line(N, (30, 100), (250, 100)) + rect(N, 60, 48, 46, 14) + ''.join(rect(N, x, 58, 6, 6) for x in (160, 190, 220)), 'Lines round a kerb, a counter and posts', False)]
    cl = smooth([(0, 70), (60, 58), (120, 74), (180, 60), (280, 66)])
    P['ticks'] = [pan(area('rm-f-floor_field', (0, 0), (280, 0), *cl[::-1]) + wob(cl, 7), 'The line alone is enough'),
                  pan(area('rm-f-floor_field', (0, 0), (280, 0), (280, 64), (0, 64)) + ''.join(use('cliff-edge', x, 64, 32, 14) for x in range(0, 280, 32)) + wob([(0, 64), (280, 64)], 9), 'Optional ticks, on the low side')]
    jag = [(20, 40), (70, 40), (70, 34), (82, 34), (82, 40), (128, 40), (128, 47), (138, 47), (138, 40), (190, 40), (190, 36), (197, 36), (197, 40), (260, 40)]
    P['nooks'] = [pan(area(F, (20, 40), (260, 40), (260, 122), (20, 122)) + line(N, (20, 122), (20, 40), (260, 40), (260, 122)), 'Long and straight', True), pan(area(F, *jag, (260, 122), (20, 122)) + line(N, (20, 122), *jag, (260, 122)), 'Every nook and bump kept', False)]
    # floor
    ed = smooth([(150, 20), (142, 50), (156, 80), (146, 110), (152, 130)])
    P['floors'] = [pan(area('rm-f-floor_field', *ed, (280, 130), (280, 20)) + area(F, *ed, (0, 130), (0, 20)) + tile(0, 20, 141, 110) + use('tuft', 190, 50, 24, 16) + use('tuft', 236, 92, 24, 16) + line(N, (-4, 20), (150, 20)) + line(N, (-4, 130), (152, 130)) + wob([(150, 20), (210, 24), (284, 18)], 3) + wob([(152, 130), (220, 126), (284, 132)], 5), 'A paved yard (left) and natural ground (right) on one map')]
    dash = ' style="stroke-dasharray:4 6;stroke-opacity:.8"'
    P['bridge'] = [pan(rect(F, 104, 0, 72, 150) + rect(F, 0, 50, 280, 50) + line(N, (104, -4), (104, 50)) + line(N, (176, -4), (176, 50)) + line(N, (104, 100), (104, 154)) + line(N, (176, 100), (176, 154)) + line(N, (104, 53), (104, 97), x=dash) + line(N, (176, 53), (176, 97), x=dash) + line(N, (-4, 50), (284, 50)) + line(N, (-4, 100), (284, 100)), 'The bridge is solid; the way below runs on, dashed')]
    hall = rect(F, 0, 40, 280, 70) + line(N, (-4, 40), (284, 40)) + line(N, (-4, 110), (284, 110))
    P['stairs'] = [pan(hall, 'Stairs are plain floor', True), pan(hall + ''.join(line('rm-s-step', (x, 42), (x, 108)) for x in range(110, 176, 9)), 'Treads', False)]
    # height
    def lev(ks): return ''.join(rect('', 10 + i * 87, 24, 87, 102, f' style="fill:{tone(k)}"') for i, k in enumerate(ks))
    P['tone'] = [pan(lev((-1, 0, 1)) + line(N, (10, 24), (270, 24), (270, 126), (10, 126), (10, 24)) + line(N, (97, 24), (97, 126)) + line(N, (184, 24), (184, 126)) + ''.join(text('rm-t-region', x, 82, s, ' text-anchor="middle" style="font-size:20px;fill:var(--label)"') for x, s in ((53, 'lower'), (140, 'main'), (227, 'higher'))), 'Lowest, main and highest floor (the strongest the tone gets)')]
    def ramp(n, base): return ''.join(rect('', round(10 + i * 260 / n, 1), 30, round(260 / n + .4, 1), 90, f' style="fill:{tone(-1 + 2 * i / (n - 1), base)}"') for i in range(n))
    P['steps5'] = [pan(ramp(5, PAL['floor_built']) + line(N, (6, 30), (274, 30)) + line(N, (6, 120), (274, 120)), 'A long ramp, low to high: five shades')]
    P['steps12'] = [pan(ramp(12, PAL['floor_field']) + wob([(6, 30), (274, 30)], 11) + wob([(6, 120), (274, 120)], 12), 'A long slope, low to high: reads as smooth (without the faint light and shadow)')]
    # rooms
    st = rect(F, 0, 96, 280, 54); rm = rect(F, 60, 24, 160, 72); dt = 'rm-s-detail'
    P['room'] = [pan(st + rm + line(N, (-4, 96), (124, 96)) + line(N, (156, 96), (284, 96)) + line(dt, (124, 93), (60, 93), (60, 24), (220, 24), (220, 93), (156, 93)), 'Thin outline, open at the door', True),
                 pan(st + rm + line(N, (-4, 96), (60, 96)) + line(N, (220, 96), (284, 96)) + rect(N, 60, 24, 160, 72) + use('door', 128, 91, 24, 10), 'Thick outline, a door symbol', False)]
    P['stacked'] = [pan(rect(F, 40, 24, 130, 80) + rect(F, 110, 56, 130, 74) + line(dt, (90, 104), (40, 104), (40, 24), (170, 24), (170, 104), (114, 104)) + line(dt, (240, 84), (240, 56), (110, 56), (110, 130), (240, 130), (240, 108)), 'Two rooms, one above the other: both outlines whole')]
    def dw(a, b): return rect(F, 0, 20, 128, 110) + rect(F, 152, 20, 128, 110) + rect(F, 128, a, 24, b - a) + line(N, (-4, 20), (128, 20), (128, a), (152, a), (152, 20), (284, 20)) + line(N, (-4, 130), (128, 130), (128, b), (152, b), (152, 130), (284, 130))
    P['doorway'] = [pan(dw(62, 86), 'As narrow as it is', True), pan(rect(F, 0, 20, 280, 110) + line(N, (-4, 20), (284, 20)) + line(N, (-4, 130), (284, 130)), 'As wide as the corridor', False)]
    # water
    P['water'] = [pan(rect('rm-f-water', 0, 0, 280, 150), 'Sea, lake, river: ' + pct('water'), h=90), pan(rect('rm-f-pond', 0, 0, 280, 150), 'Pond, spring: ' + pct('pond'), h=90), pan(rect('rm-f-water_city', 0, 0, 280, 150), 'In a city: ' + pct('water_city'), h=90)]
    po = smooth([(90, 76), (112, 48), (150, 44), (186, 58), (194, 88), (164, 110), (120, 106)], True)
    coast = smooth([(0, 78), (50, 88), (96, 70), (150, 84), (210, 68), (280, 80)])
    P['pond'] = [pan(rect('rm-f-floor_field', 0, 0, 280, 150) + area('rm-f-paper', *po) + area('rm-f-pond', *po) + area('rm-s-water_edge', *po), 'A pond inside the floor: thin edge'),
                 pan(rect('rm-f-water', 0, 0, 280, 150) + area('rm-f-floor_field', *coast, (280, 150), (0, 150)) + wob(coast, 8), 'Sea: only the shore has a line')]
    P['sea'] = [pan(f'<defs><linearGradient id="seag" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#fff"/></linearGradient><mask id="seam" maskUnits="userSpaceOnUse" x="0" y="0" width="280" height="150"><rect y="10" width="280" height="64" fill="url(#seag)"/><rect y="74" width="280" height="76" fill="#fff"/></mask></defs>' + rect('rm-f-water', 0, 0, 280, 150, ' mask="url(#seam)"') + area('rm-f-floor_field', *[(x, y + 36) for x, y in coast], (280, 150), (0, 150)) + wob([(x, y + 36) for x, y in coast], 8), 'The sea fades into the paper')]
    # landmarks
    def tw(c): return f'<g transform="translate(140 75)"><circle class="{c}" r="44"/><circle class="{c}" r="26"/><path class="rm-s-building" d="M-44 0H-26M26 0H44M0-44V-26M0 26V44"/></g>'
    fb = rect(F, 0, 0, 280, 150)
    P['landmark'] = [pan(fb + tw('rm-s-building'), 'Outline: the game map does not fill it'), pan(fb + tw('rm-f-building rm-s-building'), 'Gold: the game map fills it')]
    P['flat'] = [pan(fb + f'<g class="rm-f-building rm-s-building"><path d="M80 34H200V116H80Z"/></g>' + line('rm-s-building', (80, 34), (110, 62), (170, 62), (200, 34)) + line('rm-s-building', (80, 116), (110, 88), (170, 88), (200, 116)) + line('rm-s-building', (110, 62), (110, 88)) + line('rm-s-building', (170, 62), (170, 88)), 'Plain lines, flat fill', True),
                 pan(fb + '<defs><linearGradient id="flg" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#f6dc93"/><stop offset="1" stop-color="#8d6a1c"/></linearGradient></defs><path d="M80 34H200V116H80Z" fill="url(#flg)"/>' + ''.join(line(dt, (x, 116), (x + 24, 88)) for x in range(84, 178, 8)) + rect('rm-s-building', 80, 34, 120, 82), 'Shading and hatching', False)]
    tr = smooth([(0, 104), (60, 84), (120, 92), (180, 56), (280, 44)])
    def par(o):
        out = []
        for i, (x, y) in enumerate(tr):
            a, b = tr[max(i - 1, 0)], tr[min(i + 1, len(tr) - 1)]; L = math.dist(a, b) or 1
            out.append((round(x - (b[1] - a[1]) / L * o, 1), round(y + (b[0] - a[0]) / L * o, 1)))
        return out
    g = rect('rm-f-floor_field', 0, 0, 280, 150)
    P['road'] = [pan(g + area(F, *par(9), *par(-9)[::-1]), 'A road: a light band, no outline', True), pan(g + line('rm-s-trail', *par(4)) + line('rm-s-trail', *par(-4)), 'Two dashed lines: that would be a covered way', False)]
    x, b = 14, ''
    for n, w, h in (('tree', 44, 52), ('conifer', 32, 56), ('palm', 48, 52), ('canopy', 60, 56), ('tuft', 24, 16), ('rock', 28, 20), ('hill', 36, 34), ('hut', 32, 28), ('tower', 30, 34), ('building', 40, 28), ('bridge', 40, 24), ('dune', 48, 20), ('waterfall', 24, 40), ('crystal', 20, 32)): b += use(n, x, 78 - h, w, h); x += w + 12
    P['symbols'] = [pan(b, 'Tree, conifer, palm, jungle tree, tuft, rock, hill, hut, tower, building, bridge, dune, waterfall, crystal', w=x + 2, h=92)]
    def trees(q): return rect('rm-f-floor_field', 0, 0, 280, 150) + ''.join(use('tree', x - 22 * s, y - 50 * s, 44 * s, 52 * s) for x, y, s in q)
    P['trees'] = [pan(trees([(54, 66, 1), (92, 82, .92), (64, 112, 1.08), (108, 122, .96), (140, 98, 1.04)]), 'A group, where the game map has one', True), pan(trees([(x, y, 1) for y in (62, 136) for x in (34, 104, 174, 244)]), 'Spread evenly over the land', False)]
    P['hills'] = [pan(use('mountain', 20, 26, 120, 80) + use('hill', 160, 60, 36, 34) + use('hill', 196, 72, 36, 34) + use('hill', 226, 58, 36, 34), 'A mountain range and three hills')]
    # exits
    P['way'] = [pan(rect(F, 0, 0, 120, 150) + '<defs><linearGradient id="wayg" x1="0" x2="1" y1="0" y2="0"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="waym" maskUnits="userSpaceOnUse" x="0" y="0" width="280" height="150"><rect x="110" width="76" height="150" fill="#fff"/><rect x="186" width="64" height="150" fill="url(#wayg)"/></mask></defs><g mask="url(#waym)">' + rect(F, 120, 52, 130, 46, ' opacity=".45"') + line(dt, (121, 52), (250, 52)) + line(dt, (121, 98), (250, 98)) + '</g>' + line(N, (120, -4), (120, 52)) + line(N, (120, 98), (120, 154)), 'The wall is open, the way on is faint and fades')]
    c1, c2 = smooth([(96, -4), (90, 40), (100, 80), (92, 154)]), smooth([(188, -4), (196, 50), (186, 100), (194, 154)])
    COV = area('rm-f-floor_field', (0, 0), *c1, (0, 150)) + area('rm-f-floor_field', *c2, (280, 150), (280, 0)) + rect('rm-f-paper', 88, 56, 108, 34)
    RIM = wob([q for q in c1 if q[1] <= 56], 21) + wob([q for q in c1 if q[1] >= 90], 22) + wob([q for q in c2 if q[1] <= 56], 23) + wob([q for q in c2 if q[1] >= 90], 24)
    P['covered'] = [pan(COV + line('rm-s-trail', (94, 56), (192, 56)) + line('rm-s-trail', (96, 90), (190, 90)) + RIM, 'A tunnel between two open places: dashed sides, open mouths', True), pan(COV + line(dt, (94, 56), (192, 56)) + line(dt, (96, 90), (190, 90)) + RIM, 'Thin solid sides', False)]
    P['oneway'] = [pan(hall + '<path class="rm-s-decoration rm-c-one_way" d="M140 46V104"/><path class="rm-f-one_way" d="M146 68V82L158 75Z"/>', 'From left to right only')]
    def ex(cls, s, st=''): return text(cls, 140, 90, s, f' text-anchor="middle"{st}')
    P['exits'] = [pan(ex('rm-t-exit', 'Old Moor', f' style="fill:{PAL["label_exit_field"]}"'), 'To a World or Dungeon zone: 42 px'), pan(ex('rm-t-exit_city', 'Riverton'), 'To another City: 48 px'), pan(ex('rm-t-exit', 'Residential Area', f' style="fill:{PAL["label_residential"]};font-size:36px"'), 'Residential Area (shown a little smaller)')]
    # labels
    g = ''.join(line('rm-s-grid', (0, y), (280, y)) for y in (11, 139)) + line('rm-s-grid', (76, 0), (76, 150)) + line('rm-s-grid', (204, 0), (204, 150))
    P['grid'] = [pan(g + text('rm-t-building', 140, 86, 'Old Mill', ' text-anchor="middle"'), 'Between two lines', True), pan(g + text('rm-t-building', 140, 24, 'Old Mill', ' text-anchor="middle"'), 'On a line', False)]
    rows = [('rm-t-exit', 'North Road', 'exit, 42 px', 46), ('rm-t-area', 'Market Square', 'place, 34 px', 92), ('rm-t-building', 'Old Mill', 'building, 34 px', 134), ('rm-t-region', 'Windy Hills', 'region, 30 px', 174), ('rm-t-water', 'Mill Pond', 'water, 30 px', 212), ('rm-t-door', 'West Door', 'door, 28 px', 248)]
    P['sizes'] = [pan(''.join(text(c, 20, y, s) + text('', 540, y, n, ' text-anchor="end" style="font:20px var(--sans);fill:var(--label)"') for c, s, n, y in rows), 'The kinds of label, one under the other', w=560, h=266)]
    sh = rect(F, 0, 96, 280, 54) + rect(F, 100, 34, 90, 62) + line(N, (-4, 96), (150, 96)) + line(N, (172, 96), (284, 96)) + line(dt, (150, 94), (100, 94), (100, 34), (190, 34), (190, 94), (172, 94))
    P['leader'] = [pan(sh + text('rm-t-building', 8, 40, 'Bakery', ' style="font-size:26px"') + line('rm-s-leader', (84, 34), (90, 34), (130, 62)) + '<circle class="rm-f-label" cx="130" cy="62" r="2.6"/>', 'Ends on the floor of the room', True), pan(sh + text('rm-t-building', 8, 40, 'Bakery', ' style="font-size:26px"') + line('rm-s-leader', (84, 34), (96, 38), (97, 91)), 'Runs along the wall and ends outside', False)]
    # planned, arena
    P['papers'] = [{'svg': '<svg viewBox="0 0 560 92" role="img" aria-label="The papers">' + ''.join(f'<rect x="{i * 112}" width="112" height="92" fill="{c}"/>' + line('rm-s-wall', (i * 112 + 22, 34), (i * 112 + 90, 34)) + f'<text x="{i * 112 + 56}" y="72" text-anchor="middle" style="font:600 18px var(--serif);fill:var(--ink)">{s}</text>' for i, (c, s) in enumerate(((PAL['paper'], 'usual'), *((THEME[k], n) for k, n in (('shadowreign', '[S]'), ('abyssea', 'Abyssea'), ('dynamis', 'Dynamis'), ('escha', 'Escha')))))) + '</svg>', 'cap': 'The usual paper and the four planned ones', 'ok': None, 'w': 560}]
    bl = smooth([(40, 76), (76, 32), (140, 26), (206, 34), (242, 78), (200, 122), (140, 128), (74, 116)], True)
    P['ground'] = [pan(area('rm-f-floor_field', *bl) + wob(bl, 31, True), 'As the maps are now'), pan('<defs><clipPath id="glc"><path d="' + d(bl, True) + '"/></clipPath><filter id="glf" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="9"/></filter></defs>' + f'<path d="{d(bl, True)}" fill="{GROUND[1]}"/><g clip-path="url(#glc)"><path d="{d(bl, True)}" style="fill:none;stroke:{GROUND[0]};stroke-width:34" filter="url(#glf)"/></g>' + wob(bl, 31, True), 'As it is to be: darker than the paper, darkest at the wall')]
    ar = [(140 + 100 * math.cos(math.pi * (i + .5) / 6), 75 + 60 * math.sin(math.pi * (i + .5) / 6)) for i in range(12)]; ar = [(round(x, 1), round(y, 1)) for x, y in ar]
    P['arena'] = [pan(area(F, *ar) + area(N, *ar) + f'<circle class="rm-s-building" cx="140" cy="75" r="16"/>', 'An arena without an exit: the rim is closed')]
    # anatomy
    sea = smooth([(0, 250), (60, 236), (130, 252), (200, 238), (260, 262)])
    shore = smooth([(480, 262), (530, 256), (584, 266), (644, 258)])
    mk = lambda n, x, y: f'<g transform="translate({x} {y})"><circle r="11" fill="#17130f"/><text y="5" text-anchor="middle" style="font:600 14px var(--sans);fill:#f0e5d0">{n}</text></g>'
    P['anatomy'] = [pan('<defs><filter id="ang" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="15"/></filter><mask id="anm" maskUnits="userSpaceOnUse" x="0" y="0" width="640" height="340"><rect x="-90" y="190" width="820" height="104" fill="#fff" filter="url(#ang)"/></mask><linearGradient id="anx" x1="0" x2="1" y1="0" y2="0"><stop stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="anw" maskUnits="userSpaceOnUse" x="0" y="0" width="640" height="340"><rect x="470" width="30" height="340" fill="#fff"/><rect x="500" width="50" height="340" fill="url(#anx)"/></mask></defs>'
        + area('rm-f-water', (0, 200), (478, 200), *shore, (640, 340), (0, 340), x= ' mask="url(#anm)"')
        + wob(shore, 43)
        + area('rm-f-floor_field', (0, 120), *sea, (260, 120)) + area(F, (260, 60), (480, 60), (480, 262), (260, 262)) + rect('', 380, 60, 100, 60, f' style="fill:{tone(.5)}"') + rect(F, 300, 24, 70, 36)
        + '<g mask="url(#anw)">' + rect(F, 480, 180, 70, 44, ' opacity=".45"') + line(dt, (481, 180), (550, 180)) + line(dt, (481, 224), (550, 224)) + '</g>'
        + wob(smooth([(0, 122), (60, 112), (130, 124), (190, 114), (260, 122)]), 41) + wob(sea, 42)
        + line(N, (260, 120), (260, 60), (326, 60)) + line(N, (346, 60), (480, 60), (480, 180)) + line(N, (480, 224), (480, 262), (260, 262)) + line(N, (380, 60), (380, 120), (440, 120))
        + line(dt, (326, 58), (300, 58), (300, 24), (370, 24), (370, 58), (346, 58))
        + use('tree', 60, 134, 44, 52) + use('tree', 98, 146, 44, 52) + use('tuft', 176, 180, 24, 16)
        + '<circle class="rm-f-building rm-s-building" cx="330" cy="180" r="24"/><circle class="rm-s-building" cx="330" cy="180" r="11"/>'
        + text('rm-t-building', 160, 52, 'Bakery', ' style="font-size:28px"') + line('rm-s-leader', (244, 44), (320, 40)) + '<circle class="rm-f-label" cx="320" cy="40" r="2.6"/>'
        + text('rm-t-exit', 562, 160, 'Old Moor', f' style="font-size:34px;fill:{PAL["label_exit_field"]}" text-anchor="middle"') + line('rm-s-leader', (552, 202), (586, 202)) + '<path class="rm-f-label" d="M594 202L585 197V207Z"/>'
        + mk(1, 354, 40) + mk(2, 270, 28) + mk(3, 410, 134) + mk(4, 370, 180) + mk(5, 500, 202) + mk(6, 226, 134) + mk(7, 288, 246), 'A made-up place. 1 room, 2 leader, 3 ledge, 4 landmark, 5 exit, 6 natural wall, 7 built wall', w=640, h=340)]
    return P
if __name__ == '__main__': print({k: sum(len(q['svg']) for q in v) for k, v in pics().items()})
