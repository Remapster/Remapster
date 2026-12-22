"""Scan the hand-drawn 2048 px maps for ornaments: OCR labels, compass, title banner, edges, palette.

Run from the repo root (needs tesseract on PATH, numpy and Pillow):

    python3 -I tools/ornaments/scan_art.py <Windower>/res/zones.lua > scan.json

Output: one record per map with the edge style, parchment colour, compass and banner positions
(template match against 151_1), and the OCR'd labels with box, ink colour and a guessed kind.
OCR misses decorative fonts (sea names in spaced capitals, handwriting) and some italic text, so read
the counts as lower bounds. docs/ornaments/survey.md quotes the summary this script prints to stderr.
"""
import csv
import difflib
import io
import json
import os
import re
import subprocess
import sys
from collections import Counter
from multiprocessing import Pool

import numpy as np
from PIL import Image

MAPS = 'addons/remapster/img/maps'
GRID_MIN, GRID_MAX = 70, 1978          # inside the lettered border (margin 66 px at 2048)
TEMPLATE_MAP = '151_1'
# Template boxes in 151_1 at 2048 px: (x, y, w, h). Matched at 1/4 scale.
TEMPLATES = {
    'compass': (1526, 1540, 400, 400),
    'banner_curl': (530, 262, 150, 140),     # left scroll end of the title ribbon
}
FLOOR_DIAMOND = (1552, 342, 86, 40)      # dark (current) diamond of the floor stack, matched at 1/2 scale
KEYWORDS = {
    'password': r'\bpassword', 'lever': r'\blever', 'door': r'\bdoor\b', 'gate': r'\bgate\b',
    'wall': r'\bwall\b', 'elevator': r'\b(elevator|lift)s?\b', 'ramp_stairs': r'\b(ramp|stairs?)\b',
    'floor_ref': r'\((\w+ )?floor\)|\bfloor\)', 'map_ref': r'\(map #\d+\)', 'exit_note': r'\(exit\)',
    'nation': r'\b(kingdom|republic|federation|empire) of\b', 'outpost': r'\boutpost\b',
    'residential': r'\bresidential area\b', 'notes': r'\bnotes?\b', 'sea_route': r'\broute to\b',
    'tower': r'\btower\b', 'river_lake_sea': r'\b(river|lake|creek|brook|sea|bay|straits?|spring|falls|pond)\b',
    'bridge': r'\bbridge\b', 'mountain': r'\b(mount|mountains?|hill|ridge|pinnacle|peak|tor)\b',
}


def load_zone_names(path):
    text = open(path, encoding='utf-8', errors='replace').read()
    names = {}
    for m in re.finditer(r'\[(\d+)\] = \{id=\d+,en="([^"]*)"', text):
        names[int(m.group(1))] = m.group(2)
    return names


