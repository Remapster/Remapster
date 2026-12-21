"""python -m tools.mapgen.tests.demo_ui [SECONDS]: a rehearsal run for `mapgen ui` to show. The synthetic map of
test_run in a temporary checkout, the fake launcher holding each role session SECONDS (default 20) while it edits its
SVG a step at a time (the surveyor the traced walls.svg, the cartographer drawing.svg, the decorator decor.svg) and
leaves pictures in its views/ and preview/; compose held COMPOSE seconds; four reviews (one finding fixed, reopened and
fixed again). It starts the machine's ui server from this checkout (its local.settings.json's uiLock), prints its URL
and the checkout, and leaves the checkout behind in /tmp for the page. The progress notes (progress.py) come every
HOLD / 6 seconds, counted from the diff; `progressModel` in this checkout's local.settings.json has a model write them."""
import json
import logging
import os
import re
import subprocess
import sys
import threading
import time

from PIL import Image, ImageDraw

from tools.mapgen import run as U, sandbox, session as SN, ui
from tools.mapgen.bundle import local_settings
from tools.mapgen.imgio import atomic_write
from tools.mapgen.tests import test_review as TR
from tools.mapgen.tests import test_run as T
from tools.mapgen.tests import test_sandbox as TS

HOLD = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
COMPOSE = 6.0                                   # seconds compose is held: the page's arrow into the reviewer lights up
with open(os.path.join(T.REPO, 'docs', 'style', 'tokens.css'), encoding='utf-8') as fh:
    STYLE = f'<defs><style id="rm-tokens">{fh.read()}</style></defs>'       # as real outputs carry it, to show alone
ROOM = '<rect id="floor-2" class="rm-f-floor_built" x="880" y="200" width="500" height="600"/>\n' \
       '<path id="wall-2" class="rm-s-wall_built" d="M880,200 L1380,200 L1380,800 L880,800"/>'
styled = lambda svg: svg.replace('viewBox="0 0 2048 2048">', f'viewBox="0 0 2048 2048">{STYLE}', 1)
DRAWING1 = styled(TS.PX_DRAWING)
DRAWING2 = styled(TS.PX_DRAWING.replace('</svg>', f'<g id="east-hall">{ROOM}</g>\n</svg>'))
DECOR = styled(T.DECOR)
WALLS = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 2048 2048">\n<g id="walls-L0" fill="none" ' \
        'stroke="#f0d070" stroke-width="4">\n' + ''.join(
            f'<path id="wall-t{i}" d="{d}"/>\n' for i, d in enumerate(
                ['M80,80 L880,80', 'M880,80 L880,480', 'M880,480 L80,480', 'M80,480 L80,80', 'M880,200 L1380,200',
                 'M1380,200 L1380,800', 'M1380,800 L880,800'])) + '</g>\n</svg>\n'
SCRATCH = '<path id="scratch" fill="none" stroke="#c06040" stroke-width="4" d="M300,560 L560,560 L560,700"/>'
ELEMENT = re.compile(r'<(rect|path|circle|polyline|polygon|text)\b[^>]*\bid="([^"]+)"')
BOXES = [[64, 64, 576, 576], [576, 64, 1088, 576], [832, 192, 1472, 832], [64, 320, 448, 704]]


def _id(line):
    m = ELEMENT.search(line)
    return m and m[2]


def steps(start, final):
    """Texts from `start` to `final`: final's elements that start lacks (or has otherwise) come one at a time, with a
    scratch mark drawn on the way and taken away at the end."""
    old = {_id(x): x for x in start.splitlines() if _id(x)}
    lines = final.splitlines(True)
    new = [i for i, x in enumerate(lines) if _id(x) and old.get(_id(x)) != x.rstrip('\n')]
    out = []
    for k in range(len(new) + 1):
        text = ''.join(x if i not in new or new.index(i) < k else (old[_id(x)] + '\n' if _id(x) in old else '')
                       for i, x in enumerate(lines))
        if 0 < k < len(new):
            text = text.replace('</svg>', SCRATCH + '\n</svg>')
        out.append(text)
    return out


def picture(path, box, svg):
    """A picture of the rects, circles and line paths of `svg` in `box` (map px), with its ximap sidecar."""
    side = 320
    img = Image.new('RGB', (side, side), (38, 52, 40))
    d = ImageDraw.Draw(img)
    k = side / max(box[2] - box[0], box[3] - box[1])
    at = lambda x, y: ((float(x) - box[0]) * k, (float(y) - box[1]) * k)
    for m in re.finditer(r'<rect [^>]*x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"', svg):
        x, y, w, h = map(float, m.groups())
        d.rectangle([at(x, y), at(x + w, y + h)], fill=(241, 218, 164))
    for m in re.finditer(r'<circle [^>]*cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"', svg):
        (x, y), r = at(m[1], m[2]), float(m[3]) * k
        d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 150, 200))
    for m in re.finditer(r'<path [^>]*d="([^"]+)"', svg):
        pts = [at(x, y) for x, y in re.findall(r'([\d.]+),([\d.]+)', m[1])]
        if len(pts) > 1:
            d.line(pts, fill=(67, 34, 6), width=3)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    atomic_write(os.path.splitext(path)[0] + '.json', json.dumps({'format': 'ximap-picture/1', 'box': box}))


