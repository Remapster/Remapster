"""python -m tools.mapgen.tests.drive_edit CHECKOUT [--shots DIR] [--reset]: drives the page of `mg edit` in headless Chromium.

It opens maps of a throwaway checkout and does with the mouse and the keys what a person does: choose, zoom, drag, type, add, bend a line, remove,
undo, switch tabs, reload, save, compose. After each step it looks at the page's state, at what is drawn and at the files, and takes
screenshots. It needs `chromium` (or $CHROMIUM) and nothing beside Python: a small client of the DevTools protocol is below.

It changes zones/ of CHECKOUT, so give it one that nobody works in, with the maps 230/0, 104/0 and 82/0. With changes in zones/ it
refuses, unless `--reset` lets it put zones/ back to git and clear the drafts. It never touches the checkout that it is run from.
"""
import argparse
import base64
import contextlib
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

HERE = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
KEYS = {'Enter': 13, 'Escape': 27, 'Delete': 46, 'ArrowLeft': 37, 'ArrowUp': 38, 'ArrowRight': 39, 'ArrowDown': 40, ' ': 32}
ALT, CTRL, SHIFT = 1, 2, 8


class Browser:
    """A page of headless Chromium, by the DevTools protocol."""

    def __init__(self, width=1366, height=768, scale=1):
        self.tmp = tempfile.mkdtemp(prefix='drive-edit-')
        self.p = subprocess.Popen([os.environ.get('CHROMIUM') or shutil.which('chromium') or 'chrome', '--headless=new', '--remote-debugging-port=0', '--no-first-run',
                                   '--disable-extensions', f'--user-data-dir={self.tmp}', 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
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

    def click(self, p, clicks=1, mods=0):
        self.mouse('Moved', p, mods=mods)
        for n in range(1, clicks + 1):
            self.mouse('Pressed', p, clicks=n, mods=mods, buttons=1)
            self.mouse('Released', p, clicks=n, mods=mods)

    def drag(self, a, b, mods=0, button='left', steps=8, hold=None):
        bit = {'left': 1, 'middle': 4}[button]
        self.mouse('Moved', a, mods=mods)
        self.mouse('Pressed', a, button, mods=mods, buttons=bit)
        for i in range(1, steps + 1):
            self.mouse('Moved', [a[k] + (b[k] - a[k]) * i / steps for k in (0, 1)], button, mods=mods, buttons=bit)
            time.sleep(.012)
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
            self.call('Input.insertText', text=line)

    def shot(self, path):
        with open(path, 'wb') as fh:
            fh.write(base64.b64decode(self.call('Page.captureScreenshot', format='png')['data']))


def until(test, what, seconds=10):
    end = time.time() + seconds
    while time.time() < end:
        got = test()
        if got:
            return got
        time.sleep(.04)
    raise AssertionError(f'{what}: not within {seconds} s')


class Drive:
    """What a person does in the editor, and what is looked at after it."""

    def __init__(self, repo, url, shots):
        self.repo, self.url, self.shots, self.n, self.b = repo, url, shots, 0, Browser()
        self.js = self.b.js

    def ok(self, what, test):
        if not test:
            self.shot('failed')
            raise AssertionError(what)
        print(f'  {time.time() - T0:5.1f} s  {what}', flush=True)

    def shot(self, name):
        self.n += 1
        time.sleep(.3)
        self.b.shot(os.path.join(self.shots, f'{self.n:02d}-{name}.png'))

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
        find = f"""(() => {{ const root = document.querySelector('dialog[open]') || document, w = {json.dumps(words)};
            const e = [...root.querySelectorAll('button')].find(b => (b.querySelector('.name') || b).textContent.trim() === w || b.title.startsWith(w)); if (!e) return null;
            e.scrollIntoView({{block: 'nearest'}}); const r = e.getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }})()"""
        self.b.click(self.wait(find, f'a button "{words}"'))

    def file(self, key, name):
        with open(os.path.join(self.repo, 'zones', *key.split('/'), name), encoding='utf-8') as fh:
            return json.load(fh)

    def saved(self, key, i):
        return next((e for e in self.file(key, 'labels.json')['labels'] if e['id'] == i), None)

    # ---- the steps

    def run(self):
        b, js = self.b, self.js
        b.call('Page.navigate', url=self.url)
        self.wait("typeof START !== 'undefined' && START.maps.length > 0 && !!document.querySelector('#empty input')", 'the start page')
        self.shot('start')
        b.type('230')
        b.key('Enter')
        self.wait("tab?.map === '230/0' && !!tab.state", '230/0 opens', 30)
        self.quiet()
        self.ok('the map opens from the start page', js('tab.state.labels.length') >= 21)
        self.wait('[...document.querySelectorAll("#stage > img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)
        self.shot('map')

        i = 'place.victory-square'
        self.move(i)
        self.edit(i)
        self.look(i)
        self.leader()
        self.add()
        self.remove()
        self.tabs()
        self.save()
        self.compose()
        self.behind()
        self.sizes()
        b.errors = [e for e in b.errors if not (' 409 ' in e and '/api/save/' in e)]         # the question of `behind` begins with one
        self.ok('no error in the page' + ''.join('\n' + e for e in b.errors), not b.errors)

    def move(self, i):
        b, js = self.b, self.js
        was, p = self.label(i), self.middle(i)
        b.click(p)
        self.ok('a click selects', js('tab.sel') == [f'label:{i}'])
        z = js('tab.view.z')
        b.drag(p, [p[0] + 60, p[1] + 30], hold=lambda: self.shot('dragging'))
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

    def edit(self, i):
        b, js = self.b, self.js
        b.click(self.middle(i), clicks=2)
        self.wait("!$('typing').hidden", 'a double click opens the text')
        self.shot('typing')
        b.type('Victory\nSquare of San d’Oria')
        self.shot('typed')
        b.key('Enter', CTRL)
        self.quiet()
        self.ok('the text is changed', self.label(i)['label']['text'] == 'Victory\nSquare of San d’Oria' and js("$('typing').hidden"))
        self.ok('typing is one step', js('tab.undo.length') == 3)

    def look(self, i):
        b, js = self.b, self.js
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
        b.drag(p, [p[0] - 30, p[1] - 4])
        self.quiet()
        self.ok('another node', len(self.label(i)['leader']['points']) == 2)
        self.shot('nodes')
        b.click(self.handle('node', 0), mods=ALT)
        self.ok('Alt+click takes a node away', len(self.label(i)['leader']['points']) == 1)
        b.click(self.handle('node', 0))
        b.key('Delete')
        self.ok('and Delete too', self.label(i)['leader']['points'] == [])
        for words in ('With a corner', 'A ring', 'The right side'):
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
        self.wait('!tabs[0].job', 'compose ends', 60)
        self.ok('it ended well', js('tabs[0].result?.state') == 'done')
        self.button('Compare before and after')
        self.wait("tab.compare && document.querySelectorAll('#stage > img').length > 5 && [...document.querySelectorAll('#stage > img')].every(i => i.complete)", 'the two pictures', 20)
        time.sleep(.5)
        self.shot('compare')
        b.key('Escape')
        self.quiet()
        self.wait('[...document.querySelectorAll("#stage > img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)
        self.shot('after')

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

    def sizes(self):
        self.b.size(2560, 1440)
        self.b.key('0')
        self.b.click(self.middle('place.manor'))
        self.shot('large')
        self.b.size(1536, 864, 1.25)
        self.b.key('0')
        self.shot('scaled')
        self.open('82', '82/0')
        self.wait('[...document.querySelectorAll("#stage > img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)
        self.shot('alternate')
        self.b.key('?')
        self.shot('keys')


def main(what=Drive, doc=__doc__):
    p = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('checkout')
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
        for n in ('drafts', 'open.json'):
            path = os.path.join(repo, 'build/edit', n)
            shutil.rmtree(path) if os.path.isdir(path) else os.path.exists(path) and os.remove(path)
    if a.reset:
        reset()
    elif git('status', '--porcelain', '--', 'zones').strip():
        raise SystemExit(f'zones/ of {repo} has changes. With --reset they are thrown away')
    shots = a.shots or os.path.join(repo, 'build/edit/shots')
    os.makedirs(shots, exist_ok=True)
    for n in os.listdir(shots):
        if re.fullmatch(r'\d\d-.*\.png', n):
            os.remove(os.path.join(shots, n))
    server = subprocess.Popen([sys.executable, '-m', 'tools.mapgen', 'edit', '--no-browser', '--port', '0'], cwd=repo, stdout=subprocess.PIPE, encoding='utf-8')
    drive = None
    try:
        url = None
        while not url:
            line = server.stdout.readline()
            if not line:
                raise SystemExit('The server ended before it said its address')
            url = (re.search(r'http://127\.0\.0\.1:\d+/', line) or [None])[0]
        drive = what(repo, url, shots)
        drive.run()
        print(f'All steps passed in {time.time() - T0:.0f} s. {drive.n} screenshots in {shots}')
    finally:
        if drive:
            if sys.exc_info()[0]:
                print('\n'.join(drive.b.errors))
            drive.b.close()
        server.terminate()
        server.wait(10)
    if a.reset:
        reset()


T0 = time.time()
if __name__ == '__main__':
    main()
