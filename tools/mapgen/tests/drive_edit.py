"""python -m tools.mapgen.tests.drive_edit CHECKOUT [--part N] [--shots DIR] [--reset]: drives the page of `mg edit` in headless Chromium.

It opens maps of a throwaway checkout and does with the mouse and the keys what a person does: choose, zoom, drag, type, add, bend a line, remove,
undo, switch tabs, reload, save, compose. After each step it looks at the page's state, at what is drawn and at the files, and takes
screenshots. It needs `chromium` (or $CHROMIUM) and nothing beside Python: a small client of the DevTools protocol is below.

It changes zones/ of CHECKOUT, so give it one that nobody works in, with the maps 230/0, 104/0, 82/0, 151/1, 14/1, 245/0, 246/0, 61/0, 103/0, 105/0, 138/1, 161/1, 238/1 and 238/2. With changes in zones/ it
refuses, unless `--reset` lets it put zones/ back to git and clear the drafts. It never touches the checkout that it is run from.

The steps are in nine parts that do not need each other: each begins with zones/ as in git and no drafts. `--part 2` runs one, so that
they can run side by side, each in a checkout of its own; without it they run one after the other, and zones/ is put back in between.
"""
import argparse
import base64
import contextlib
import io
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request

import numpy as np
from PIL import Image, ImageChops, ImageStat

from tools.mapgen.editdoc import data_of

HERE = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
KEYS = {'Backspace': 8, 'PageUp': 33, 'PageDown': 34, 'Enter': 13, 'Escape': 27, 'Delete': 46, 'ArrowLeft': 37, 'ArrowUp': 38, 'ArrowRight': 39, 'ArrowDown': 40, ' ': 32}
ALT, CTRL, SHIFT = 1, 2, 8