def gray_small(path, factor):
    im = Image.open(path).convert('L')
    return np.asarray(im.resize((im.width // factor, im.height // factor), Image.BILINEAR), dtype=np.float64)


def ncc_peak(img, tpl):
    """Normalised cross-correlation of tpl over img via FFT. Returns (score, x, y) of the best match."""
    th, tw = tpl.shape
    t = tpl - tpl.mean()
    tn = np.sqrt((t * t).sum())
    H, W = img.shape
    F = np.fft.rfft2(img)
    T = np.fft.rfft2(t, s=img.shape)
    corr = np.fft.irfft2(F * np.conj(T), s=img.shape)[:H - th + 1, :W - tw + 1]
    ii = np.pad(img.cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    ii2 = np.pad((img * img).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    def box(a):
        return a[th:, tw:] - a[:-th, tw:] - a[th:, :-tw] + a[:-th, :-tw]
    n = th * tw
    s, s2 = box(ii), box(ii2)
    var = np.maximum(s2 - s * s / n, 1e-6)
    score = corr / (tn * np.sqrt(var))
    y, x = np.unravel_index(np.argmax(score), score.shape)
    return float(score[y, x]), int(x), int(y)


def ocr_words(path):
    im = Image.open(path).convert('L')
    arr = np.asarray(im, dtype=np.float64)
    arr = np.clip((arr - 51) * 255.0 / (191 - 51), 0, 255).astype(np.uint8)   # same as magick -level 20%,75%
    buf = io.BytesIO()
    Image.fromarray(arr).save(buf, format='PNG')
    out = subprocess.run(['tesseract', 'stdin', 'stdout', '--psm', '11', 'tsv'], input=buf.getvalue(),
                         capture_output=True, check=True).stdout.decode('utf-8', 'replace')
    words = []
    for row in csv.DictReader(io.StringIO(out), delimiter='\t', quoting=csv.QUOTE_NONE):
        text = (row.get('text') or '').strip()
        if not text or float(row['conf']) < 60:
            continue
        x, y, w, h = (int(row[k]) for k in ('left', 'top', 'width', 'height'))
        if x < GRID_MIN or y < GRID_MIN or x + w > GRID_MAX or y + h > GRID_MAX:
            continue
        if not re.search(r'[A-Za-z]{2}|#\d', text) or h < 14 or h > 90:
            continue
        words.append({'t': text, 'x': x, 'y': y, 'w': w, 'h': h})
    return words


def group_labels(words):
    """Union words into labels: same line and close, or stacked lines that overlap horizontally."""
    parent = list(range(len(words)))
    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i, a in enumerate(words):
        for j in range(i + 1, len(words)):
            b = words[j]
            h = max(a['h'], b['h'])
            same_line = abs((a['y'] + a['h'] / 2) - (b['y'] + b['h'] / 2)) < 0.5 * h
            xgap = max(a['x'], b['x']) - min(a['x'] + a['w'], b['x'] + b['w'])
            ygap = max(a['y'], b['y']) - min(a['y'] + a['h'], b['y'] + b['h'])
            caps_a, caps_b = a['t'].isupper(), b['t'].isupper()
            if (same_line and xgap < 1.0 * h) or (0 <= ygap < 0.9 * h and xgap < 0.5 * h and caps_a == caps_b):
                parent[find(i)] = find(j)
    groups = {}
    for i, w in enumerate(words):
        groups.setdefault(find(i), []).append(w)
    labels = []
    for ws in groups.values():
        ws.sort(key=lambda w: w['y'] + w['h'] / 2)
        lines = []
        for w in ws:
            if lines and abs((w['y'] + w['h'] / 2) - lines[-1][0]) < 0.5 * w['h']:
                lines[-1][1].append(w)
            else:
                lines.append([w['y'] + w['h'] / 2, [w]])
        ws = [w for _, line in lines for w in sorted(line, key=lambda w: w['x'])]
        x0 = min(w['x'] for w in ws); y0 = min(w['y'] for w in ws)
        x1 = max(w['x'] + w['w'] for w in ws); y1 = max(w['y'] + w['h'] for w in ws)
        labels.append({'text': ' '.join(w['t'] for w in ws), 'box': [x0, y0, x1 - x0, y1 - y0],
                       'h': int(np.median([w['h'] for w in ws]))})
    return labels


def ink_colour(rgb, box):
    x, y, w, h = box
    patch = rgb[y:y + h, x:x + w].reshape(-1, 3).astype(np.float64)
    lum = patch @ np.array([0.299, 0.587, 0.114])
    ink = patch[lum <= np.percentile(lum, 15)]
    r, g, b = ink.mean(0)
    l = 0.299 * r + 0.587 * g + 0.114 * b
    if r - g > 60:
        cls = 'red'
    elif b - r > 0:
        cls = 'blue'
    elif l > 110:
        cls = 'light'      # the pale grey-brown used for regions, terrain, doors, outposts
    else:
        cls = 'dark'
    return [int(r), int(g), int(b)], cls


def classify(label, zone_names_norm):
    t = label['text']
    low = t.lower()
    letters = re.sub(r'[^A-Za-z]', '', t)
    kinds = [k for k, rx in KEYWORDS.items() if re.search(rx, low)]
    core = re.sub(r'\(.*?\)', '', t).strip()
    core_norm = re.sub(r'[^a-z\[\]]', '', core.lower())
    best = difflib.get_close_matches(core_norm, zone_names_norm, n=1, cutoff=0.86) if core_norm else []
    if re.match(r'^(map|floor) #\d+', low) or re.match(r'^map #\d+ ?- ', low):
        kind = 'banner_subtitle'
    elif len(letters) >= 4 and letters.isupper():
        kind = 'banner_title'
    elif best:
        kind = 'zone_name'
    elif 'password' in kinds or 'lever' in kinds:
        kind = 'callout_mechanism'
    elif {'door', 'gate', 'wall'} & set(kinds):
        kind = 'door'
    elif 'elevator' in kinds or 'ramp_stairs' in kinds:
        kind = 'floor_link'
    elif 'nation' in kinds:
        kind = 'nation_header'
    else:
        kind = 'place'
    return kind, kinds, (best[0] if best else None)


TPL = {}


def init(templates):
    TPL.update(templates)


def scan_one(args):
    name, zone_names_norm = args
    path = os.path.join(MAPS, name + '.png')
    rgba = np.asarray(Image.open(path).convert('RGBA'))
    if rgba.shape[1] < 2048:
        return None
    rgb = rgba[:, :, :3]
    small = gray_small(path, 4)
    half = gray_small(path, 2)
    rec = {'map': name}
    # Torn (burnt) edges leave transparent or black pixels a few px in from the corners.
    c = np.concatenate([rgba[:24, :24], rgba[:24, -24:], rgba[-24:, :24], rgba[-24:, -24:]]).reshape(-1, 4)
    dark = c[:, 3] < 128
    rec['edge'] = 'torn' if dark.mean() > 0.2 else 'clean'
    centre = rgb[300:1750:7, 300:1750:7].reshape(-1, 3)
    rec['parchment_rgb'] = [int(v) for v in np.median(centre, 0)]
    for key, tpl in TPL.items():
        img = half if key == 'floor_diamond' else small
        f = 2 if key == 'floor_diamond' else 4
        score, x, y = ncc_peak(img, tpl)
        rec[key] = {'score': round(score, 3), 'x': x * f, 'y': y * f}
    labels = group_labels(ocr_words(path))
    for lb in labels:
        lb['rgb'], lb['colour'] = ink_colour(rgb, lb['box'])
        lb['kind'], lb['keywords'], lb['zone'] = classify(lb, zone_names_norm)
    rec['labels'] = labels
    return rec


def main():
    zone_names = load_zone_names(sys.argv[1])
    norm = sorted({re.sub(r'[^a-z\[\]]', '', n.lower()) for n in zone_names.values() if n})
    ref = os.path.join(MAPS, TEMPLATE_MAP + '.png')
    small, half = gray_small(ref, 4), gray_small(ref, 2)
    templates = {k: small[y // 4:(y + h) // 4, x // 4:(x + w) // 4] for k, (x, y, w, h) in TEMPLATES.items()}
    x, y, w, h = FLOOR_DIAMOND
    templates['floor_diamond'] = half[y // 2:(y + h) // 2, x // 2:(x + w) // 2]
    names = sorted(f[:-4] for f in os.listdir(MAPS)
                   if f.endswith('.png') and f[0].isdigit() and '_OLD' not in f)
    with Pool(os.cpu_count(), initializer=init, initargs=(templates,)) as pool:
        recs = [r for r in pool.map(scan_one, [(n, norm) for n in names]) if r]
    json.dump(recs, sys.stdout, indent=1)
    summarise(recs)


def summarise(recs):
    out = sys.stderr
    print(f'maps scanned: {len(recs)}', file=out)
    print('edges:', dict(Counter(r['edge'] for r in recs)), file=out)
    for key, thr in (('compass', 0.6), ('banner_curl', 0.6), ('floor_diamond', 0.85)):
        print(f'{key} (score >= {thr}):', sum(r[key]['score'] >= thr for r in recs), file=out)
    kinds, colours, kw, kc = Counter(), Counter(), Counter(), Counter()
    maps_with = Counter()
    for r in recs:
        seen = set()
        for lb in r['labels']:
            kinds[lb['kind']] += 1
            colours[(lb['kind'], lb['colour'])] += 1
            for k in lb['keywords']:
                kw[k] += 1
                seen.add('kw:' + k)
            seen.add(lb['kind'])
        maps_with.update(seen)
    print('labels by kind:', dict(kinds.most_common()), file=out)
    print('maps containing kind:', dict(maps_with.most_common()), file=out)
    print('kind x colour:', {f'{k}/{c}': n for (k, c), n in sorted(colours.items())}, file=out)
    print('keyword hits:', dict(kw.most_common()), file=out)


if __name__ == '__main__':
    main()