class Slow(U.Fake):
    """The fake launcher, each session held HOLD seconds by a process of its own, as claude -p's would be, while a
    thread edits the role's SVG a step at a time and leaves pictures."""
    def launch(self, bundle, role, text, out, repo='.'):
        made = self.made(bundle, role)
        before = None
        if made and os.path.exists(made[0]):
            with open(made[0], encoding='utf-8') as fh:
                before = fh.read()
        super().launch(bundle, role, text, out, repo)            # the canned outputs: the last step writes them again
        done = SN.done_path(bundle, role)
        os.remove(done)                           # the session's process writes it when it ends
        p = subprocess.Popen(['sh', '-c', f'sleep {HOLD}; echo 0 > "{done}.tmp"; mv "{done}.tmp" "{done}"'],
                             start_new_session=True)
        SN.update_run(bundle, role, pid=p.pid, pid_start=U._process(p.pid))
        threading.Thread(target=self.work, args=(bundle, role, before), daemon=True).start()

    @staticmethod
    def made(bundle, role):
        """(the SVG the role edits, its final text when not canned) or None."""
        if role == 'surveyor':
            return os.path.join(bundle.cache, 'extract', 'walls.svg'), WALLS
        if role in ('cartographer', 'decorator'):
            return os.path.join(sandbox.folder_of(bundle, role), 'out', 'drawing.svg' if role == 'cartographer' else
                                'decor.svg'), None
        return None

    def work(self, bundle, role, before):
        folder, made = sandbox.folder_of(bundle, role), self.made(bundle, role)
        final = None
        if made:
            final = made[1]
            if final is None:
                with open(made[0], encoding='utf-8') as fh:
                    final = fh.read()
        texts = steps(before or '', final) if made else []
        k = SN.last_run(bundle, role)['round']
        pics = [(os.path.join(folder, 'views', f'map-{"-".join(map(str, b))}-x{k}.png'), b) for b in BOXES[:k + 1]]
        if role == 'reviewer':
            pics.append((os.path.join(folder, 'views', 'findings', 'F001', 'map.png'), [576, 192, 832, 448]))
        todo = len(texts) + len(pics) + (1 if role in ('cartographer', 'decorator') else 0)
        wait = HOLD * 0.85 / max(1, todo)
        svg = final or ''
        for text in texts:
            time.sleep(wait)
            atomic_write(made[0], text)
            svg = text
        for path, box in pics:
            time.sleep(wait)
            picture(path, box, svg or DRAWING2)
        if role in ('cartographer', 'decorator'):
            time.sleep(wait)
            picture(os.path.join(folder, 'preview', 'map.png'), [0, 0, 2048, 2048], svg)


def main():
    U.LAUNCHERS[U.Fake.name] = Slow
    t = T.Base('setUp')
    t.compose = lambda bundle: (time.sleep(COMPOSE), t.final_compose(bundle))[1]   # the real compose, held a while
    t.setUp()
    with open(os.path.join(t.root, 'local.settings.json'), encoding='utf-8') as fh:
        st = json.load(fh)
    atomic_write(os.path.join(t.root, 'local.settings.json'), json.dumps(
        {**st, 'progressEvery': HOLD / 6, 'progressModel': local_settings(T.REPO).get('progressModel', False)}))
    t.can('cartographer', 1, **{'drawing.svg': DRAWING1})
    t.can('decorator', 1, **{'decor.svg': DECOR, 'labels.json': T.LABELS})
    t.can('cartographer', 2, **{'drawing.svg': DRAWING2})
    t.can('decorator', 2, **{'decor.svg': DECOR, 'labels.json': T.LABELS})
    t.can('cartographer', 3, **{'drawing.svg': DRAWING2.replace('x="880" y="200"', 'x="900" y="200"')})
    t.review(1, [T.MED, TR.finding('decorator', 'low', 'D-4')], summary='1 med, 1 low')
    t.review(2, [TR.finding('decorator', 'med', 'C-3', 'readability', 'The label crosses the wall.')],
             [{'id': 'F001', 'status': 'fixed', 'why': 'drawn'}], summary='1 med')
    t.review(3, [], [{'id': 'F001', 'status': 'open', 'why': 'the wall is gone again'},
                     {'id': 'F003', 'status': 'fixed', 'why': 'moved'}], summary='1 reopened')
    t.review(4, [], [{'id': 'F001', 'status': 'fixed', 'why': 'drawn again'}], summary='none open')
    ui.register(t.root, ui.paths(T.REPO)[1])
    got, _ = ui.ensure(T.REPO)                     # served from this checkout: the temporary one is left behind
    print(f'ui: {got}\ncheckout: {t.root}\nrun: {t.b.root}', flush=True)
    code, text = t.go()
    print(text)
    print(f'ended with {code}; the checkout stays: {t.root}')


if __name__ == '__main__':
    logging.basicConfig()
    main()