class Browser:
    """A page of headless Chromium, by the DevTools protocol."""

    def __init__(self, width=1366, height=768, scale=1, gpu=False):
        self.tmp = tempfile.mkdtemp(prefix='drive-edit-')
        self.p = subprocess.Popen([os.environ.get('CHROMIUM') or shutil.which('chromium') or 'chrome', '--headless=new', '--remote-debugging-port=0', '--no-first-run',
                                   '--disable-extensions', *(['--enable-gpu', '--ignore-gpu-blocklist'] if gpu else []), f'--user-data-dir={self.tmp}', 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        port = os.path.join(self.tmp, 'DevToolsActivePort')
        until(lambda: os.path.exists(port) and open(port).read().count('\n'), 'Chromium starts', 20)
        self.port = int(open(port).readline())
        page = until(lambda: next((t for t in json.load(urllib.request.urlopen(f'http://127.0.0.1:{self.port}/json')) if t['type'] == 'page'), None), 'a page')
        self.n, self.buf, self.errors = 0, b'', []
        path = page['webSocketDebuggerUrl'].partition(f':{self.port}')[2]
        self.s = socket.create_connection(('127.0.0.1', self.port), timeout=60)
        self.s.sendall((f'GET {path} HTTP/1.1\r\nHost: 127.0.0.1:{self.port}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f'Sec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        while b'\r\n\r\n' not in self.buf:
            self.buf += self.s.recv(4096)
        self.buf = self.buf.partition(b'\r\n\r\n')[2]
        for domain in ('Page', 'Runtime', 'Log'):
            self.call(f'{domain}.enable')
        self.size(width, height, scale)

    def close(self):
        with contextlib.suppress(Exception):
            self.call('Browser.close')
        self.p.wait(10)
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _read(self, n):
        while len(self.buf) < n:
            got = self.s.recv(1 << 20)
            if not got:
                raise RuntimeError('Chromium closed the connection')
            self.buf += got
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def _message(self):
        text = b''
        while True:
            a, b = self._read(2)
            n = b & 127
            n = struct.unpack('>H', self._read(2))[0] if n == 126 else struct.unpack('>Q', self._read(8))[0] if n == 127 else n
            data = self._read(n)
            if a & 15 in (0, 1, 2):
                text += data
                if a & 128:
                    return json.loads(text)

    def call(self, method, **params):
        self.n += 1
        data = json.dumps({'id': self.n, 'method': method, 'params': params}).encode()
        n = len(data)
        head = bytes([0x81]) + (bytes([128 | n]) if n < 126 else bytes([128 | 126]) + struct.pack('>H', n) if n < 65536 else bytes([128 | 127]) + struct.pack('>Q', n))
        mask = b'edit' * (n // 4 + 1)
        self.s.sendall(head + mask[:4] + bytes(a ^ b for a, b in zip(data, mask)))
        while True:
            m = self._message()
            if m.get('id') == self.n:
                if 'error' in m:
                    raise RuntimeError(f'{method}: {m["error"]["message"]}')
                return m['result']
            if m.get('method') == 'Runtime.exceptionThrown':
                d = m['params']['exceptionDetails']
                self.errors.append(d.get('exception', {}).get('description') or d['text'])
            if m.get('method') == 'Log.entryAdded' and m['params']['entry']['level'] == 'error':
                self.errors.append(m['params']['entry']['text'] + ' ' + m['params']['entry'].get('url', '').split('?')[0])
            if m.get('method') == 'Page.javascriptDialogOpening':
                self.errors.append('a dialog of the browser: ' + m['params']['message'])

    def js(self, code):
        got = self.call('Runtime.evaluate', expression=code, returnByValue=True, awaitPromise=True)
        if 'exceptionDetails' in got:
            raise RuntimeError(f'{code}: {got["exceptionDetails"].get("exception", {}).get("description")}')
        return got['result'].get('value')

    def size(self, width, height, scale=1):
        self.call('Emulation.setDeviceMetricsOverride', width=width, height=height, deviceScaleFactor=scale, mobile=False)

    def mouse(self, kind, p, button='left', clicks=1, mods=0, **more):
        self.call('Input.dispatchMouseEvent', type=f'mouse{kind}', x=p[0], y=p[1], button='none' if kind == 'Moved' and not more.get('buttons') else button, clickCount=clicks if kind != 'Moved' else 0, modifiers=mods, **more)

    def click(self, p, clicks=1, mods=0, button='left'):
        self.mouse('Moved', p, mods=mods)
        for n in range(1, clicks + 1):
            self.mouse('Pressed', p, button, clicks=n, mods=mods, buttons={'left': 1, 'middle': 4}[button])
            self.mouse('Released', p, button, clicks=n, mods=mods)

    def drag(self, a, b, mods=0, button='left', steps=8, hold=None, pause=.012):
        bit = {'left': 1, 'middle': 4}[button]
        self.mouse('Moved', a, mods=mods)
        self.mouse('Pressed', a, button, mods=mods, buttons=bit)
        for i in range(1, steps + 1):
            self.mouse('Moved', [a[k] + (b[k] - a[k]) * i / steps for k in (0, 1)], button, mods=mods, buttons=bit)
            time.sleep(pause)
        if hold:
            hold()
        self.mouse('Released', b, button, mods=mods)

    def wheel(self, p, dy, dx=0, mods=0):
        self.call('Input.dispatchMouseEvent', type='mouseWheel', x=p[0], y=p[1], deltaX=dx, deltaY=dy, modifiers=mods)

    def key(self, key, mods=0):
        code = KEYS.get(key) or ord(key.upper())
        named = {'windowsVirtualKeyCode': code, 'key': key, 'code': key if key in KEYS and key != ' ' else 'Space' if key == ' ' else f'Key{key.upper()}', 'modifiers': mods}
        text = '\r' if key == 'Enter' else key if len(key) == 1 else None
        self.call('Input.dispatchKeyEvent', type='keyDown', **named, **({'text': text} if text and not mods & CTRL else {}))
        self.call('Input.dispatchKeyEvent', type='keyUp', **named)

    def type(self, text):
        for i, line in enumerate(text.split('\n')):
            if i:
                self.key('Enter')
            for c in line:                               # key by key, as a person: a field that loses the focus on the way shows
                named = {'key': c, 'windowsVirtualKeyCode': ord(c.upper()) if c.isascii() and c.isalnum() else 0}
                self.call('Input.dispatchKeyEvent', type='keyDown', text=c, **named)
                self.call('Input.dispatchKeyEvent', type='keyUp', **named)

    def shot(self, path):
        with open(path, 'wb') as fh:
            fh.write(base64.b64decode(self.call('Page.captureScreenshot', format='png')['data']))


def same_labels(js):
    return js('same(tab.state.labels, tab.base.state.labels)')


def until(test, what, seconds=10):
    end = time.time() + seconds
    while time.time() < end:
        got = test()
        if got:
            return got
        time.sleep(.04)
    raise AssertionError(f'{what}: not within {seconds} s')


class Server:
    """`mg edit` in a checkout, on one port, so that a page that is open finds it again."""

    def __init__(self, repo):
        with socket.socket() as s:
            s.bind(('127.0.0.1', 0))
            self.port = s.getsockname()[1]
        self.repo, self.url = repo, f'http://127.0.0.1:{self.port}/'
        self.start()

    def start(self):
        self.p = subprocess.Popen([sys.executable, '-m', 'tools.mapgen', 'edit', '--no-browser', '--port', str(self.port)], cwd=self.repo, stdout=subprocess.PIPE, encoding='utf-8')
        while self.url not in (line := self.p.stdout.readline()):
            if not line:
                raise SystemExit('The server ended before it said its address')

    def stop(self):
        self.p.terminate()
        self.p.wait(10)


class Drive:
    """What a person does in the editor, and what is looked at after it."""

    def __init__(self, repo, server, shots, part=1):
        self.repo, self.server, self.shots, self.part, self.n, self.b = repo, server, shots, part, 0, Browser()
        self.js = self.b.js

    def ok(self, what, test):
        if not test:
            self.shot('failed')
            raise AssertionError(what)
        wide = self.js("typeof tab === 'undefined' ? null : [document.querySelector('#panel'), ...document.querySelectorAll('dialog[open]')].map(e => [e.scrollWidth, e.clientWidth]).find(([a, b]) => a > b)")
        if wide:
            self.shot('failed')
            raise AssertionError(f'{what}; but the panel or a dialog is wider than its place: {wide}')
        print(f'  {time.time() - T0:5.1f} s  {what}', flush=True)

    def shot(self, name):
        self.n += 1
        time.sleep(.3)
        self.b.shot(os.path.join(self.shots, f'{self.part}-{self.n:02d}-{name}.png'))

    def wait(self, code, what, seconds=10):
        try:
            return until(lambda: self.js(code), what, seconds)
        except AssertionError:
            self.shot('failed')
            raise

    def quiet(self):
        """All that is on the map is drawn as it is now."""
        self.wait('!!tab?.state && !tab.drawing && !tab.before && !asked && tab.state.labels.every(e => drawn.has(e) || blank(e))', 'all is drawn')

    def open(self, words, key):
        self.b.key('o', CTRL)
        self.wait("!!document.querySelector('dialog[open] input')", 'the chooser')
        self.b.type(words)
        self.b.key('Enter')
        self.wait(f"tab?.map === '{key}' && !!tab.state", f'{key} opens', 30)
        self.quiet()

    def label(self, i):
        return self.js(f'tab.state.labels.find(e => e.id === {json.dumps(i)})')

    def at(self, code):
        """A point of the map, given as JavaScript, in px of the window."""
        return self.js(f"(() => {{ const p = toView({code}), b = $('view').getBoundingClientRect(); return [p[0] + b.left, p[1] + b.top]; }})()")

    def middle(self, i):
        return self.at(f'centre(KINDS.label.geom(tab, {json.dumps(i)}))')

    def handle(self, k, n=None):
        return self.at(f"KINDS.label.handles(tab, tab.sel[0].slice(6)).find(x => x.k === '{k}' && ({json.dumps(n)} === null || x.i === {json.dumps(n)})).p")

    def button(self, words):
        """Click the button with these words, or this tooltip."""
        find = f"""(() => {{ const root = [...document.querySelectorAll('dialog[open]')].at(-1) || document, w = {json.dumps(words)};
            const e = [...root.querySelectorAll('button')].find(b => (b.querySelector('.name') || b).textContent.trim() === w || b.title.startsWith(w)); if (!e) return null;
            e.scrollIntoView({{block: 'nearest'}}); const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }})()"""
        self.b.click(self.wait(find, f'a button "{words}"'))

    def file(self, key, name):
        return json.loads(data_of(os.path.join(self.repo, 'zones', *key.split('/'), name)))

    def saved(self, key, i):
        return next((e for e in self.file(key, 'labels.json')['labels'] if e['id'] == i), None)

    # ---- the steps, in parts that do not need each other

    PARTS = (('move', 'edit', 'look', 'alignment', 'leader', 'add', 'remove', 'tabs', 'save', 'compose', 'behind', 'typed', 'typing_on', 'answers'),
             ('title', 'slowly', 'line', 'exits', 'back', 'under', 'numbers', 'many', 'snapping', 'several', 'arrow', 'fields', 'nameless'),
             ('leaving', 'closed', 'older', 'stopped', 'asked', 'broken', 'sizes'),
             ('two_people', 'filtered', 'together', 'next_map', 'known'),
             ('ten',),
             ('grid', 'signs', 'signs_saved', 'signs_of_two', 'signs_automatic', 'names', 'doors'),
             ('markers', 'markers_crowded', 'markers_saved', 'markers_floors', 'markers_of_two', 'markers_alternate', 'nation'),
             ('send',),
             ('others', 'others_side', 'others_wiper', 'others_peek', 'others_elsewhere', 'others_gone'))

    def run(self):
        b, js = self.b, self.js
        b.call('Page.navigate', url=self.server.url)
        self.wait("typeof START !== 'undefined' && START.maps.length > 0 && !!document.querySelector('#empty input')", 'the start page')
        self.shot('start')
        b.type('230')
        b.key('Enter')
        self.wait("tab?.map === '230/0' && !!tab.state", '230/0 opens', 30)
        self.quiet()
        self.ok('the map opens from the start page', js('tab.state.labels.length') >= 21)
        self.wait('[...document.querySelectorAll("#stage img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)
        self.shot('map')
        steps = self.PARTS[self.part - 1]
        if not {'two_people', 'remarks'} & {*steps}:       # these are asked who it is
            js("by = 'Akaden', localStorage.setItem('edit.by', by)")
        for step in steps:
            getattr(self, step)()
        # the question of `behind` begins with a 409, and the server was away for a while
        b.errors = [e for e in b.errors if not (' 409 ' in e and ('/api/save/' in e or '/api/draft/' in e) or 'ERR_CONNECTION_REFUSED' in e)]
        self.ok('no error in the page' + ''.join('\n' + e for e in b.errors), not b.errors)

    def move(self):
        b, js = self.b, self.js
        i = 'place.victory-square'
        was, p = self.label(i), self.middle(i)
        b.click(p)
        self.ok('a click selects', js('tab.sel') == [f'label:{i}'])
        z = js('tab.view.z')
        b.drag(p, [p[0] + 60, p[1] + 30], mods=CTRL, hold=lambda: self.shot('dragging'))
        self.quiet()
        now = self.label(i)
        moved = [now['anchor']['map'][k] - was['anchor']['map'][k] for k in (0, 1)]
        self.ok(f'a label without a line moves with its anchor by {moved}', abs(moved[0] - 60 / z) < 3 and abs(moved[1] - 30 / z) < 3 and now['label']['offset'] == was['label']['offset'])
        b.key('ArrowRight')
        b.key('ArrowDown', SHIFT)
        self.ok('the arrow keys move by 1 and 10', self.label(i)['anchor']['map'] == [round(now['anchor']['map'][0] + 1, 2), round(now['anchor']['map'][1] + 10, 2)])
        self.ok('two changes to undo', js('tab.undo.length') == 2)
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('undo goes back to the start', self.label(i) == was and not js('tab.dirty'))
        b.key('z', CTRL | SHIFT)
        b.key('y', CTRL)
        self.ok('redo', self.label(i)['anchor'] != was['anchor'] and js('tab.dirty'))
        exits = next(e for e in js('tab.state.labels') if e.get('arrow'))
        p = self.middle(exits['id'])
        b.drag(p, [p[0] - 20, p[1]])
        self.quiet()
        now = self.label(exits['id'])
        self.ok('a label with an arrow moves by its offset', now['anchor'] == exits['anchor'] and now['label']['offset'][0] < exits['label']['offset'][0])
        b.key('z', CTRL)
        q = [600, 300]
        b.wheel(q, -300)
        b.wheel(q, -300)
        self.ok('the wheel zooms in', js('tab.view.z') > z * 1.5)
        x = js('tab.view.x')
        b.drag([500, 400], [560, 420], button='middle')
        self.ok('the middle button moves the map', abs(js('tab.view.x') - x - 60) < 2)
        b.call('Input.dispatchKeyEvent', type='keyDown', key=' ', code='Space', windowsVirtualKeyCode=32)
        b.drag([560, 420], [500, 400])
        b.call('Input.dispatchKeyEvent', type='keyUp', key=' ', code='Space', windowsVirtualKeyCode=32)
        self.ok('space and drag moves the map', abs(js('tab.view.x') - x) < 2)
        b.key('1')
        self.ok('1: 100 %', js('tab.view.z') == 1)
        b.key('0')
        self.ok('0: the whole map', abs(js('tab.view.z') - z) < 1e-6)

    def edit(self):
        b, js = self.b, self.js
        i = 'place.victory-square'
        b.click(self.middle(i), clicks=2)
        self.wait("!$('typing').hidden", 'a double click opens the text')
        self.shot('typing')
        b.type('Victory\nSquare of San d’Oria')
        self.shot('typed')
        b.key('Enter', CTRL)
        self.quiet()
        self.ok('the text is changed', self.label(i)['label']['text'] == 'Victory\nSquare of San d’Oria' and js("$('typing').hidden"))
        self.ok('typing is one step', js('tab.undo.length') == 3)

    def look(self):
        b, js = self.b, self.js
        i = 'place.victory-square'
        b.click(self.middle(i))
        for _ in range(4):
            b.wheel(self.middle(i), -240)
        self.shot('selected')
        at = js(f"corners(KINDS.label.geom(tab, '{i}'))[0]")
        p = self.handle('size', 2)
        b.drag(p, [p[0] + 90, p[1] + 35])
        self.quiet()
        self.ok('a corner makes it larger', self.label(i)['look']['size'] > 1.1)
        now = js(f"corners(KINDS.label.geom(tab, '{i}'))[0]")
        self.ok(f'and the other corner stays: {at}, {now}', abs(at[0] - now[0]) < 2 and abs(at[1] - now[1]) < 2)
        p, c = self.handle('rotate'), self.middle(i)
        b.drag(p, [c[0] + 90, c[1] - 60], mods=SHIFT)
        self.quiet()
        self.ok('turning with Shift: steps of 15', self.label(i)['label']['rotate'] in (45, 60))
        d = self.middle(i)
        self.ok('it turns about its middle', abs(c[0] - d[0]) < 2 and abs(c[1] - d[1]) < 2)
        n = js('tab.undo.length')
        p = js("(() => { const r = document.querySelector('#panel input[aria-label=\"Opacity\"]').getBoundingClientRect(); return [r.left, r.top + r.height / 2, r.width]; })()")
        b.drag([p[0] + p[2] * .6, p[1]], [p[0] + p[2] * .4, p[1]])
        self.quiet()
        self.ok('the slider of the opacity, one step', .3 < self.label(i)['look']['opacity'] < .5 and js('tab.undo.length') == n + 1)
        self.shot('turned')
        self.button('Opacity: as the style has it')
        self.button('Lines begin at the left')
        self.wait(f"entry(tab, '{i}').label.align === 'left'", 'aligned')
        self.quiet()
        e, d = self.label(i), self.middle(i)
        self.ok('as the style has it; to the left', 'opacity' not in e['look'] and e['label']['align'] == 'left')
        self.ok(f'the text stays where it is: {c}, {d}', abs(c[0] - d[0]) < 2 and abs(c[1] - d[1]) < 2)
        self.button('The style of the label')
        self.shot('styles')
        self.button('Place')
        self.quiet()
        self.ok('another style', self.label(i)['type'] == 'place')
        self.button('Level')
        self.quiet()
        p = self.handle('wrap', 1)
        b.drag(p, [p[0] - 70, p[1]])
        self.quiet()
        self.ok('the side handle sets the widest line', self.label(i)['label']['wrap'] > 30 and js(f"drawn.get(entry(tab, '{i}')).text.match(/<tspan/g).length") > 2)
        b.key('0')

    def alignment(self):
        """The text stays where it is when its alignment changes: one, two and three lines, straight and turned."""
        b, js = self.b, self.js
        i, n, worst = 'place.lion-square', js('tab.undo.length'), 0
        b.click(self.middle(i))
        spot = lambda: js(f"corners(KINDS.label.geom(tab, '{i}'))")
        for text in ('Lion Square', 'Lion\\nSquare Garden', 'Lion\\nSquare Garden\\nof old'):
            for turn in (0, 30):
                js(f"commit(tab, change(tab.state, '{i}', e => setLabel(e, {{text: '{text}', rotate: {turn}}})))")
                self.quiet()
                was = spot()
                for words in ('Lines begin at the left', 'Lines end at the right', 'Lines are centred', 'The top stays', 'The bottom stays', 'The middle stays'):
                    k = js('tab.undo.length')
                    self.button(words)
                    with contextlib.suppress(AssertionError):          # it is so already
                        until(lambda: js('tab.undo.length') > k, 'aligned', .3)
                    self.quiet()
                    off = max(abs(p[k] - q[k]) for p, q in zip(was, spot()) for k in (0, 1))
                    worst = max(worst, off)
                    if off >= 1:
                        print(f'    {text} turned by {turn}, {words}: {off:.2f} px')
        self.undone(n)
        self.ok(f'the text stays within {worst:.2f} px when its alignment changes', worst < 1)

    def leader(self):
        b, js = self.b, self.js
        i = 'place.manor'
        b.click(self.middle(i))
        for _ in range(3):
            b.wheel(self.middle(i), -240)
        self.shot('line')
        c, e = self.middle(i), self.label(i)
        p = self.handle('start')
        b.drag(p, [p[0] + 40, p[1] + 20])
        self.quiet()
        now, d = self.label(i), self.middle(i)
        self.ok('the start moves and the text stays', now['anchor']['map'][0] > e['anchor']['map'][0] and abs(c[0] - d[0]) < 1.5 and abs(c[1] - d[1]) < 1.5)
        p = self.handle('mid', 0)
        b.drag(p, [p[0] + 50, p[1]])
        self.quiet()
        self.ok('a new node', len(self.label(i)['leader']['points']) == 1)
        p = self.handle('mid', 1)
        b.drag(p, [p[0] - 30, p[1] - 4], mods=CTRL)
        self.quiet()
        self.ok('another node', len(self.label(i)['leader']['points']) == 2)
        self.shot('nodes')
        b.click(self.handle('node', 0), mods=ALT)
        self.ok('Alt+click takes a node away', len(self.label(i)['leader']['points']) == 1)
        b.click(self.handle('node', 0))
        b.key('Delete')
        self.ok('and Delete too', self.label(i)['leader']['points'] == [])
        for words in ('With a corner', 'A ring', 'At its right side'):
            self.button(words)
        self.quiet()
        self.ok('shape, start and side', {k: v for k, v in self.label(i)['leader'].items() if k != 'points'} == {'shape': 'elbow', 'start': 'ring', 'attach': 'right'})
        self.button('Remove the line')
        self.ok('no line', 'leader' not in self.label(i))
        self.button('Add a line')
        self.quiet()
        d = self.middle(i)
        self.ok('a line again, the text stays', self.label(i)['leader']['start'] == 'dot' and abs(c[0] - d[0]) < 1.5 and abs(c[1] - d[1]) < 1.5)
        b.key('0')

    def add(self):
        b, js = self.b, self.js
        b.key('Escape')
        n = js('tab.state.labels.length')
        b.key('t')
        self.shot('tool')
        p = self.at('[1500, 1700]')
        b.click(p)
        self.wait("!$('typing').hidden", 'typing begins')
        b.type("Ma'zura's\nHut")
        self.shot('new')
        b.click(self.at('[1100, 1850]'))
        self.quiet()
        new = js('tab.state.labels.at(-1)')
        self.ok(f'a new label: {new["id"]}', js('tab.state.labels.length') == n + 1 and new['id'] == f'{new["type"]}.mazuras-hut' and new['note'] == 'by hand')
        b.key('t')
        b.drag(self.at('[600, 1700]'), self.at('[760, 1600]'), hold=lambda: self.shot('new-line'))
        self.wait("!$('typing').hidden", 'typing begins')
        b.type('With a line')
        b.key('Escape')
        self.quiet()
        new = js('tab.state.labels.at(-1)')
        self.ok('a new label with a line', new['leader']['start'] == 'dot' and new['label']['align'] == 'left' and abs(new['anchor']['map'][0] - 600) < 3)
        b.key('t')
        b.click(p)
        self.wait("!$('typing').hidden", 'typing begins')
        b.key('Escape')
        self.ok('no text, no label', js('tab.state.labels.length') == n + 2)
        b.click(self.middle(new['id']))
        b.key('d', CTRL)
        self.quiet()
        self.ok('Ctrl+D', js('tab.state.labels.at(-1).id') == new['id'] + '-2')
        b.key('Delete')
        self.ok('Delete; what was never in the files is not kept as removed', js('tab.state.labels.length') == n + 2 and not js('(tab.state.removed || []).length'))

    def remove(self):
        b, js = self.b, self.js
        i = js("tab.state.labels.find(e => e.type === 'exit').id")
        b.click(self.middle(i))
        self.button('Remove this name')
        self.ok('the name of an exit is removed', not self.label(i) and js('tab.state.removed.map(e => e.id)') == [i])
        self.shot('removed')
        self.button('Put it on the map again')
        self.quiet()
        self.ok('and brought back', self.label(i) and not js('tab.state.removed.length'))
        b.key('Delete')
        self.ok('and removed again', not self.label(i))
        self.removed = i

    def tabs(self):
        b, js = self.b, self.js
        view, sel = js('tab.view'), js("(tab.sel = ['label:place.manor'], tab.sel)")
        b.key('c', CTRL)
        self.open('104', '104/0')
        self.ok('two tabs, a dot on the first', js("[tabs.length, document.querySelectorAll('.tab .dot').length]") == [2, 1])
        n = js('tab.state.labels.length')
        b.key('v', CTRL)
        self.quiet()
        self.ok('a label is pasted into another map', js('tab.state.labels.length') == n + 1 and js('tab.state.labels.at(-1).label.text') == "Count Caffaule's\nManor")
        self.shot('second')
        b.click(js("(() => { const r = document.querySelector('.tab').getBoundingClientRect(); return [r.left + 60, r.top + 15]; })()"))
        self.ok('the first tab is as it was', js("[tab.map, tab.view.z, tab.sel[0]]") == ['230/0', view['z'], sel[0]] and js('tab.undo.length') > 5)
        self.wait('tabs.every(t => !t.touched && !t.keeping)', 'the drafts are kept')
        state = js('JSON.stringify(tab.state.labels)')
        self.ok('a draft of each', all(os.path.exists(os.path.join(self.repo, 'build/edit/drafts', f)) for f in ('230-0.json', '104-0.json')))
        b.key('ArrowLeft')                                # a change right before the page goes
        b.call('Page.reload')
        self.wait("typeof tabs !== 'undefined' && tabs.length === 2 && !!tab?.state", 'the page again', 20)
        self.quiet()
        self.ok('the tabs and the draft are back', js('tab.map') == '230/0' and js('tab.dirty') and json.loads(state) != js('tab.state.labels') and js("$('notes').textContent.includes('unsaved changes are back')"))
        self.shot('reloaded')
        b.click(js("(() => { const r = document.querySelectorAll('.tab .x')[1].getBoundingClientRect(); return [r.left + 8, r.top + 8]; })()"))
        self.wait("!!document.querySelector('dialog[open]')", 'closing asks')
        self.shot('close')
        self.button('Discard')
        self.wait('tabs.length === 1', 'the tab is closed')
        self.wait("!START.drafts.some(d => d.map === '104/0')", 'its draft is gone')
        self.ok('the file is as it was', len(self.file('104/0', 'labels.json')['labels']) == n)

    def save(self):
        b, js = self.b, self.js
        b.click(self.middle('place.manor'))
        b.key('ArrowRight')
        self.quiet()
        want = {e['id']: e for e in js('tab.state.labels')}
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        have = self.file('230/0', 'labels.json')
        mine = {e['id'] for e in have['labels'] if e.get('by_hand')}
        self.ok(f'in the file by hand: {sorted(mine)}', {'place.victory-square', 'place.manor'} <= mine)
        for i in mine:
            self.ok(f'{i} is as the page had it', {k: v for k, v in self.saved('230/0', i).items() if k != 'by_hand'} == {k: v for k, v in want[i].items() if k != 'by_hand'})
        self.ok('the removed one is beside the labels', [e['id'] for e in have['removed']] == [self.removed])
        self.wait("START.changed.some(c => c.map === '230/0' && c.files.includes('labels.json'))", 'the list of changed maps')
        b.key('z', CTRL)
        self.ok('undo goes on after saving', js('tab.dirty'))
        b.key('y', CTRL)

    def compose(self):
        b, js = self.b, self.js
        i = 'place.victory-square'
        b.click(self.middle(i))
        b.key('ArrowLeft', SHIFT)
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins')
        self.shot('composing')
        self.open('104', '104/0')
        self.ok('another tab is usable meanwhile', js("document.querySelectorAll('.tab .spin').length") == 1)
        self.wait('!tabs[0].job', 'compose ends', 180)
        self.ok('it ended well', js('tabs[0].result?.state') == 'done')
        self.button('Compare before and after')
        self.wait("tab.compare && document.querySelectorAll('#stage img').length > 5 && [...document.querySelectorAll('#stage img')].every(i => i.complete)", 'the two pictures', 20)
        time.sleep(.5)
        self.shot('compare')
        was = js('tab.state.labels')
        b.key('z', CTRL)
        self.quiet()
        self.ok('undo during the comparison goes back to the labels, so that it is seen', not js('tab.compare') and js("$('divider').hidden") and js('tab.state.labels') != was)
        b.key('Escape')
        self.button('Compare before and after')
        b.key('y', CTRL)
        self.quiet()
        self.ok('and redo', not js('tab.compare') and js('tab.state.labels') == was)
        self.wait('[...document.querySelectorAll("#stage img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)
        self.shot('after')

    # ---- sending, to a bare repository that git takes for GitHub

    def send(self):
        b, js, git = self.b, self.js, lambda *args, at=self.repo: subprocess.run(['git', '-C', at, *args], check=True, stdout=subprocess.PIPE, encoding='utf-8').stdout.strip()
        hub, url = tempfile.mkdtemp(), 'https://github.com/example/nowhere.git'            # should git not take the folder, there is nothing at that address
        git('init', '-q', '--bare', '-b', 'master', at=hub)
        with open(os.path.join(hub, 'objects/info/alternates'), 'w') as fh:
            fh.write(git('rev-parse', '--path-format=absolute', '--git-path', 'objects') + '\n')
        git('update-ref', 'refs/heads/master', git('rev-parse', 'HEAD'), at=hub)
        was, push = git('config', 'remote.origin.url'), git('config', '--default', '', '--get', 'remote.origin.pushurl')
        git('config', f'url.{hub}.insteadOf', url)
        git('config', 'remote.origin.url', url)
        if push:
            git('config', '--unset', 'remote.origin.pushurl')
        state = lambda: (git('status', '--porcelain', '-uall', '--', 'zones'), git('rev-parse', 'HEAD'), git('branch', '--show-current'))
        shown = lambda: js("[...document.querySelectorAll('dialog.send .maps button')].map(b => [b.lastChild.textContent, b.querySelector('.work').textContent, b.classList.contains('on'), b.disabled])")

        def ask():
            self.button('Send')
            self.wait("!!document.querySelector('dialog.send')", 'the dialog', 30)
        try:
            self.ok('nothing is saved, so there is nothing to send', js("$('send').disabled"))
            b.click(self.middle('place.manor'))
            b.key('ArrowRight')
            b.key('s', CTRL | SHIFT)
            self.wait('!!tab.job', 'compose begins')
            self.wait('!tab.job', 'compose ends', 180)
            b.key('Escape')
            self.open('104', '104/0')
            js("tab.sel = ['label:' + tab.state.labels[0].id]")
            b.key('ArrowRight')
            b.key('s', CTRL)
            self.wait('!tab.saving && !tab.dirty', 'saved')
            before = state()
            self.wait("!$('send').disabled", 'there is something to send')
            ask()
            self.shot('send-first')
            self.ok(f'the composed map is ticked, the saved one cannot be: {shown()}', shown() == [['104/0', 'not composed', False, True], ['230/0', 'composed', True, False]])
            self.ok('without a name nothing goes', js("document.querySelector('dialog.send .acts .main').disabled && document.activeElement.matches('dialog.send input')"))
            b.key('Escape')
            with open(os.path.join(self.repo, 'build/edit/github.json'), 'w') as fh:         # GitHub is not asked for it here
                json.dump({'login': 'Spalose', 'id': 1}, fh)
            ask()
            self.shot('send')
            git('update-ref', '-d', 'refs/heads/master', at=hub)
            self.button('Send 1 map')
            self.wait("document.querySelector('dialog.send .wrong')?.hidden === false", 'an error', 30)
            self.shot('send-failed')
            git('update-ref', 'refs/heads/master', before[1], at=hub)
            self.button('Send 1 map')
            self.wait("!!document.querySelector('dialog.send a')", 'it is sent', 60)
            self.shot('sent')
            branch = git('for-each-ref', '--format=%(refname:short)', 'refs/heads/by-hand-*', at=hub)
            files = git('diff', '--name-only', 'master', branch, at=hub).split('\n')
            self.ok(f'{branch} has {files}', len(branch.split()) == 1 and {'zones/230/0/labels.json', 'zones/230/0/map.svg', 'zones/230/0/renders/map.webp'} <= {*files} and all(f.startswith('zones/230/0/') for f in files))
            self.ok('the page of GitHub', js("document.querySelector('dialog.send a').href").startswith(f'https://github.com/example/nowhere/compare/master...{branch}?expand=1&title='))
            self.ok('the checkout is as it was', state() == before)
            b.key('Escape')
            ask()
            self.shot('send-again')
            self.ok(f'it says that the map was sent: {shown()[1]}', shown()[1] == ['230/0', 'sent', False, False])
            b.key('Escape')
            b.errors = [e for e in b.errors if not (' 409 ' in e and '/api/send' in e)]
        finally:
            git('config', '--remove-section', f'url.{hub}')
            git('config', 'remote.origin.url', was)
            if push:
                git('config', 'remote.origin.pushurl', push)
            git('update-ref', '-d', 'refs/remotes/origin/master')          # the next fetch brings it back
            shutil.rmtree(hub)

    # ---- the list of maps: whose changes, several at once, the next one

    def rows(self):
        return self.js("[...document.querySelectorAll('dialog.choose .maps button')].map(b => [b.lastChild.textContent, b.querySelector('.work')?.textContent ?? null])")

    def listed(self, what, want):
        try:
            until(lambda: self.rows() == want, what, 5)
        except AssertionError:
            print(self.rows())
        self.ok(what, self.rows() == want)

    def chooser(self):
        self.b.key('o', CTRL)
        self.wait("!!document.querySelector('dialog.choose')", 'the chooser')

    def nudge(self):
        self.b.click(self.middle(self.js("tab.state.labels.find(e => e.type !== 'exit' && !e.leader && shownOf(tab, e)).id")))
        self.b.key('ArrowRight')
        self.quiet()

    def two_people(self):
        b, js = self.b, self.js
        old = os.path.join(self.repo, 'zones/25/0/labels.json')      # saved before the editor kept who it was
        with open(old, 'a') as fh:
            fh.write('\n')
        self.nudge()
        b.key('s', CTRL)
        self.wait("!!document.querySelector('dialog[open] h1')?.textContent.startsWith('Who are you')", 'the first save asks who it is')
        self.button('Spalose')
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.wait("workOf('230/0') === 'saved'", 'it is kept under the name')
        self.ok('and so is what was not committed before', js("workOf('25/0')") == 'saved')
        subprocess.run(['git', '-C', self.repo, 'checkout', '-q', '--', 'zones/25/0'], check=True)
        self.open('104_1', '104/0')
        self.nudge()
        b.key('s', CTRL | SHIFT)
        self.wait("!tab.job && !tab.saving && tab.result?.state === 'done' && workOf('104/0') === 'composed'", 'composed', 180)
        self.ok('the name is asked for once', not js("document.querySelector('dialog[open]')"))
        self.chooser()
        self.button('I am Spalose')                       # the other person, in the same browser
        self.button('Akaden')
        self.wait("by === 'Akaden' && document.querySelector('dialog.choose .reset').textContent === 'I am Akaden'", 'the other name')
        self.ok('nothing is theirs yet', not any(w for _, w in self.rows()))
        b.key('Escape')
        self.open('245', '245/0')
        self.nudge()
        b.key('s', CTRL)
        self.wait("!tab.dirty && workOf('245/0') === 'saved'", 'saved by the other')

    def filtered(self):
        b, js = self.b, self.js
        self.chooser()
        self.button('Changed by me')
        self.listed('the other has one map', [['245/0', 'only saved']])
        self.button('I am Akaden')
        self.button('Spalose')
        self.wait("by === 'Spalose' && document.querySelectorAll('dialog.choose .maps button').length === 2", 'the maps of the first')
        self.listed('those of the first, with their states', [['104/0', 'composed'], ['230/0', 'only saved']])
        self.shot('mine')
        for name, want in (('Only saved', ['230/0', 'only saved']), ('Composed', ['104/0', 'composed'])):
            self.button(name)
            self.listed(name, [want])
        b.type('230')
        self.listed('the search is within the filter', [])
        self.ok('and says so', js("document.querySelector('dialog.choose .maps').textContent") == 'No map in this filter has that name or number.')
        b.key('Escape')
        self.chooser()
        self.ok('the filter is kept', [k for k, _ in self.rows()] == ['104/0'])
        b.call('Page.reload')
        self.wait("typeof tab !== 'undefined' && !!tab?.state", 'the page again', 30)
        self.quiet()
        self.chooser()
        self.ok('also over a reload', [k for k, _ in self.rows()] == ['104/0'])
        self.button('All maps')
        self.wait("document.querySelectorAll('dialog.choose .maps button').length > 500", 'all maps')
        self.ok('all maps, with the marks of the two', len(self.rows()) > 500 and sum(w is not None for _, w in self.rows()) == 2)
        took = js("(() => { const t0 = performance.now(), f = document.querySelector('dialog.choose input'); for (let i = 0; i < 10; i++) f.dispatchEvent(new Event('input')); f.offsetHeight; return (performance.now() - t0) / 10; })()")
        print(f'         the whole list takes {took:.0f} ms')
        b.key('Escape')

    def together(self):
        b, js = self.b, self.js
        js("tabs.filter(t => t !== tab).forEach(dropTab)")
        self.nudge()
        first, state = js('tab.map'), js('tab.state.labels')
        self.chooser()
        rows = "JSON.stringify([...document.querySelectorAll('dialog.choose .maps button')].map(e => e.getBoundingClientRect().height))"
        at_once = js(f"(() => {{ document.querySelector('dialog.choose input').dispatchEvent(new Event('input')); return {rows}; }})()")
        time.sleep(.3)
        self.ok('no row of the list moves once it is drawn', at_once == js(rows))
        b.type('dynamis')
        self.wait("document.querySelectorAll('dialog.choose .maps button').length < 50", 'the search')
        keys = [k for k, _ in self.rows()]
        b.key('Enter', SHIFT)                             # the first two by the keys
        b.key('Enter', SHIFT)
        box = js("(() => { const r = document.querySelectorAll('dialog.choose .maps .box')[3].getBoundingClientRect(); return [r.left + 7, r.top + 7]; })()")
        b.click(box)
        self.wait("document.querySelectorAll('dialog.choose .maps button.on').length === 3", 'three are ticked')
        self.shot('several')
        b.click(box)
        b.click(box)
        self.button('Open 3 maps')
        self.wait('!!tab?.state && tabs.length === 4', 'they are open', 30)
        self.quiet()
        want = [keys[0], keys[1], keys[3]]
        self.ok('in tabs, the first in front, and only that one is loaded', js('tabs.map(t => t.map)') == [first, *want] and js('tab.map') == want[0] and js('tabs.map(t => !!t.doc)') == [True, True, False, False])
        self.ok('each begins with its number', js("[...document.querySelectorAll('.tab span')].every((e, i) => e.textContent.startsWith(`(${mapOf(tabs[i].map).number}) `))") and js('document.title').startswith(f'({js("mapOf(tab.map).number")}) '))
        self.shot('tabs')
        b.click(js("(() => { const r = document.querySelector('.tab').getBoundingClientRect(); return [r.left + 60, r.top + 15]; })()"))
        self.quiet()
        self.ok('what was not saved is still there', js('tab.map') == first and js('tab.dirty') and js('tab.state.labels') == state and js('document.title').startswith('• ('))
        self.keys = keys

    def next_map(self):
        b, js, keys = self.b, self.js, self.keys
        shown = lambda key: (self.wait(f"tab?.map === '{key}' && !!tab.state && !openNext.busy", f'{key} is shown', 30), self.quiet())
        first = js('tab.map')
        self.ok('the button names the map', js("$('next').textContent") == f"Next: {js(f'tabName(mapOf({json.dumps(keys[0])}))')}")
        b.key('g')
        self.wait("!!document.querySelector('dialog[open]')", 'it asks first')
        self.shot('next-asks')
        self.button('Cancel')
        self.ok('Cancel stays', js('tab.map') == first and js('tab.dirty'))
        self.button('Open the next map')
        self.button('Save')
        shown(keys[0])
        self.wait(f"workOf('{first}') === 'saved'", 'it was saved')
        self.ok('its tab is closed', not js(f"tabs.some(t => t.map === '{first}')"))
        b.key('g')
        shown(keys[1])
        b.key('g')
        shown(keys[2])
        self.ok('one that was not ticked comes in its order, beside the others', js('tabs.map(t => t.map)') == [keys[2], keys[3]])
        self.nudge()
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins')
        b.key('g')
        shown(keys[3])
        self.ok('one that is being composed stays open', js('tabs.map(t => t.map)') == [keys[2], keys[3]])
        self.wait(f"!tabs[0].job && workOf('{keys[2]}') === 'composed'", 'it ends meanwhile', 180)
        js(f"openMap('{keys[-1]}')")
        shown(keys[-1])
        self.ok('the button says that it is the end', js("$('next').textContent") == 'End of the list')
        b.key('g')
        self.ok('and so does the key', js("$('notes').textContent.includes('is the last map of the list')") and js('tab.map') == keys[-1])
        self.shot('end')

    def known(self):
        b, js = self.b, self.js
        os.remove(os.path.join(self.repo, 'build/edit/work.json'))     # as in a folder where an older editor saved these
        b.call('Page.reload')
        self.wait("typeof tab !== 'undefined' && !!tab?.state", 'the page again', 30)
        self.quiet()
        self.ok('a name the browser knows gets what is not committed, with its state', js("[by, workOf('230/0'), workOf('245/0'), workOf('104/0')]") == ['Spalose', 'saved', 'saved', 'composed'])
        self.ok('and the other gets nothing', js('Object.keys(START.work)') == ['Spalose'])

    def ten(self):
        b, js = self.b, self.js
        js("(() => { const k = START.maps.map(m => m.map).filter(k => !tabs.some(t => t.map === k)).slice(100, 110); openMaps(k, k); })()")
        for n in range(-10, 0):
            js(f'show(tabs.at({n}))')
            self.wait('!!tab.state && tab.stage?.ready', 'a map of the ten', 60)
            time.sleep(1)
            pss = 0
            for p in filter(str.isdigit, os.listdir('/proc')):
                with contextlib.suppress(OSError, ValueError):
                    if b.tmp in open(f'/proc/{p}/cmdline').read():
                        pss += int(re.search(r'^Pss:\s+(\d+)', open(f'/proc/{p}/smaps_rollup').read(), re.M)[1])
            print(f'         {n + 11} looked at: the browser has {pss // 1024} MB')
        self.ok('ten maps are open and looked at', js('tabs.slice(-10).every(t => !!t.state)'))

    def behind(self):
        b, js = self.b, self.js
        path = os.path.join(self.repo, 'zones/230/0/labels.json')
        b.click(self.middle('place.westgate'))
        b.key('ArrowLeft', SHIFT)
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text.replace('Watchdog', 'Guard Dog'))
        mine = self.label('place.westgate')
        self.saves = js("performance.getEntriesByType('resource').filter(r => /api.save/.test(r.name)).length")
        b.key('s', CTRL)
        self.wait("!!document.querySelector('dialog[open]')", 'the files changed: a question')
        self.ok('it was asked for once', js("performance.getEntriesByType('resource').filter(r => /api.save/.test(r.name)).length") == self.saves + 1)
        self.shot('behind')
        self.button('Put my changes on the new files')
        self.wait("!document.querySelector('dialog[open]') && tab.state.labels.some(e => /Guard Dog/.test(e.label.text))", 'the new files with the changes')
        self.quiet()
        self.ok('the change is still there', self.label('place.westgate')['anchor'] == mine['anchor'])
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('both are in the file', self.saved('230/0', 'place.westgate')['anchor'] == mine['anchor'] and 'Guard Dog' in self.saved('230/0', 'place.watchdog-alley')['label']['text'])

    def step(self, key, compose=False):
        """What a run does before it composes: `mg signs`, and then compose."""
        for what in ('signs', 'compose')[:1 + compose]:
            subprocess.run([sys.executable, '-m', 'tools.mapgen', what, key], cwd=self.repo, check=True, capture_output=True)

    def grid(self):
        """The grid shows on a map with the box of the signs, drawn by the processor and by the graphics card: on OpenGL, Chromium drew nothing of it."""
        for gpu in (False, True):
            b = Browser(gpu=gpu)
            try:
                until(lambda: b.js("document.readyState === 'complete'"), 'an empty page')
                by = b.js("(g => g ? g.getParameter(g.getExtension('WEBGL_debug_renderer_info')?.UNMASKED_RENDERER_WEBGL ?? g.RENDERER) : 'the processor')(document.createElement('canvas').getContext('webgl'))")
                b.call('Page.navigate', url=self.server.url)
                until(lambda: b.js("typeof START !== 'undefined' && START.maps.length > 0"), 'the start page')
                b.js("by = 'Akaden', localStorage.setItem('edit.by', by), void openMap('61/0')")
                until(lambda: b.js("tab?.map === '61/0' && !!tab.stage?.ready && !tab.drawing && !asked && !!tab.stage.hole"), 'the map with its box', 30)
                both = b.js("[...document.querySelectorAll('#stage *')].filter(e => (s => s.clipPath !== 'none' && s.mixBlendMode !== 'normal')(getComputedStyle(e))).length")
                self.ok('no layer has a clip and a blend mode at once', both == 0)
                seen = []
                for show in ('', 'hidden'):
                    b.js(f"tab.stage.grid.style.visibility = '{show}'")
                    time.sleep(.4)
                    path = os.path.join(self.shots, f'{self.part}-grid-{"gpu" if gpu else "cpu"}{"-without" if show else ""}.png')
                    b.shot(path)
                    with Image.open(path) as im:
                        seen.append(np.asarray(im.convert('RGB')).astype(int))
                n = int((abs(seen[0] - seen[1]).max(2) > 12).sum())
                self.ok(f'the grid shows, drawn by {by}: {n} px', n > 10000)
            finally:
                b.close()

    def signs_drawn(self):
        self.wait('!tab.drawing && drawn.get(tab.state.signs) !== undefined', 'the signs are drawn')
        self.quiet()

    def sign(self, i):
        """The middle of a sign without its number, or of the box, in px of the window."""
        return self.at(f"(d => add(d.svg ? d.at : d.number_at, signBy(tab, {json.dumps(i)})))(signDrawn(tab, {json.dumps(i)}))")

    def pull(self, i, dx, dy, **how):
        p = self.sign(i)
        self.b.drag(p, [p[0] + dx, p[1] + dy], mods=CTRL, **how)
        self.signs_drawn()

    A, B, C, BOX = 'exit.zone_line:z1p0', 'exit.zone_line:z1p2', 'exit.zone_line:z1p4', 'box'

    def signs(self):
        b, js = self.b, self.js
        doc = self.file('61/0', 'signs.json')            # the map has numbers by hand: here nobody has moved any yet
        with open(os.path.join(self.repo, 'zones/61/0/signs.json'), 'w', encoding='utf-8') as fh:
            json.dump({**doc, 'by_hand': {}}, fh)
        self.step('61', compose=True)
        self.auto = self.file('61/0', 'signs.json')
        self.open('61', '61/0')
        self.signs_drawn()
        self.ok('each way has its sign', js('KINDS.sign.ids(tab)') == [*self.auto['generated']['signs'], 'box'])
        self.ok('the names that they stand for are not on the map', not js(f"KINDS.label.ids(tab).some(i => i in {json.dumps(self.auto['generated']['signs'])})") and js(f"!!entry(tab, '{self.A}')"))
        self.shot('signs')
        p, z, was = self.sign(self.A), js('tab.view.z'), self.auto['generated']['signs'][self.A]['at']
        number = js(f"signDrawn(tab, '{self.A}').number_at")
        b.click(p)
        self.ok('a click selects a sign', js('tab.sel') == [f'sign:{self.A}'])
        self.wait("$('panel').textContent.startsWith('Sign, number')", 'its panel')
        self.pull(self.A, -40, 30, hold=lambda: self.shot('sign-dragging'))
        now = js(f"signDrawn(tab, '{self.A}')")
        by = [now['at'][k] - was[k] for k in (0, 1)]
        self.ok(f'it moves, by {by}', abs(by[0] + 40 / z) < 3 and abs(by[1] - 30 / z) < 3)
        self.ok('its number goes along', all(abs(now['number_at'][k] - number[k] - by[k]) < .1 for k in (0, 1)))
        self.ok('only its place is by hand', js('tab.state.signs') == {'signs': {self.A: {'at': now['at']}}} and js('tab.undo.length') == 1)
        b.key('ArrowRight')
        b.key('ArrowDown', SHIFT)
        self.ok('the arrow keys move it by 1 and 10', js(f"tab.state.signs.signs['{self.A}'].at") == [round(now['at'][0] + 1, 2), round(now['at'][1] + 10, 2)])
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('undo goes back to the start', js('tab.state.signs') == {} and not js('tab.dirty'))
        b.key('z', CTRL | SHIFT)
        b.key('z', CTRL | SHIFT)
        self.signs_drawn()
        b.key('Delete')
        self.wait("[...document.querySelectorAll('.note')].some(e => /only be moved/.test(e.textContent))", 'Delete says that a sign stays')
        self.ok('and it does', js(f"KINDS.sign.ids(tab).includes('{self.A}')") and js('tab.sel') == [f'sign:{self.A}'])
        hole = js('tab.stage.grid.style.clipPath')
        self.pull(self.BOX, -190, -60)
        at = js('tab.state.signs.box.at')
        self.ok('its size and lines stay as they are, whatever is near', {k: v for k, v in js('tab.state.signs.box').items() if k != 'at'} == {k: self.auto['generated']['box'][k] for k in ('size', 'lines')})
        self.ok('the box moves', js('signsOf(tab).d.box.at') == at)
        self.wait("$('panel').textContent.startsWith('Box of the signs')", 'its panel')
        self.ok('and the lines of the grid make room for it there', js('tab.stage.grid.style.clipPath') != hole and js("(b => tab.stage.grid.style.clipPath.includes(`${b[0]} ${b[1]}`))(signGeom(tab, 'box').box)"))
        self.shot('box-moved')

    def signs_saved(self):
        b, js = self.b, self.js
        self.hand = js('tab.state.signs')
        b.key('s', CTRL | SHIFT)
        self.wait("!tab.job && !tab.saving && tab.result?.state === 'done'", 'saved and composed', 180)
        doc = self.file('61/0', 'signs.json')
        self.ok('the file has it by hand, and the rest as it was', doc == {**self.auto, 'by_hand': self.hand})
        self.step('61', compose=True)
        self.ok('another run of the step and of compose keeps it', self.file('61/0', 'signs.json')['by_hand'] == self.hand)
        x, y = self.hand['signs'][self.A]['at']
        svg = data_of(os.path.join(self.repo, 'zones/61/0/map.svg')).decode()
        self.ok('and the finished map has it there', re.search(rf'id="sign\.{re.escape(self.A)}"[^>]*translate\({x / 4:.6g} {y / 4:.6g}\)|translate\({x / 4:.6g} {y / 4:.6g}\)[^>]*id="sign\.{re.escape(self.A)}"', svg))

    def signs_of_two(self):
        """A second person moved a sign, and the box, meanwhile."""
        b, js = self.b, self.js
        if js('!!tab.compare'):
            b.key('Escape')
        b.key('Escape')
        self.pull(self.B, 30, 0)
        self.pull(self.BOX, 0, -30)
        mine, path = js('tab.state.signs'), os.path.join(self.repo, 'zones/61/0/signs.json')
        doc = self.file('61/0', 'signs.json')
        doc['by_hand'] = {'signs': {**self.hand['signs'], self.C: {'at': [900, 900]}}, 'box': {'at': [700, 1700]}}
        with open(path, 'w') as fh:
            json.dump(doc, fh)
        b.key('s', CTRL)
        self.wait("!!document.querySelector('dialog[open]')", 'the files changed: a question')
        self.button('Put my changes on the new files')
        self.wait("/Changed by both/.test(document.querySelector('dialog[open] h1')?.textContent)", 'what both changed is named')
        self.ok('that is the box alone', js("[...document.querySelectorAll('dialog[open] li')].map(e => e.textContent)") == ['Box of the signs'])
        self.shot('signs-by-both')
        self.button('All right')
        self.signs_drawn()
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        want = {'signs': {**mine['signs'], self.C: {'at': [900, 900]}}, 'box': mine['box']}
        self.ok('both are in the file', self.file('61/0', 'signs.json')['by_hand'] == want)

    def signs_automatic(self):
        b, js = self.b, self.js
        self.step('61')                                   # writes the box by hand into `generated` too
        for i in (self.A, self.B, self.C, self.BOX):
            js(f"select(tab, ['sign:{i}'])")
            self.button('Automatic again')
            self.signs_drawn()
        self.ok('nothing is by hand', js('tab.state.signs') == {} and js("[...document.querySelectorAll('#panel button')].find(e => e.textContent === 'Automatic again').disabled"))
        self.ok('the box is where the tools have it', js('signsOf(tab).d.box.at') == self.auto['generated']['box']['at'])
        b.key('s', CTRL)
        self.wait("!!document.querySelector('dialog[open]')", 'the step wrote the file meanwhile')
        self.button('Put my changes on the new files')
        self.wait("[...document.querySelectorAll('.note')].some(e => /are on the new files/.test(e.textContent)) && !document.querySelector('dialog[open]')", 'on the new files')
        self.signs_drawn()
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('the file is as the step made it at first', self.file('61/0', 'signs.json') == self.auto)

    def names(self):
        b, js, i = self.b, self.js, 'teleport.swirling_vortex:24'
        self.step('103', compose=True)
        self.open('103', '103/0')
        was = self.label(i)
        b.click(self.middle(i))
        self.ok('the name at a vortex is a label', js('tab.sel') == [f'label:{i}'])
        self.shot('vortex')
        p = self.middle(i)
        b.drag(p, [p[0] + 25, p[1] + 20], mods=CTRL)
        self.quiet()
        b.click(self.middle(i), clicks=2)
        self.wait("!$('typing').hidden", 'a double click opens the text')
        b.key('a', CTRL)
        b.type('Lufaise')
        b.key('Enter', CTRL)
        self.quiet()
        mine = self.label(i)
        self.ok('it is moved and has a new text', mine['anchor'] != was['anchor'] and mine['label']['text'] == 'Lufaise')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.step('103', compose=True)
        e = self.saved('103/0', i)
        self.ok('it stays over the step and compose', e['by_hand'] and (e['anchor'], e['label']) == (mine['anchor'], mine['label']))
        self.ok('and the finished map has the new text', '>Lufaise<' in data_of(os.path.join(self.repo, 'zones/103/0/map.svg')).decode())

    def doors(self):
        """Batallia Downs with doors drawn at three of its exits: only the numbers are the signs there."""
        b, js, i = self.b, self.js, 'exit.zone_line:z2x8'
        path = os.path.join(self.repo, 'zones/105/0/decor.svg')
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
        doors = ''.join(f'<use id="door.{n}" href="#rm-burrow-door-south-east" x="{x - 12}" y="{y - 19}" width="24" height="20"/>' for n, (x, y) in enumerate([(722, 684), (1138, 845), (905, 1018)]))
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text.replace('<g id="downs" data-name="Batallia Downs">', '<g id="downs" data-name="Batallia Downs">' + doors, 1))
        self.step('105', compose=True)
        self.open('105', '105/0')
        self.signs_drawn()
        self.ok('the number over the door is the sign', js(f"signDrawn(tab, '{i}').svg") == '' and js(f"signDrawn(tab, '{i}').n") is not None)
        b.key('h')                                        # a remark lies over it
        self.pull(i, 30, -20)
        self.ok('it moves alone', list(js(f"tab.state.signs.signs['{i}']")) == ['number_at'])
        self.ok('an exit without a door keeps its arrow', js("signsOf(tab).d.arrows.length && signsOf(tab).d.arrows.every(i => tab.stage.nodes.get('sign ' + i).children.length && [...tab.stage.nodes.values()].some(n => n.arrow))"))
        self.shot('doors')
        b.key('h')

    def marker(self, i):
        """The middle of a marker's picture, in px of the window."""
        return self.at(f"centre(KINDS.marker.geom(tab, {json.dumps(i)}))")

    def carry(self, i, dx, dy, mods=CTRL, **how):
        p = self.marker(i)
        self.b.drag(p, [p[0] + dx, p[1] + dy], mods=mods, **how)

    def text(self, zone):
        return data_of(os.path.join(self.repo, 'zones', str(zone), 'markers.json')).decode()

    def lines(self, zone, was):
        """[(line as it was, line now)] of a zone's markers.json."""
        a, b = was.split('\n'), self.text(zone).split('\n')
        assert len(a) == len(b)
        return [x for x in zip(a, b) if x[0] != x[1]]

    def markers(self):
        b, js = self.b, self.js
        i, z, shown = 'auctionhouse', js('tab.view.z'), "getComputedStyle(tab.stage.marks).display !== 'none' && tab.stage.marks.childElementCount"
        table = json.loads(data_of(os.path.join(self.repo, 'assets/targets/dat.json')))['icon_size']
        self.ok('the markers are on the map, and those that the target leaves out are not', js(shown) >= 10 and not js("KINDS.marker.ids(tab).some(i => /inn|gobbie|synergy/.test(i))"))
        self.ok('as large as the target has them', js(f"(b => b[2] - b[0])(tab.doc.markers.markers.{i}.box)") == 78 * table['layer:shops'])
        r = js(f"(e => {{ const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }})(tab.stage.marker.get('{i}'))")
        self.ok('and the picture is where one takes hold of it', all(abs(a - c) < .6 for a, c in zip(r, self.marker(i))))
        self.shot('markers')
        b.key('k')
        self.wait(f"!({shown})", 'K hides them')
        b.click(self.marker(i)) if js(f"!!KINDS.marker.geom(tab, '{i}')") else None
        self.ok('none can be chosen then', not js("tab.sel.some(k => k.startsWith('marker:'))"))
        self.shot('markers-hidden')
        self.button('Show the shop and travel markers')
        self.wait(shown, 'the button at the left shows them again')
        b.click(self.marker(i))
        self.ok('a click selects one', js('tab.sel') == [f'marker:{i}'])
        self.wait("$('panel').textContent.startsWith('Auction House')", 'its panel has its name')
        back = "[...document.querySelectorAll('#panel button')].find(e => e.textContent === 'Back to its saved place')"
        self.wait(f'{back}.disabled', 'it is at its saved place')
        was = js(f'markerAt(tab, "{i}")')
        self.carry(i, 40, -30, hold=lambda: self.shot('marker-dragging'))
        now = js(f'markerAt(tab, "{i}")')
        self.ok('it moves with the mouse', abs(now[0] - was[0] - 40 / z) < 2 and abs(now[1] - was[1] + 30 / z) < 2)
        self.ok('in one step', js('tab.undo.length') == 1 and js('tab.dirty'))
        b.key('ArrowRight')
        b.key('ArrowDown', SHIFT)
        by = [v - w for v, w in zip(js(f'markerAt(tab, "{i}")'), now)]
        self.ok(f'the arrow keys move it by 1 and 10: {by}', abs(by[0] - 1) < .02 and abs(by[1] - 10) < .02)
        self.shot('marker-moved')
        end = js('tab.state.markers')
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('undo goes back to the start', js(f'markerAt(tab, "{i}")') == was and not js('tab.dirty'))
        b.key('z', CTRL | SHIFT)
        b.key('z', CTRL | SHIFT)
        self.ok('redo brings it all again', js('tab.state.markers') == end)
        b.key('Delete')
        self.wait("[...document.querySelectorAll('.note')].some(e => /Markers can only be moved/.test(e.textContent))", 'Delete says that a marker stays')
        self.ok('and it does', js('tab.state.markers') == end)
        self.button('Back to its saved place')
        self.wait(f'!tab.dirty && {back}.disabled', 'the button puts it back')
        b.key('z', CTRL)
        self.ok('which undo takes back too', js('tab.state.markers') == end)
        b.key('k')
        b.key('z', CTRL)
        self.wait(shown, 'undo of a hidden one shows them again')
        b.key('z', CTRL | SHIFT)
        self.ok('and redo', js('tab.state.markers') == end)
        far = js("(() => { let n = 0; for (const id of KINDS.marker.ids(tab)) { const at = markerAt(tab, id), f = tab.doc.markers.frame; for (const p of [at, [0, 0], [1234.56, 78.9], [2048, 2048]]) n = Math.max(n, dist(toPx(f, toGame(f, p)), p)); } return n; })()")
        self.ok(f'from the map to the game and back is the same place, to {far:.4f} px', far < .01)

    def markers_crowded(self):
        """Port Jeuno: a marker that lies under a name or another marker can be had."""
        b, js = self.b, self.js
        self.open('246', '246/0')
        self.shot('markers-crowded')
        n = js('KINDS.marker.ids(tab).length')
        for i in js('KINDS.marker.ids(tab)'):
            js(f"select(tab, ['marker:{i}'])")
            self.carry(i, 12, 0)
            self.ok(f'{i} moves alone', js(f"Object.keys(tab.state.markers).filter(k => !same(tab.state.markers[k], tab.base.state.markers[k]))") == [i] and same_labels(js))
            b.key('z', CTRL)
        self.ok(f'all {n} are where they were', not js('tab.dirty'))
        b.key('Escape')
        a, c = self.at('[70, 300]'), self.at('[1980, 1900]')
        b.drag(a, c)
        self.ok('a frame takes the names and no marker', js("tab.sel.length > 3 && !tab.sel.some(k => k.startsWith('marker:'))"))
        b.key('Escape')
        self.carry(js('KINDS.marker.ids(tab)')[0], 5000, 0)
        self.ok('none leaves the map', js("KINDS.marker.ids(tab).every(i => markerAt(tab, i).every(v => v >= 0 && v <= 2048))"))
        b.key('z', CTRL)

    def markers_saved(self):
        b, js = self.b, self.js
        self.open('230', '230/0')
        was = self.text(230)
        self.ok('what was moved is still there', js('tab.dirty'))
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        got, at = self.lines(230, was), js('tab.state.markers.auctionhouse')
        self.ok('one line of the file is another one', len(got) == 1 and '"auctionhouse"' in got[0][0])
        a, c = (json.loads(x.strip().rstrip(',')) for x in got[0])
        self.ok('by its place alone', {**a, 'x': at[0], 'y': at[1]} == c and list(a) == list(c))
        self.wait("[...document.querySelectorAll('.note')].some(e => /nothing to compose/.test(e.textContent))", 'it says that there is nothing to compose')
        self.wait("START.work.Akaden?.['230/0'] === 'markers'", 'and so does the list of maps')
        b.key('z', CTRL)
        b.key('z', CTRL)
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('undo goes back over the save', js('tab.dirty'))
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('the file is as it was, byte for byte', self.text(230) == was)

    def markers_floors(self):
        """Two floors of Windurst Walls open at once: each has its own, in one file."""
        b, js = self.b, self.js
        was = self.text(238)
        self.open('238/1', '238/1')
        self.open('238/2', '238/2')
        ids = js('KINDS.marker.ids(tab)')
        self.shot('markers-upstairs')
        self.carry(ids[0], 20, 20)
        js("show(tabs.find(t => t.map === '238/1'))")
        self.quiet()
        down = js('KINDS.marker.ids(tab)')
        self.ok('no marker of one is on the other', len(down) > 3 and not {*down} & {*ids})
        self.shot('markers-downstairs')
        self.carry(down[0], -20, 20)
        for key in ('238/1', '238/2'):
            js(f"show(tabs.find(t => t.map === '{key}'))")
            b.key('s', CTRL)
            self.wait('!tab.saving && !tab.dirty', f'{key} is saved, without a question')
        got = [json.loads(new.strip().rstrip(',')) for _, new in self.lines(238, was)]
        self.ok('one line for each floor', sorted((e['map'], e['marker']) for e in got) == [(1, down[0]), (2, ids[0])])

    def markers_of_two(self):
        """A second person moved the same marker, and another, meanwhile."""
        b, js = self.b, self.js
        one, two = js('KINDS.marker.ids(tab)')[:2]
        self.carry(one, 15, 0)
        mine, text = js(f"tab.state.markers['{one}']"), self.text(238)
        doc = json.loads(text)
        for e in doc['markers']:
            if e['map'] == 2 and e['marker'] in (one, two):
                e['x'] += 2
        with open(os.path.join(self.repo, 'zones/238/markers.json'), 'w') as fh:
            json.dump(doc, fh)
        b.key('s', CTRL)
        self.wait("!!document.querySelector('dialog[open]')", 'the file changed: a question')
        self.button('Put my changes on the new files')
        self.wait("/Changed by both/.test(document.querySelector('dialog[open] h1')?.textContent)", 'what both changed is named')
        self.ok('by its name', js("[...document.querySelectorAll('dialog[open] li')].map(e => e.textContent)") == [js(f"markerName(tab, '{one}')")])
        self.button('All right')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        want = [{**e, 'x': mine[0], 'y': mine[1]} if e['map'] == 2 and e['marker'] == one else e for e in doc['markers']]
        self.ok('both are in the file', json.loads(self.text(238))['markers'] == want)

    def markers_alternate(self):
        b, js = self.b, self.js
        was = self.text(161), self.text(138)
        self.open('161/1', '161/1')
        i = js("KINDS.marker.ids(tab).find(i => tab.doc.markers.markers[i].also.length)")
        b.click(self.marker(i))
        self.wait("/It is on Castle Zvahl Baileys \\[S\\] #1 too, and moves there as well/.test($('panel').textContent)", 'the panel says that another map has it too')
        self.shot('marker-on-two-maps')
        self.carry(i, 25, 10)
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        new = [[json.loads(n.strip().rstrip(',')) for _, n in self.lines(z, w)] for z, w in zip((161, 138), was)]
        self.ok('it moved on both', [len(x) for x in new] == [1, 1] and all(new[0][0][k] == new[1][0][k] for k in ('marker', 'x', 'y')))
        self.open('138/1', '138/1')
        self.ok('and shows there', js(f"tab.state.markers['{i}']") == [new[0][0]['x'], new[0][0]['y']])

    def nation(self):
        """The nation's banner shows under Labels where and as compose drew it, over the names; it moves under Shapes alone."""
        b, js = self.b, self.js
        self.open('100/0', '100/0')
        self.wait('tab.stage.ready && !tab.next', 'its pictures', 30)
        banner = "itemsOf(tab.state).find(i => i.attrs.href?.startsWith('#rm-banner-'))"
        shown = "[...document.querySelectorAll('#stage > svg.items > use')].filter(e => getComputedStyle(e).visibility === 'visible' && e.getAttribute('href').startsWith('#rm-banner-')).map(e => +e.getAttribute('x'))"
        i, x = js(banner + '.id'), js(f'+{banner}.attrs.x')
        self.ok('the banner shows once, where its file has it', js('tab.mode') == 'labels' and js(shown) == [x])
        self.ok('over the names', js("!!(tab.stage.over.compareDocumentPosition(tab.stage.banners) & Node.DOCUMENT_POSITION_FOLLOWING)"))
        js("setPins(false), setMarks(false), tab.sel = [], hover = null, fit()")
        box = js(f"KINDS.item.geom(tab, '{i}').box")
        js(f"tab.view = {{z: 1, x: 80 - {box[0]}, y: 80 - {box[1]}}}, paintView(), paint()")
        time.sleep(1)                                     # the large picture too
        self.shot('nation')
        (x0, y0), (x1, y1) = (self.at(json.dumps(p)) for p in (box[:2], box[2:]))
        page = Image.open(io.BytesIO(base64.b64decode(b.call('Page.captureScreenshot', format='png')['data']))).convert('RGB').crop([round(v) for v in (x0, y0, x1, y1)])
        whole = js("fetch(tab.doc.pics.whole).then(r => r.blob()).then(b => new Promise(ok => { const f = new FileReader(); f.onload = () => ok(f.result.split(',')[1]); f.readAsDataURL(b); }))")
        whole = Image.open(io.BytesIO(base64.b64decode(whole))).convert('RGB')
        k = whole.width / 2048
        whole = whole.crop([round(v * k) for v in box]).resize(page.size)
        far = sum(ImageStat.Stat(ImageChops.difference(page, whole)).mean) / 3
        self.ok(f'as on the composed map: {far:.2f}', far < 3)
        middle = [(box[0] + box[2]) / 2, (box[1] + box[3]) / 2]
        b.click(self.at(json.dumps(middle)))
        self.ok('a click there takes no hold of it', js('tab.sel') == [])
        name = js('tab.state.labels.find(e => !e.leader && !blank(e)).id')
        js(f"commit(tab, change(tab.state, '{name}', e => ({{...e, anchor: {{map: {json.dumps(middle)}}}, label: {{...e.label, offset: [0, 0]}}}})), [])")
        self.quiet()
        self.shot('nation-under-it-a-name')
        b.click(self.middle(name))
        self.ok('but of a name that is under it', js('tab.sel') == [f'label:{name}'])
        b.key('Escape')
        b.key('z', CTRL)
        b.key('m')
        self.wait('tab.stage.decor?.ready', 'the shapes', 30)
        self.wait(f"({shown}).join() === '{x}'", 'under Shapes it shows once too')
        b.click(self.at(json.dumps(middle)))
        self.ok('and can be chosen', js('tab.sel') == [f'item:{i}'])
        b.key('ArrowLeft', SHIFT)
        now = js(f'+{banner}.attrs.x')
        b.key('m')
        self.ok('it moves', now < x)
        self.wait(f"tab.mode === 'labels' && ({shown}).join() === '{now}'", 'where it was moved to it shows under Labels')
        b.key('z', CTRL)
        self.wait(f"({shown}).join() === '{x}' && !tab.dirty", 'undo takes it back')
        js('setPins(true), setMarks(true)')

    def field(self, name):
        """Click into a field of the panel."""
        self.b.click(self.wait(f"""(() => {{ const r = document.querySelector('#panel [aria-label="{name}"]')?.getBoundingClientRect(); return r && [r.left + 20, r.top + 9]; }})()""", f'the field {name}'))

    def tab_at(self, n):
        return self.js(f"(() => {{ const r = document.querySelectorAll('.tab')[{n}].getBoundingClientRect(); return [r.left + 50, r.top + 15]; }})()")

    def draft(self, key):
        path = os.path.join(self.repo, 'build/edit/drafts', key.replace('/', '-') + '.json')
        if not os.path.exists(path):
            return None
        with open(path, encoding='utf-8') as fh:
            return json.load(fh)

    def typed(self):
        """What is typed counts, wherever one goes next."""
        b, js = self.b, self.js
        i = 'place.manor'
        b.click(self.middle(i))
        self.field('Text')
        b.type('Half ')
        self.ok('typing in the panel is a change at once', js('tab.dirty') and not js("$('save').disabled"))
        until(lambda: any('Half' in str(e['label']['text']) for e in (self.draft('230/0') or {'state': {'labels': []}})['state']['labels']), 'typing is in the draft before the field is left', 3)
        b.click(self.tab_at(0), button='middle')
        self.wait("!!document.querySelector('dialog[open]')", 'closing the tab asks, with the field still open')
        self.button('Cancel')
        self.ok('the text is still there', 'Half' in self.label(i)['label']['text'])
        b.click(self.middle(i))
        self.field('Size in %')
        b.key('a', CTRL)
        b.type('130')
        n = js('tabs.findIndex(t => t !== tab)')
        b.click(self.tab_at(n))
        self.wait("tab.map !== '230/0'", 'another tab')
        self.ok('a number typed before the tab is changed stays with its map', js("(t => !t.before && entry(t, 'place.manor').look.size)(tabs.find(t => t.map === '230/0'))") == 1.3 and not js('tab.dirty') and not js('tab.before'))
        b.click(self.tab_at(1 - n))
        self.wait("tab.map === '230/0'", 'and back')
        self.quiet()
        b.click(self.middle(i))
        self.field('Size in %')
        b.key('a', CTRL)
        b.type('110')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('Ctrl+S in a field saves its number', self.saved('230/0', i)['look']['size'] == 1.1)
        self.field('Turned by, in degrees')
        b.key('a', CTRL)
        b.type('5')
        p = js("(() => { const r = $('save').getBoundingClientRect(); return [r.left + 9, r.top + 9]; })()")
        b.click(p)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('one click on Save, right out of a field', self.saved('230/0', i)['label'].get('rotate') == 5)
        self.field('Text')
        b.type('x')
        b.key('Escape')
        for _ in range(3):
            b.key('z', CTRL)
        self.quiet()
        p = js("(() => { const r = document.querySelector('#panel input[aria-label=\"Strength\"]').getBoundingClientRect(); return [r.left, r.top + r.height / 2, r.width]; })()")
        b.drag([p[0] + p[2] * .5, p[1]], [p[0] + p[2] * .3, p[1]])
        self.quiet()
        e = self.label(i)
        b.key('ArrowRight')
        self.ok('after a slider the arrow keys move the label', self.label(i)['look'] == e['look'] and self.label(i)['label']['offset'] != e['label']['offset'])

    def nameless(self):
        """235/0 has an exit's arrow without a name: it is there, and a save of another label leaves it as it was."""
        i, other = 'exit.residential:zmrc', 'place.firewater-circle'
        self.open('235', '235/0')
        was = self.saved('235/0', i)
        self.ok('an arrow without a name is drawn', self.js(f'!!tab.shown.label[{json.dumps(i)}]?.d'))
        self.shot('nameless')
        self.b.click(self.middle(other))
        self.b.key('ArrowRight')
        self.b.key('s', CTRL)
        self.wait('!tab.dirty && !tab.saving', 'it is saved')
        self.ok('the arrow without a name is in the file as it was', self.saved('235/0', i) == was)
        self.ok('and the label has moved', self.saved('235/0', other).get('by_hand') is True)

    def typing_on(self):
        """Ctrl+S in the middle of typing, on the map and in the panel, also with a save that takes a second: the field, the cursor and
        what is typed meanwhile stay, and that is a new change."""
        b, js = self.b, self.js
        i = 'place.manor'
        there = lambda: js("(f => [f.id || f.getAttribute('aria-label'), f.value, f.selectionStart, f.selectionEnd])(document.activeElement)")
        text = lambda key: js('tab.state.title.title') if key == 'title:' else self.label(key[6:])['label']['text']
        filed = lambda key: self.file('230/0', 'title.json')['by_hand'].get('title') if key == 'title:' else self.saved('230/0', key[6:])['label']['text']

        def slowly(words):
            for c in words:
                b.key('Backspace') if c == '<' else b.type(c)
                time.sleep(.09)
        js('window.slow = fetch; window.late = 0; window.fetch = async (u, o) => { if (/api.save/.test(u)) await wait(late); return slow(u, o); }')
        for late in (0, 1000):
            js(f'late = {late}')
            for where, key in (('typing', f'label:{i}'), ('Text', f'label:{i}'), ('Name', 'title:')):
                b.key('Escape')
                b.key('Escape')
                self.quiet()
                n = js('tab.state.labels.length')
                b.click(self.middle(i) if where != 'Name' else self.at('centre(KINDS.title.geom(tab))'), clicks=2 if where != 'Text' else 1)
                if where == 'Text':
                    self.field('Text')
                b.key('a', CTRL)
                b.type(f'Old {late} m')
                b.key('ArrowLeft')
                was = there()
                b.key('s', CTRL)
                self.ok(f'{where}: the field and the cursor stay after Ctrl+S', there() == was and was[0] == where)
                slowly('water <<< big < ')                # longer than the save takes
                self.wait('!tab.saving', 'saved')
                self.ok(f'{where}: and when the save ends: {there()[1]!r}', there() == [where, f'Old {late} wat big m', len(f'Old {late} wat big '), len(f'Old {late} wat big ')])
                self.ok('the file has what was there at Ctrl+S', filed(key) == f'Old {late} m')
                self.ok('what was typed since is a new change', js('tab.dirty') and text(key) == f'Old {late} wat big m')
                b.key('Backspace')
                b.key('s', CTRL)
                self.wait('!tab.saving', 'saved again')
                self.ok('no label is gone, and all is saved', js('tab.state.labels.length') == n and filed(key) == f'Old {late} wat bigm' and not js('tab.dirty') and there()[0] == where)
                b.key('Escape')
                self.quiet()
                self.ok('leaving the field is no change', not js('tab.dirty') and js('document.activeElement.id') == 'view')
                b.key('z', CTRL)
                self.ok('undo takes back what came after the first save', text(key) == f'Old {late} m')
                b.key('y', CTRL)
            b.click(self.middle(i))
            self.quiet()                                  # the banner's panel has such a field too
            self.field('Size in %')
            b.key('a', CTRL)
            b.type('12')
            b.key('s', CTRL)
            b.type('x')
            b.key('Backspace')
            b.type('0')
            self.wait('!tab.saving', 'saved')
            self.ok('a number goes on too', there()[:2] == ['Size in %', '120'] and self.label(i))
            b.key('Escape')
            self.ok('and counts', self.label(i)['look']['size'] == 1.2)
            self.saving()
            n = js('tab.state.labels.length')
            b.key('t')
            b.click(self.at('[1500, 1850]'))
            self.wait("!$('typing').hidden", 'a new label')
            b.key('s', CTRL)
            slowly('Wells<')
            self.wait('!tab.saving', 'saved')
            self.ok('a new label that has no text yet at Ctrl+S', there()[:2] == ['typing', 'Well'] and js('tab.state.labels.length') == n + 1)
            b.key('s', CTRL)
            slowly('s')
            self.wait('!tab.saving', 'saved')
            new = js('tab.sel[0].slice(6)')
            self.ok(f'it is saved, and typing goes on: {new}', filed(f'label:{new}') == 'Well' and there()[1] == 'Wells')
            b.key('Escape')
            self.quiet()
            b.key('Delete')
            self.ok('and it can be removed', js('tab.state.labels.length') == n)
            self.saving()
        js('window.fetch = slow')
        b.click(self.middle(i))
        self.field('Text')
        b.type('x')
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins')
        while js('!!tab.job'):
            slowly('y<')
        slowly('yy<')
        self.wait("$('notes').textContent.includes('is composed') || tab.before", 'composed')
        self.ok('a compose that ends leaves the field too', there()[0] == 'Text' and not js('tab.compare') and self.label(i))
        b.key('Escape')
        self.wait("$('notes').textContent.includes('is composed')", 'the note, once the field is left')
        js("commit(tab, {...tab.state, title: {}})")
        self.saving()

    def answers(self):
        """Nothing is lost while an answer is on its way, or when the files change during a compose, or another window writes."""
        b, js = self.b, self.js
        path = os.path.join(self.repo, 'zones/230/0/labels.json')

        def other(a, z):
            with open(path, encoding='utf-8') as fh:
                text = fh.read()
            assert a in text
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text.replace(a, z))
        self.saving()
        b.click(self.middle('place.manor'))
        b.key('ArrowLeft')
        js("window.slow = fetch; window.fetch = async (u, o) => { if (/rebase/.test(u)) await wait(1200); return slow(u, o); }")
        other('Guard Dog', 'Watchdog')
        b.key('s', CTRL)
        self.button('Put my changes on the new files')
        self.wait("document.querySelector('dialog[open]')?.textContent.includes('One moment')", 'nothing can be changed until the answer is there')
        was = js('JSON.stringify(tab.state)')
        b.key('Escape')
        b.key('ArrowLeft')
        self.ok('no key does anything meanwhile', js('JSON.stringify(tab.state)') == was)
        self.wait("!document.querySelector('dialog[open]')", 'then it goes on')
        js('window.fetch = slow')
        self.ok('on the new files', 'Watchdog' in self.label('place.watchdog-alley')['label']['text'])
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins')
        other('Watchdog', 'Guard Dog')
        b.click(self.middle('place.manor'))
        b.key('ArrowLeft', SHIFT)
        mine = self.label('place.manor')
        self.wait("!!document.querySelector('dialog[open]')", 'files that changed during a compose: a question', 60)
        self.button('Put my changes on the new files')
        self.wait("!document.querySelector('dialog[open]') && /Guard Dog/.test(entry(tab, 'place.watchdog-alley').label.text)", 'the new files')
        self.ok('both are there', 'Guard Dog' in self.label('place.watchdog-alley')['label']['text'] and self.label('place.manor')['label'] == mine['label'])
        self.wait('!tab.touched && !tab.keeping && tab.hasDraft', 'the draft')
        js("""call('GET', '/api/map/230/0').then(d => call('PUT', '/api/draft/230/0', {state: d.draft.state, base: d.draft.base, by: 'other', n: 1, over: d.draft.rev}))""")
        b.key('ArrowLeft')
        self.wait("document.querySelector('dialog[open]')?.textContent.includes('another window')", 'another window wrote the draft: a question')
        self.shot('other-window')
        self.button('Go on here')
        self.wait('!tab.touched && !tab.keeping', 'the draft is this window\'s again')
        self.ok('with what this window has', self.draft('230/0')['by'] == js('WINDOW') and self.label('place.manor') in self.draft('230/0')['state']['labels'])
        js("""call('GET', '/api/map/230/0').then(d => call('PUT', '/api/draft/230/0', {state: d.base.state, base: d.base, by: 'other', n: 2, over: d.draft.rev}))""")
        self.saving()
        self.ok('a save leaves the draft of another window', self.draft('230/0')['by'] == 'other' and not js("!!document.querySelector('dialog[open]')"))
        b.key('ArrowLeft')
        self.button('Go on here')
        self.wait('!tab.touched && !tab.keeping', 'the draft is this window\'s again')
        self.saving()
        self.ok('and its own is put away', self.draft('230/0') is None)

    # ---- the second half: snapping, several at once, arrows, title and compass, and what goes wrong

    def box(self, i):
        return self.js(f"boxNow(tab, 'label:{i}')")

    def undone(self, n):
        """Undo until there are `n` steps again."""
        while self.js('tab.undo.length') > n:
            self.b.key('z', CTRL)
        self.quiet()

    def snapping(self):
        b, js = self.b, self.js
        b.key('0')
        b.key('Escape')
        n, i = js('tab.undo.length'), 'place.squire-alley'
        z, box, other = js('tab.view.z'), self.box(i), self.box('place.lion-square')
        p = self.middle(i)
        b.drag(p, [p[0] + (other[0] - box[0]) * z + .4, p[1] + 30], hold=lambda: (self.ok('guide lines', js('gesture.lines.length') > 0), self.shot('snapping')))
        self.quiet()
        edges = lambda v: (v[0], (v[0] + v[2]) / 2, v[2])
        self.ok('it stops where an edge or the middle meets one of another label', min(abs(p - q) for p, q in zip(edges(self.box(i)), edges(other))) < .1)
        self.undone(n)
        b.key('s')
        b.drag(p, [p[0] + round((other[0] - box[0]) * z) + 3, p[1] + 30])
        self.quiet()
        self.ok('S: snapping is off', not js('snaps') and min(abs(p - q) for p, q in zip(edges(self.box(i)), edges(other))) > 2)
        self.undone(n)
        b.key('s')
        b.click(self.middle(i))
        js('tab.view = {z: 1, x: -900, y: -600}, paintView()')
        p = self.at('[1024, 1024]')
        c = self.middle(i)
        b.drag(c, p)
        self.quiet()
        g = self.box(i)
        self.ok(f'the middle of the map: {g}', abs(g[0] + g[2] - 2048) < .2 and abs(g[1] + g[3] - 2048) < .2)
        self.undone(n)
        b.key('0')

    def several(self):
        b, js = self.b, self.js
        b.key('Escape')
        n = js('tab.undo.length')
        three = ['place.lion-square', 'place.squire-alley', 'place.cavalry-way']
        a = js(f"round({json.dumps(three)}.map(i => boxNow(tab, 'label:' + i)))")
        b.drag(self.at(f'[{a[2] + 20}, {a[1] - 20}]'), self.at(f'[{a[0] - 8}, {a[3] + 8}]'), hold=lambda: self.shot('frame'))
        got = js('tab.sel')
        self.ok(f'a frame selects {got}', {f'label:{i}' for i in three} <= set(got))
        for key in [k for k in got if k[6:] not in three]:
            b.click(self.middle(key[6:]), mods=SHIFT)
        self.ok('Shift+click takes one out', sorted(js('tab.sel')) == sorted(f'label:{i}' for i in three))
        self.shot('several')
        before = {i: self.label(i) for i in three}
        self.button('Left edges in one line')
        self.quiet()
        x = [self.box(i)[0] for i in three]
        self.ok('left edges in one line', max(x) - min(x) < .1)
        self.ok('the one that did not move is as it was', sum(self.label(i) == before[i] for i in three) == 1)
        self.button('Left edges in one line')
        self.quiet()
        self.ok('once more changes nothing', js('tab.undo.length') == n + 1)
        self.button('The same space between them, from top to bottom')
        self.quiet()
        rows = sorted((self.box(i) for i in three), key=lambda v: v[1] + v[3])
        gaps = [q[1] - p[3] for p, q in zip(rows, rows[1:])]
        self.ok(f'the same space between them: {gaps}', max(gaps) - min(gaps) < .1)
        self.ok('one step each', js('tab.undo.length') == n + 2)
        was = [self.middle(i) for i in three]
        b.drag(was[0], [was[0][0] - 40, was[0][1] + 25], mods=CTRL)
        self.quiet()
        now = [self.middle(i) for i in three]
        self.ok('they move together', all(abs(q[0] - p[0] + 40) < 2 and abs(q[1] - p[1] - 25) < 2 for p, q in zip(was, now)))
        b.key('Delete')
        self.ok('and go together', not any(self.label(i) for i in three))
        self.undone(n)
        self.ok('undo brings all back', all(self.label(i) for i in three))

    def arrow(self):
        b, js = self.b, self.js
        b.key('Escape')
        n = js('tab.undo.length')
        e = next(e for e in js('tab.state.labels') if e.get('arrow') and e.get('style') != 'label.exit.residential')
        i = e['id']
        b.click(self.middle(i))
        for _ in range(3):
            b.wheel(self.middle(i), -240)
        self.shot('arrow')
        a, t = self.handle('start'), self.middle(i)
        b.drag(self.handle('tip'), [a[0] + 260, a[1] - 260], mods=SHIFT)
        self.quiet()
        now = self.label(i)
        self.ok(f'the tip turns and lengthens the arrow: {now["arrow"]}', now['arrow']['angle'] == 315 and now['arrow']['gap'] == e['arrow']['gap'] and now['arrow']['length'] != e['arrow']['length'])
        end = now['arrow']['gap'] + now['arrow']['length']
        p = self.handle('tail')
        b.drag(p, [p[0] + 20, p[1] - 20])
        self.quiet()
        now = self.label(i)
        self.ok('the tail changes the gap, the tip stays', now['arrow']['gap'] > e['arrow']['gap'] and abs(now['arrow']['gap'] + now['arrow']['length'] - end) < .1)
        p = self.handle('start')
        b.drag(p, [p[0] - 40, p[1] + 10], mods=CTRL)
        self.quiet()
        d = self.middle(i)
        self.ok('the arrow moves, the text stays', self.label(i)['anchor'] != e['anchor'] and abs(t[0] - d[0]) < 1.5 and abs(t[1] - d[1]) < 1.5)
        self.shot('arrow-changed')
        self.undone(n)
        b.key('0')

    def title(self):
        b, js = self.b, self.js
        b.key('Escape')
        for k in ('title', 'compass'):
            spot = lambda: self.at(f"centre(KINDS.{k}.geom(tab))")
            p, at = spot(), js(f'KINDS.{k}.geom(tab).at')
            b.click(p)
            self.ok(f'the {k} is selected', js('tab.sel') == [f'{k}:'])
            if k == 'compass':
                b.drag(p, [p[0] - 60, p[1] - 25], hold=lambda: self.shot('compass-snaps'))
                self.quiet()
                here = js('tab.state.compass.at')
                self.ok(f'the compass stops at a crossing of the grid: {here}', here != at and all((v - 64) % 128 == 0 for v in here))
                b.key('z', CTRL)
                self.quiet()
                n = js('tab.undo.length')
                b.drag(p, [p[0] - 8, p[1] - 5])
                self.quiet()
                self.ok('a compass that snaps back to where it was is no change', js('tab.undo.length') == n and js('tab.state.compass') == {})
            b.drag(p, [p[0] - 30, p[1] - 14 if k == 'compass' else p[1] + 20], mods=CTRL)
            self.quiet()
            self.ok(f'the {k} moves freely with Ctrl', abs((at[0] - js(f'tab.state.{k}.at[0]')) * js('tab.view.z') - 30) < 2)
            h = self.at(f"KINDS.{k}.handles(tab)[2].p")
            b.drag(h, [h[0] - 25, h[1] - 12])
            self.quiet()
            self.ok(f'and gets smaller: {js(f"tab.state.{k}.size")}', .5 < js(f'tab.state.{k}.size') < 1)
        self.shot('title-compass')
        b.click(self.at('centre(KINDS.title.geom(tab))'))
        for name, text in (('Name', 'Sandy'), ('Line below', 'The lower town')):
            b.click(self.wait(f"(() => {{ const r = document.querySelector('#panel input[aria-label=\"{name}\"]')?.getBoundingClientRect(); return r && [r.left + 20, r.top + 8]; }})()", f'the field {name}'))
            self.ok(f'the automatic text is the hint of {name}', js('document.activeElement.placeholder') == {'Name': "Southern San d'Oria", 'Line below': 'none'}[name])
            b.type(text)
            b.key('Enter')
        self.quiet()
        self.ok('the texts of the banner', js("/Sandy/i.test(drawn.get(tab.state.title).svg) && /The lower town/.test(drawn.get(tab.state.title).svg)"))
        self.shot('title-texts')
        want = js('({title: tab.state.title, compass: tab.state.compass})')
        self.composing()
        for k in want:
            self.ok(f'{k}.json has it by hand', self.file('230/0', f'{k}.json')['by_hand'] == want[k])
        with open(os.path.join(self.repo, 'zones/230/0/compass.json'), encoding='utf-8') as fh:
            rose = fh.read()
        b.click(self.at('centre(KINDS.title.geom(tab))'))
        b.key('ArrowDown', SHIFT)
        self.composing()
        with open(os.path.join(self.repo, 'zones/230/0/compass.json'), encoding='utf-8') as fh:
            self.ok('a banner that moves leaves compass.json as it was, after the compose too', fh.read() == rose)
        diff = js('''(async () => { const px = async url => { const i = new Image(); i.src = url; await i.decode(); const c = document.createElement('canvas'); c.width = c.height = 1024;
            const x = c.getContext('2d'); x.drawImage(i, 0, 0, 1024, 1024); return x; };
            const whole = await px(tab.doc.pics.whole), page = await px(tab.result.after), before = await px(tab.result.before), out = {};
            for (const k of ['title', 'compass']) { const b = tab.shown[k].d.box.map(v => Math.round(v / 2)), of = x => x.getImageData(b[0], b[1], b[2] - b[0], b[3] - b[1]).data;
              const far = (p, q) => p.reduce((n, v, i) => n + Math.abs(v - q[i]), 0) / p.length; out[k] = [far(of(page), of(before)), far(of(page), of(whole))]; }
            return out; })()''')
        self.ok(f'the composed picture: another banner, the same compass: {diff}', diff['title'][0] > 4 * diff['compass'][0] and diff['title'][1] < 3)
        self.shot('title-composed')
        self.quiet()
        b.click(self.at('centre(KINDS.title.geom(tab))'))
        self.button('Hide it')
        self.quiet()
        self.ok('the title is hidden', js("tab.state.title.hidden && !KINDS.title.geom(tab) && !tab.stage.nodes.get('=title').innerHTML"))
        b.click(self.at('centre(KINDS.compass.geom(tab))'))
        self.button('Automatic again')
        self.quiet()
        self.ok('the compass is where it was', js('KINDS.compass.geom(tab).at') == self.file('230/0', 'compass.json')['generated']['at'])
        self.saving()
        self.ok('both are so in the files', self.file('230/0', 'title.json')['by_hand'].get('hidden') is True and self.file('230/0', 'compass.json')['by_hand'] == {})
        b.key('Escape')
        self.shot('title-hidden')
        self.button('Banner: put it on the map')
        self.quiet()
        self.ok('the title is back', js('!!KINDS.title.geom(tab)'))
        self.button('Automatic again')
        self.quiet()
        self.ok('all automatic', js('KINDS.title.geom(tab).at') == self.file('230/0', 'title.json')['generated']['at'])
        self.saving()

    def slowly(self):
        """A banner and a compass that nobody has moved yet stay under the mouse, also when the server draws them during the drag; and
        what is typed when the first draft of a map is kept goes on."""
        b, js = self.b, self.js
        for key, side in (('230/0', 'center'), ('245/0', 'left')):
            if key == '245/0':
                self.open('245', key)
            b.key('Escape')
            z = js('tab.view.z')
            for k in ('title', 'compass'):
                self.ok(f'{key}: the {k} has no place by hand', js(f'!tab.state.{k}.at'))
                box = lambda: js(f'KINDS.{k}.geom(tab).box')
                p, was, seen = self.at(f'centre(KINDS.{k}.geom(tab))'), box(), []
                b.drag(p, [p[0] - 30, p[1] + 20], mods=CTRL, pause=.15, hold=lambda: seen.append(box()))
                self.quiet()
                off = [abs(q[i] - was[i] - (-30, 20)[i % 2] / z) for q in (*seen, box()) for i in range(4)]
                self.ok(f'{key}: the {k} is where the mouse has it, within {max(off):.1f} px', max(off) < 2)
                if k == 'title':
                    self.ok('with the side that it was set by', js('tab.state.title.align') == side)
                    self.shot(f'banner-{side}')
                b.key('z', CTRL)
                self.quiet()
                self.ok('and undone', box() == was and not js('tab.dirty'))
                sizes = []
                for pause in (.012, .15):
                    b.click(p)
                    h = self.at(f'KINDS.{k}.handles(tab)[2].p')
                    b.drag(h, [h[0] - 20, h[1] - 8], pause=pause)
                    self.quiet()
                    sizes.append((js(f'tab.state.{k}.size'), box()))
                    b.key('z', CTRL)
                    self.quiet()
                self.ok(f'{key}: a corner of the {k}, fast and slowly: {[v for v, _ in sizes]}', sizes[0] == sizes[1] and sizes[0][0] < 1)
                if side == 'left' and k == 'title':
                    self.ok('its left edge stays', abs(sizes[0][1][0] - was[0]) < 2)
                b.click(p)
                b.key('ArrowRight')
                self.quiet()
                self.ok('an arrow key moves it by 1 px', max(abs(q - w - (1, 0)[i % 2]) for i, (q, w) in enumerate(zip(box(), was))) < .1)
                b.key('z', CTRL)
                self.quiet()
        self.wait('!tab.touched && !tab.keeping && !tab.hasDraft', 'no draft')
        i = 'shop.gems'
        b.click(self.middle(i))
        old = self.label(i)
        self.field('Text')
        b.key('a', CTRL)
        b.type('One')
        self.wait("$('kept').textContent.includes('Draft kept') && START.drafts.some(d => d.map === '245/0')", 'the first draft of the map')
        time.sleep(.3)
        b.type(' and two')
        self.ok('typing goes on when the first draft is kept', self.label(i)['label']['text'] == 'One and two' and js("document.querySelector('#panel textarea').value") == 'One and two')
        for _ in 'One and two':
            b.key('Backspace')
        self.ok('the field is empty', js("document.activeElement.value") == '')
        b.key('Escape')
        self.quiet()
        self.ok('a text that was emptied is as before', self.label(i) == old and js("document.querySelector('#panel textarea').value") == old['label']['text'] and not js('tab.dirty'))
        self.wait('!tab.touched && !tab.keeping', 'no draft')
        b.click(js("(() => { const r = [...document.querySelectorAll('.tab.sel .x')].at(-1).getBoundingClientRect(); return [r.left + 8, r.top + 8]; })()"))
        self.wait("tab.map !== '245/0'", 'the tab is closed')
        self.open('230', '230/0')

    def line(self):
        """The banner: a double click and Enter begin with its name; its automatic line goes and comes back with a click; a name that is too long."""
        b, js = self.b, self.js
        js("openMap('151/1')")
        self.wait("tab.map === '151/1' && !!tab.state", '151/1 opens', 60)
        self.quiet()
        there = lambda: js("/Map #1/.test(drawn.get(tab.state.title).svg)")
        self.ok('the banner has its automatic line', there())
        p = self.at('centre(KINDS.title.geom(tab))')
        name = lambda: js("document.activeElement.getAttribute('aria-label')") == 'Name'
        b.click(p, clicks=2)
        self.ok('a double click on the banner goes to its name', name())
        b.key('Escape')
        b.key('Enter')
        self.ok('and Enter', name())
        b.key('Escape')
        b.mouse('Moved', [p[0] + 1, p[1]])
        self.ok('which the hint says', js("$('hint').textContent.includes('Double click')"))
        b.mouse('Moved', self.at('centre(KINDS.compass.geom(tab))'))
        self.ok('and not of the compass', not js("$('hint').textContent.includes('Double click')"))
        self.button('No line')
        self.quiet()
        self.ok('the line is off', js('tab.state.title') == {'line': ''} and not there())
        self.shot('no-line')
        self.saving()
        self.ok('also in the file', self.file('151/1', 'title.json')['by_hand'] == {'line': ''})
        self.button('Line below: automatic')
        self.quiet()
        self.ok('and automatic again', js('tab.state.title') == {} and there())
        self.saving()
        self.field('Name')
        b.type('The longest name that anybody ever gave to a castle of the Yagudo, with all its towers and all its stairs')
        self.wait("[...document.querySelectorAll('#panel p')].some(p => !p.hidden && p.textContent.includes('wider than the map'))", 'a banner that is wider than the map says so')
        self.shot('long-name')
        b.key('a', CTRL)
        b.key('Backspace')
        b.key('Escape')
        self.quiet()
        self.ok('a short one does not', js("![...document.querySelectorAll('#panel p')].some(p => !p.hidden && p.textContent.includes('wider than the map'))") and not js('tab.dirty'))
        js("openMap('230/0')")
        self.quiet()

    def exits(self):
        """An arrow of an exit goes and comes on its own; the name stays."""
        b, js = self.b, self.js
        b.key('Escape')
        n, box = js('tab.undo.length'), lambda i: self.box(i)
        near = lambda p, q: max(abs(v - w) for v, w in zip(p, q)) < 1
        i = 'exit.zone_line:z6e2'
        b.click(self.middle(i))
        e, was = self.label(i), box(i)
        self.button('Remove the arrow')
        self.quiet()
        self.ok('the arrow is gone, the name stays', self.label(i) == {k: v for k, v in e.items() if k != 'arrow'} and near(box(i), was) and not js(f"drawn.get(entry(tab, '{i}')).arrow"))
        self.button('Add an arrow')
        self.quiet()
        now = self.label(i)['arrow']
        self.ok(f'an arrow again, much as it was: {now}', near(box(i), was) and all(abs(now[k] - e['arrow'][k]) < 6 for k in now))
        self.undone(n)
        js(f"""commit(tab, change(tab.state, '{i}', e => ({{...without(e, 'arrow'), anchor: {{map: [500, 1500]}}, label: {{text: 'West', offset: [0, 0]}}}})), ['label:{i}'])""")
        self.quiet()
        was = box(i)
        self.button('Add an arrow')
        self.quiet()
        ends, now = js(f"drawn.get(entry(tab, '{i}')).arrow_ends"), box(i)
        self.ok(f'a name that lies on its exit stays, with the arrow towards it: {ends}, {now}', near(now, was) and ends[0][1] < ends[1][1] < now[1] and now[0] < ends[1][0] < now[2])
        self.shot('exit-arrow')
        self.undone(n)

    def back(self):
        """What is removed and brought back is exactly as it was."""
        b, js = self.b, self.js
        self.ok('nothing is changed', not js('tab.dirty'))
        ids = ['place.lion-square', 'exit.zone_line:z6e2', 'place.squire-alley']
        order = js('tab.state.labels.map(e => e.id)')
        for saved in (False, True):
            for i in ids:
                b.click(self.middle(i))
                b.key('Delete')
            if saved:
                self.saving()
            for _ in ids:
                b.key('Escape')
                self.button('Put it on the map again')
            self.quiet()
            self.ok('back where they stood in the list' + ', after a save too' * saved, js('tab.state.labels.map(e => e.id)') == order)
            if not saved:
                self.ok('and nothing is changed', not js('tab.dirty'))
        self.saving()
        self.ok('and the file is as in git', not subprocess.run(['git', '-C', self.repo, 'status', '--porcelain', '--', 'zones/230/0/labels.json'], stdout=subprocess.PIPE).stdout)

    def under(self):
        """A label under an empty corner of the compass can be clicked; and nothing is dropped off the map."""
        b, js = self.b, self.js
        n, i = js('tab.undo.length'), 'place.lion-square'
        js(f"(b => commit(tab, change(tab.state, '{i}', e => ({{...e, anchor: {{map: [b[0] + 20, b[1] + 20]}}}})), []))(KINDS.compass.geom(tab).box)")
        self.quiet()
        b.click(self.middle(i))
        self.ok('a label under a corner of the compass', js('tab.sel') == [f'label:{i}'])
        b.click(self.at('centre(KINDS.compass.geom(tab))'))
        self.ok('and the compass', js('tab.sel') == ['compass:'])
        for key in (f'label:{i}', 'title:'):
            p = self.at(f"centre((([K, id]) => K.geom(tab, id))(kindOf('{key}')))")
            b.click(p)
            b.drag(p, [60, 400] if key == 'title:' else [p[0], 762], mods=CTRL)
            self.quiet()
            c = js(f"(b => [(b[0] + b[2]) / 2, (b[1] + b[3]) / 2])(boxNow(tab, '{key}'))")
            self.ok(f'the middle stays on the map: {c}', all(-.1 <= v <= 2048.1 for v in c))
        self.undone(n)

    def numbers(self):
        b, js = self.b, self.js
        i = 'exit.zone_line:z6e2'
        b.key('Escape')
        b.click(self.middle(i))
        e, n = self.label(i), js('tab.undo.length')
        for name in ('Widest line in px', 'Turned by, in degrees', 'Size in %'):
            self.field(name)
            b.key('a', CTRL)
            b.type('abc')
            b.key('Escape')
            self.quiet()
            self.ok(f'letters in "{name}" change nothing, Esc leaves it', self.label(i) == e and js('tab.undo.length') == n and js("document.activeElement.id") == 'view' and js('tab.sel') == [f'label:{i}'] and js(f"document.querySelector('#panel [aria-label=\"{name}\"]').value") != 'abc')
        self.field('Widest line in px')
        b.key('a', CTRL)
        b.type('300')
        b.key('Escape')
        self.ok('a number counts', self.label(i)['label']['wrap'] == 300)
        self.undone(n)

    def many(self):
        """More tabs than fit: the row moves, the open one shows, the names can be read."""
        b, js = self.b, self.js
        js("START.maps.slice(0, 14).forEach(m => tabs.some(t => t.map === m.map) || tabs.push(newTab(m.map))), openMap(tabs.at(-1).map)")
        self.wait('!!tab.state', 'the last one opens', 60)
        seen = lambda: js("(([r, l]) => r.left >= l.left - 1 && r.right <= l.right + 1)([document.querySelector('.tab.sel'), $('tablist')].map(e => e.getBoundingClientRect()))")
        self.ok('the active tab shows', seen() and js("$('tablist').scrollWidth > $('tablist').clientWidth"))
        self.ok('the names are whole', js("[...document.querySelectorAll('.tab')].every(e => e.offsetWidth >= 249 || e.children[0].scrollWidth <= e.children[0].clientWidth)"))
        self.shot('many-tabs')
        for _ in range(12):
            b.wheel(self.tab_at(js("Math.max(0, [...document.querySelectorAll('.tab')].findIndex(e => e.getBoundingClientRect().left >= 0))")), -300)
        self.wait("$('tablist').scrollLeft === 0", 'the wheel moves the row')
        b.click(self.tab_at(0))
        self.wait("tab === tabs[0] && !!tab.state", 'the first one')
        js("(keep => { tabs = tabs.filter(t => keep.includes(t.map)); keepTabs(); openMap('230/0'); paintTabs(); })(['230/0'])")
        self.quiet()

    def composing(self):
        self.b.key('s', CTRL | SHIFT)
        self.wait('!tab.saving && !tab.job && !tab.dirty && tab.compare', 'saved and composed', 120)
        self.b.key('Escape')

    def saving(self):
        self.b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')

    def fields(self):
        b, js = self.b, self.js
        i = 'place.manor'
        b.click(self.middle(i))
        self.quiet()
        e, n = self.label(i), js('tab.undo.length')
        b.click(js("(() => { const r = document.querySelector('#panel textarea').getBoundingClientRect(); return [r.left + 30, r.top + 12]; })()"))
        for k in ('ArrowLeft', 'ArrowDown', 'ArrowRight'):
            b.key(k)
        b.type('x')
        for k in ('Delete', 's', 't', 'v'):
            b.key(k)
        now = self.label(i)
        self.ok('keys in a field go to the field', now['anchor'] == e['anchor'] and now['label']['offset'] == e['label']['offset'] and now['label']['text'] != e['label']['text'] and js('snaps') and js('tool') == 'select')
        b.key('Escape')
        self.quiet()
        self.ok('one step for all that was typed', js('tab.undo.length') == n + 1)
        b.key('z', CTRL)
        self.ok('and undone', self.label(i) == e)
        self.field('Opacity in %')
        b.key('a', CTRL)
        b.type('40')
        b.key('Enter')
        self.quiet()
        self.ok('a number typed', self.label(i)['look']['opacity'] == .4)
        b.key('z', CTRL)

    def leaving(self):
        """A page that is closed right after a change; and one whose files changed while it was away."""
        b, js = self.b, self.js
        i = 'place.manor'
        b.click(self.middle(i))
        b.key('ArrowRight', SHIFT)
        want = self.label(i)
        b.call('Page.navigate', url='about:blank')
        time.sleep(1)                                      # it is in the draft by now, or set aside in the browser until the page is back
        file = os.path.join(self.repo, 'zones/230/0/labels.json')
        with open(file, encoding='utf-8') as fh:
            text = fh.read()
        with open(file, 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text.replace('Watchdog', 'Guard Dog'))
        b.call('Page.navigate', url=self.server.url)
        self.wait("typeof tab !== 'undefined' && !!tab?.state && !!document.querySelector('dialog[open]')", 'the files changed while the page was away: a question', 20)
        self.shot('behind-at-start')
        self.button('Keep looking at my changes as they are')
        self.quiet()
        self.ok('a change right before the page is closed is back', self.label(i) == want)
        self.ok('the draft is shown', 'Watchdog' in self.label('place.watchdog-alley')['label']['text'])
        b.key('s', CTRL)
        self.wait("!!document.querySelector('dialog[open]')", 'saving asks again')
        self.button('Drop my changes and take the new files')
        self.wait('!tab.dirty', 'the files as they are')
        self.quiet()
        self.ok('the new files', self.label(i) != want and 'Guard Dog' in self.label('place.watchdog-alley')['label']['text'])
        old = os.path.join(self.repo, 'build/edit/drafts/old')
        self.ok('the dropped draft is kept', any(want in json.load(open(os.path.join(old, f), encoding='utf-8'))['state']['labels'] for f in os.listdir(old)))

    def closed(self):
        """The page goes away at once after a change, and nothing or not all of it reaches the server."""
        b, js = self.b, self.js
        i = 'place.manor'
        never = 'new Promise(() => {})'

        def again():
            b.call('Page.navigate', url='about:blank')
            time.sleep(.3)
            b.call('Page.navigate', url=self.server.url)
            self.wait("typeof tab !== 'undefined' && tab?.map === '230/0' && !!tab.state", 'the page', 20)
            self.quiet()

        def clean():
            js('commit(tab, tab.base.state)')
            self.wait('!tab.dirty && !tab.hasDraft && !tab.touched && !aside.maps().length', 'no draft')

        def nudge():
            b.key('Escape')
            b.click(self.middle(i))
            b.key('ArrowRight', SHIFT)
            return self.label(i)

        def drawn_and_there(what, want):
            self.ok(what, js('tab.dirty') and self.label(i) == want and not js("!!document.querySelector('dialog[open]')"))
            self.wait('!tab.keeping && !aside.maps().length', 'nothing is left in the browser')
            self.ok('and it is in the draft', want in self.draft('230/0')['state']['labels'])
        clean()
        js("""commit(tab, {...tab.state, labels: [...tab.state.labels, ...Array.from({length: 40}, (_, n) => ({id: 'place.long-' + n, type: 'door', anchor: {map: [100 + 40 * n, 1900]},
            label: {text: 'x', align: 'center'}, note: 'long '.repeat(500)}))]})""")
        self.quiet()
        self.wait('!tab.touched && !tab.keeping', 'the large draft')
        self.ok('a draft of more than 60,000 bytes', js('JSON.stringify(tab.state).length') > 60000)
        want = nudge()
        again()
        drawn_and_there('a large draft, changed right before the page is closed', want)
        clean()
        js(f"window.real = fetch; window.fetch = (u, o) => /draft/.test(u) ? {never} : real(u, o)")
        nudge()
        self.wait('tab.keeping', 'a request that never arrives is on its way')
        again()
        self.ok('what was on its way is there', js('tab.dirty'))
        clean()
        js(f"window.real = fetch; window.fetch = (u, o) => /draft/.test(u) ? {never} : real(u, o)")
        want = nudge()
        again()
        drawn_and_there('nothing of a closed page arrived', want)
        clean()
        js(f"window.real = fetch; window.fetch = (u, o) => /api.save/.test(u) ? {never} : real(u, o)")
        want = nudge()
        b.key('s', CTRL)
        self.wait('!!tab.saving', 'saving')
        again()
        drawn_and_there('closed during a save that did not arrive', want)
        for more in (False, True):
            js(f"window.real = fetch; window.fetch = (u, o) => /api.save/.test(u) ? (real(u, o), {never}) : real(u, o)")
            want = nudge()
            b.key('s', CTRL)
            self.wait('!!tab.saving', 'saving')
            until(lambda: {k: v for k, v in self.saved('230/0', i).items() if k != 'by_hand'} == {k: v for k, v in want.items() if k != 'by_hand'}, 'the files have it')
            if more:
                want = nudge()
            again()
            if more:
                self.ok('closed during a save that arrived, with a change after it', js('tab.dirty') and self.label(i)['label'] == want['label'] and not js("!!document.querySelector('dialog[open]')"))
                self.saving()
                self.ok('and that can be saved', self.saved('230/0', i)['label'] == want['label'])
            else:
                self.ok('closed during a save that arrived: saved, no question', self.label(i)['label'] == want['label'] and not js('tab.dirty') and not js("!!document.querySelector('dialog[open]')"))
                self.wait('!tab.hasDraft && !tab.keeping', 'no draft is left')
        js(f"window.real = fetch; window.fetch = (u, o) => /draft/.test(u) ? {never} : real(u, o)")
        want = nudge()
        b.call('Page.navigate', url='about:blank')
        path = os.path.join(self.repo, 'build/edit/drafts/230-0.json')
        with open(os.path.join(self.repo, 'zones/230/0/labels.json'), encoding='utf-8') as fh:
            labels = json.load(fh)
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump({'map': '230/0', 'at': '2026-12-27T13:13:00', 'by': 'other', 'n': 3, 'state': labels, 'base': {'files': {}, 'state': labels}}, fh)
        b.call('Page.navigate', url=self.server.url)
        self.wait("typeof tab !== 'undefined' && document.querySelector('dialog[open]')?.textContent.includes('Two windows')", 'another window kept a draft meanwhile: a question', 20)
        self.shot('two-windows')
        self.button('Take those of the window that was closed')
        self.wait('!!tab?.state', 'the page')
        self.quiet()
        drawn_and_there('the changes of the window that was closed', want)
        clean()

    def older(self):
        """A draft as the page of 16d79e47f wrote it, and one from before drafts had a window, still opens."""
        b, js = self.b, self.js
        for key in ({'by': '0a1b2c3d4e5f607182', 'n': 7}, {}):
            state = js('tab.base')['state']
            i = 'place.manor'
            state = {**state, 'labels': [{**{k: v for k, v in e.items() if k != 'by_hand'}, 'label': {**e['label'], 'text': 'An older draft'}, 'look': {'size': 1.3}} if e['id'] == i else e for e in state['labels']]}
            base = js('tab.base')
            b.call('Page.navigate', url='about:blank')
            with open(os.path.join(self.repo, 'build/edit/drafts/230-0.json'), 'w', encoding='utf-8') as fh:
                json.dump({'map': '230/0', 'at': '2026-12-27T13:13:00', **key, 'state': state, 'base': base}, fh)
            b.call('Page.navigate', url=self.server.url)
            self.wait("typeof tab !== 'undefined' && !!tab?.state", 'the page', 20)
            self.quiet()
            self.ok('an older draft opens', js('tab.dirty') and self.label(i)['label']['text'] == 'An older draft' and self.label(i)['look'] == {'size': 1.3})
            b.click(self.middle(i))
            b.key('ArrowRight')
            self.wait('!tab.touched && !tab.keeping', 'and goes on as a draft of this window')
            self.ok('it is this window\'s now', self.draft('230/0')['by'] == js('WINDOW'))
            b.key('z', CTRL)
            js("commit(tab, tab.base.state)")
            self.wait('!tab.dirty && !tab.hasDraft', 'the draft is put away')

    def stopped(self):
        b, js = self.b, self.js
        i = 'place.manor'
        self.wait('!START.drafts.some(d => d.map === tab.map)', 'the lists have come')
        self.server.stop()
        b.click(self.middle(i))
        b.key('ArrowLeft', SHIFT)
        want = self.label(i)
        self.wait("!!away && $('notes').textContent.includes('not running')", 'the page says that the editor does not run')
        self.shot('stopped')
        b.key('s', CTRL)
        self.wait('!tab.saving', 'saving gives up')
        self.ok('the change is still there', js('tab.dirty') and self.label(i) == want)
        self.server.start()
        self.wait('!away && !tab.touched && !tab.keeping', 'the draft is kept once the editor runs again', 20)
        self.quiet()
        self.saving()
        self.ok('and it can be saved', {k: v for k, v in self.saved('230/0', i).items() if k != 'by_hand'} == {k: v for k, v in want.items() if k != 'by_hand'})

    def asked(self):
        """`mg edit 104` while the editor runs and 104 is one of the tabs: its page shows that one."""
        self.open('104', '104/0')
        self.open('230', '230/0')
        self.ok('230 is shown', self.js('tab.map') == '230/0' and self.js("tabs.some(t => t.map === '104/0')"))
        subprocess.run([sys.executable, '-m', 'tools.mapgen', 'edit', '--no-browser', '104'], cwd=self.repo, check=True, stdout=subprocess.DEVNULL)
        for key in ('104/0', '230/0'):
            self.b.call('Page.reload')
            time.sleep(.2)
            self.wait(f"typeof tab !== 'undefined' && !!tab?.state && tab.map === '{key}'", f'{key} is shown', 20)
            self.quiet()
            if key == '104/0':
                self.b.click(self.tab_at(self.js("tabs.findIndex(t => t.map === '230/0')")))
                self.wait("tab.map === '230/0' && !!tab.state", 'back')
        self.ok('the map that was asked for is shown, once', True)

    def broken(self):
        b, js = self.b, self.js
        path = os.path.join(self.repo, 'zones/230/0/drawing.svg')
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text[:len(text) // 2])
        try:
            b.click(self.middle('place.manor'))
            b.key('ArrowRight')
            b.key('s', CTRL | SHIFT)
            self.wait("!tab.saving && !tab.job && !!document.querySelector('.note.bad')", 'a compose that fails says so', 60)
        finally:
            with open(path, 'w', encoding='utf-8') as fh:
                fh.write(text)
        self.shot('broken')
        self.ok('the labels are saved', not js('tab.dirty') and 'could not be composed' in js("$('notes').textContent"))
        self.button('Close this message')

    def sizes(self):
        self.b.size(2560, 1440)
        self.b.key('0')
        self.b.click(self.middle('place.manor'))
        self.shot('large')
        self.b.size(1536, 864, 1.25)
        self.b.key('0')
        self.shot('scaled')
        self.open('82', '82/0')
        self.wait('[...document.querySelectorAll("#stage img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)
        self.shot('alternate')
        self.b.size(1366, 768)
        self.b.key('?')
        self.shot('keys')
        self.ok('all keys are seen at once', self.js("(d => d.scrollHeight <= d.clientHeight)(document.querySelector('dialog[open]'))"))
        self.b.key('Escape')
        self.b.size(1100, 500)
        self.b.key('?')
        self.ok('in a small window they begin at the top', self.js("(d => d.scrollTop === 0 && d.scrollHeight > d.clientHeight)(document.querySelector('dialog[open]'))"))
        self.shot('keys-small')
        self.b.key('Escape')
        self.b.size(1366, 768)


    # ---- our map against another picture of it. All of these are made up: a cross on plain ground

    CROSS = 1300, 700                                    # where it is on our map, in px

    def made_up(self, size, at, ground):
        img = Image.new('RGB', (size, size), ground)
        for box in ((at[0] - 30, at[1] - 3, at[0] + 30, at[1] + 3), (at[0] - 3, at[1] - 30, at[0] + 3, at[1] + 30)):
            img.paste((255, 0, 255), tuple(round(v) for v in box))
        return img

    def others(self):
        """Hand-drawn maps of 230/0 and 14/1, whose frame is ours, a game map that is shifted, and a texture map of 230/0 alone."""
        from tools.mapgen import imgio
        from tools.mapgen.bundle import SETTINGS, Bundle
        b, js, path = self.b, self.js, os.path.join(self.repo, SETTINGS)
        self.was_settings = path, data_of(path)
        self.away = tempfile.mkdtemp(prefix='drive-edit-others-')
        folder = os.path.join(self.away, 'drawn')
        os.mkdir(folder)
        with open(path, 'w', encoding='utf-8') as fh:
            json.dump({'workDir': os.path.join(self.away, 'work'), 'handDrawnMaps': folder}, fh)
        x, y = self.CROSS
        self.made_up(2048, (x, y), (40, 120, 60)).save(os.path.join(folder, '230.png'))
        one = Bundle('14/1', self.repo).frame()           # the same place by the old addon's numbers of 14_1.png
        east, north = (x / 4 + one['record']['off_x']) / one['s'], -(y / 4 + one['record']['off_y']) / one['s']
        self.made_up(2048, (4 * (.8 * east + 2 * 231.773), 4 * (-.8 * north + 2 * 247.723)), (40, 120, 60)).save(os.path.join(folder, '14_1.png'))
        m = Bundle('230/0', self.repo)
        os.makedirs(m.cache)
        frame, shift = m.frame(), (16, -8)
        imgio.write_image(m.cache, 'gamemap', np.asarray(self.made_up(2048, (x + shift[0], y + shift[1]), (40, 60, 140))),
                          {'shift': {'px_2048': shift}, 'source': {'file_id': frame['record']['file_id']}})
        for name, ground in (('L0', (150, 110, 60)), ('full', (90, 90, 90))):
            imgio.write_image(m.cache, f'texturemap.{name}', np.asarray(self.made_up(2048, (x, y), ground)), {'px_per_yalm': frame['s'] * 4})
        js("localStorage.removeItem('edit.other')")
        b.key('d')
        self.wait('otherOn && !!tab.others && !!otherFloor(tab) && otherPic(otherFloor(tab)).there', 'the other picture')
        self.ok('D begins with the first picture that there is', js('other.kind') == 'game' and js("[...document.querySelectorAll('#panel .files button')].map(e => e.disabled)") == [False] * 4)

    def pixel(self, p):
        time.sleep(.3)
        return Image.open(io.BytesIO(base64.b64decode(self.b.call('Page.captureScreenshot', format='png')['data']))).convert('RGB').getpixel((round(p[0]), round(p[1])))

    def crossed(self, by=(0, 0)):
        """Whether the cross of the other picture is where our map has that place, moved on the screen by `by`."""
        p = self.at(json.dumps(self.CROSS))
        r, g, bl = self.pixel([p[0] + by[0], p[1] + by[1]])
        return r > 200 and g < 70 and bl > 200

    def half(self):
        return self.js("$('view').clientWidth / 2")

    def pick(self, name):
        self.button(name)
        self.wait('!asked && !!otherFloor(tab) && otherPic(otherFloor(tab)).there', f'the {name.lower()}')

    def others_side(self):
        b, js = self.b, self.js
        fit = js('tab.view.z')
        self.button('Side by side')
        self.wait('!asked && halved()', 'two halves')
        self.ok('the map fits its half', js('tab.view.z') < fit)
        self.ok('each half has its name', js("$('divider').textContent") == 'Our mapGame map' and not js("$('divider').hidden"))
        for name in ('Game map', 'Hand-drawn map', 'Texture map'):
            self.pick(name)
            self.ok(f'{name}: the same place is at the same spot of its half', self.crossed([self.half(), 0]))
        b.wheel(self.at(json.dumps(self.CROSS)), -400)
        p = self.at(json.dumps(self.CROSS))
        self.ok('also after zooming', self.crossed([self.half(), 0]))
        b.wheel([p[0] + self.half(), p[1]], -300)
        q = self.at(json.dumps(self.CROSS))
        self.ok('the wheel over the other half zooms to the place under the mouse', abs(q[0] - p[0]) < 2 and abs(q[1] - p[1]) < 2)
        b.drag([q[0] + self.half(), q[1]], [q[0] + self.half() - 60, q[1] + 40])
        now = self.at(json.dumps(self.CROSS))
        self.ok('a drag in the other half moves both', abs(now[0] - q[0] + 60) < 2 and abs(now[1] - q[1] - 40) < 2 and self.crossed([self.half(), 0]))
        b.mouse('Moved', [now[0] + 40, now[1] + 40])
        self.ok('a mark is at the same spot of the other half', js("!!$('over').querySelector('circle')"))
        self.shot('side')

    def others_wiper(self):
        b, js = self.b, self.js
        mid = js("toMap([viewWide() / 2, $('view').clientHeight / 2])")
        self.button('Wiper')
        self.wait('!asked && !halved()', 'the whole view')
        got = js("toMap([viewWide() / 2, $('view').clientHeight / 2])")
        self.ok('what was in the middle stays there', all(abs(a - c) < 2 for a, c in zip(mid, got)))
        b.key('0')
        x = js("$('divider').getBoundingClientRect().left + 12")
        p = self.at(json.dumps(self.CROSS))
        b.drag([x, 300], [p[0] - 80, 300])
        self.ok('right of the line is the other picture', self.crossed())
        b.drag([p[0] - 80, 300], [p[0] + 80, 300])
        self.ok('left of it ours', not self.crossed())
        self.button('With roofs')
        self.wait('otherPic(otherFloor(tab)).there', 'the other level')
        self.ok('another level', js('otherFloor(tab).id') == 'full')
        self.shot('wiper')

    def others_peek(self):
        b, js = self.b, self.js
        self.button('Peek')
        self.wait("!asked && other.mode === 'peek'", 'the whole view')
        self.ok('ours fills the view', js("$('divider').hidden") and not self.crossed())
        p, view = self.at(json.dumps(self.CROSS)), js('tab.view')
        was = js('tab.state')
        b.drag([p[0] - 200, p[1]], [p[0] + 30, p[1] + 20], hold=lambda: (self.ok('while the button is held, the circle shows the other', self.crossed()), self.shot('peek')))
        self.ok('then it is gone, and nothing moved', not self.crossed() and js('tab.view') == view and js('tab.state') == was)
        b.drag(p, [p[0] + 50, p[1]], button='middle')
        self.ok('the middle button moves the map', abs(js('tab.view.x') - view['x'] - 50) < 2)

    def others_elsewhere(self):
        b, js = self.b, self.js
        b.key('0')
        self.pick('Hand-drawn map')
        self.button('Wiper')
        split = js('other.split')
        self.open('14_1', '14/1')
        self.wait("!$('divider').hidden && !!otherFloor(tab) && otherPic(otherFloor(tab)).there", 'the hand-drawn map of 14/1', 30)
        now = js('[other.kind, other.mode, other.split]')
        self.ok(f'the picture, the way and the line are the same on another map: {now}', now == ['drawn', 'wiper', split])
        p = self.at(json.dumps(self.CROSS))
        x = js("$('divider').getBoundingClientRect().left + 12")
        b.drag([x, 300], [p[0] - 80, 300])
        self.ok('on a map with a frame of ours it lies on the same place too', self.crossed())
        self.ok('the game has no map of it', js("kindsOf(tab).find(k => k.id === 'game').why") and js("document.querySelector('#panel .files button').disabled"))
        self.shot('own-frame')
        self.open('82', '82/0')
        self.wait("!!tab.others && !!document.querySelector('.note')", 'the map without that picture says so')
        self.ok('ours alone is there', js("$('other').hidden && $('divider').hidden") and 'has no hand-drawn map here' in js("$('notes').textContent"))
        self.pick('Height map')
        self.ok('its height map is', not js("$('other').hidden"))
        self.shot('height')

    def others_gone(self):
        b, js = self.b, self.js
        b.key('Escape')
        self.ok('Esc goes back to the labels', not js('otherOn') and js("$('other').hidden && $('divider').hidden"))
        with open(self.was_settings[0], 'w', encoding='utf-8') as fh:       # the game may come from the main checkout's settings all the same
            json.dump({'workDir': os.path.join(self.away, 'none'), 'handDrawnMaps': os.path.join(self.away, 'none')}, fh)
        js("other.kind = 'drawn'")
        b.key('d')
        self.wait('!asked && !!tab.others && !!otherFloor(tab)', 'without the folders D begins with a picture that is there')
        self.ok('the hand-drawn map and the texture map are grey, each with its reason, and the height map is there',
                js("[...document.querySelectorAll('#panel .files button')].map(e => e.disabled && e.title.length > 20).slice(1)") == [True, True, False])
        b.key('d')
        self.ok('nothing was changed', js('tabs.every(t => !t.dirty)'))


    was_settings = None

    def settings_back(self):
        """local.settings.json as it was before `others`, also when a step failed."""
        if self.was_settings:
            path, data = self.was_settings
            if data is None:
                os.remove(path)
            else:
                with open(path, 'wb') as fh:
                    fh.write(data)
            shutil.rmtree(self.away, ignore_errors=True)


def main(what=Drive, doc=__doc__):
    p = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('checkout')
    p.add_argument('--part', type=int, choices=range(1, len(what.PARTS) + 1), help='only this part of the steps (default: all, one after the other)')
    p.add_argument('--shots', help='where the screenshots go (default: build/edit/shots of the checkout)')
    p.add_argument('--reset', action='store_true', help='put zones/ of the checkout back to git and clear its drafts, before and after')
    a = p.parse_args()
    repo = os.path.realpath(a.checkout)
    if repo == HERE:
        raise SystemExit('Not in the checkout that this is run from: give it a throwaway one')
    git = lambda *args: subprocess.run(['git', '-C', repo, *args], check=True, stdout=subprocess.PIPE, encoding='utf-8').stdout

    def reset():
        git('checkout', '-q', '--', 'zones')
        git('clean', '-fdq', 'zones')
        for n in ('drafts', 'open.json', 'work.json', 'github.json', 'sent.json'):
            path = os.path.join(repo, 'build/edit', n)
            shutil.rmtree(path) if os.path.isdir(path) else os.path.exists(path) and os.remove(path)
    if a.reset:
        reset()
    elif git('status', '--porcelain', '--', 'zones').strip():
        raise SystemExit(f'zones/ of {repo} has changes. With --reset they are thrown away')
    shots = a.shots or os.path.join(repo, 'build/edit/shots')
    os.makedirs(shots, exist_ok=True)
    parts, made = [a.part] if a.part else range(1, len(what.PARTS) + 1), 0
    for n in os.listdir(shots):
        if re.fullmatch(rf'[{"".join(map(str, parts))}]-\d\d-.*\.png', n):
            os.remove(os.path.join(shots, n))
    for part in parts:
        if part != parts[0]:
            reset()
        print(f'Part {part}', flush=True)
        server, drive = Server(repo), None
        try:
            drive = what(repo, server, shots, part)
            drive.run()
            made += drive.n
        finally:
            if drive:
                if sys.exc_info()[0]:
                    print('\n'.join(drive.b.errors))
                drive.b.close()
                drive.settings_back()
            server.stop()
    print(f'All steps {f"of part {a.part} " if a.part else ""}passed in {time.time() - T0:.0f} s. {made} screenshots in {shots}')
    if a.reset:
        reset()


T0 = time.time()
if __name__ == '__main__':
    main()
