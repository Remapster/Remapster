"""python -m tools.mapgen.tests.demo_ui [SECONDS]: a rehearsal run for `mapgen ui` to show. The synthetic map of
test_run in a temporary checkout, the fake launcher holding each role session SECONDS (default 20) and writing a tool
call to its transcript now and then, four reviews (one finding fixed, reopened and fixed again). It starts the
machine's ui server from this checkout, prints its URL and the checkout, and leaves the checkout behind in /tmp for the page."""
import json
import logging
import os
import subprocess
import sys
import threading
import time

from tools.mapgen import run as U, sandbox, session as SN, ui
from tools.mapgen.tests import test_review as TR
from tools.mapgen.tests import test_run as T
from tools.mapgen.tests import test_sandbox as TS

HOLD = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0
with open(os.path.join(T.REPO, 'docs', 'style', 'tokens.css'), encoding='utf-8') as fh:
    STYLE = f'<defs><style id="rm-tokens">{fh.read()}</style></defs>'       # as real outputs carry it, to show alone
ROOM = '<rect id="floor-2" class="rm-f-floor_built" x="880" y="200" width="500" height="600"/>\n' \
       '<path id="wall-2" class="rm-s-wall_built" d="M880,200 L1380,200 L1380,800 L880,800"/>'
styled = lambda svg: svg.replace('viewBox="0 0 2048 2048">', f'viewBox="0 0 2048 2048">{STYLE}', 1)
DRAWING1 = styled(TS.PX_DRAWING)
DRAWING2 = styled(TS.PX_DRAWING.replace('</svg>', f'<g id="east-hall">{ROOM}</g>\n</svg>'))
DECOR = styled(T.DECOR)
STEPS = ['Read START.md', 'Bash ./mg compose --preview', 'Read preview/map.png', 'Edit out/drawing.svg',
         'Bash ./mgpy skill/svgq.py list -f out/drawing.svg', 'Write out/notes.md']


class Slow(U.Fake):
    """The fake launcher, each session held HOLD seconds by a process of its own, as claude -p's would be."""
    def launch(self, bundle, role, text, out, repo='.'):
        super().launch(bundle, role, text, out, repo)
        done = SN.done_path(bundle, role)
        os.remove(done)                           # the session's process writes it when it ends
        p = subprocess.Popen(['sh', '-c', f'sleep {HOLD}; echo 0 > "{done}.tmp"; mv "{done}.tmp" "{done}"'],
                             start_new_session=True)
        SN.update_run(bundle, role, pid=p.pid, pid_start=U._process(p.pid))
        threading.Thread(target=self.talk, args=(bundle, role), daemon=True).start()

    def talk(self, bundle, role):
        path, folder = self.transcript(bundle, role), os.path.abspath(sandbox.folder_of(bundle, role))
        for i, step in enumerate(STEPS):
            tool, _, arg = step.partition(' ')
            inp = {'command': arg} if tool == 'Bash' else {'file_path': os.path.join(folder, arg)}
            line = {'type': 'assistant', 'timestamp': time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime()),
                    'message': {'content': [{'type': 'text', 'text': f'The {role}, step {i + 1}: {step}.'},
                                            {'type': 'tool_use', 'id': f'{role}-{i}', 'name': tool, 'input': inp}]}}
            with open(path, 'a', encoding='utf-8') as fh:
                fh.write(json.dumps(line) + '\n')
            time.sleep(HOLD / len(STEPS))


def main():
    U.LAUNCHERS[U.Fake.name] = Slow
    t = T.Base('setUp')
    t.compose = lambda bundle: t.final_compose(bundle)        # the real compose, for real maps in the filmstrip
    t.setUp()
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
    ui.register(t.root)
    got, _ = ui.ensure(T.REPO)                     # served from this checkout: the temporary one is left behind
    print(f'ui: {got}\ncheckout: {t.root}\nrun: {t.b.root}', flush=True)
    code, text = t.go()
    print(text)
    print(f'ended with {code}; the checkout stays: {t.root}')


if __name__ == '__main__':
    logging.basicConfig()
    main()
