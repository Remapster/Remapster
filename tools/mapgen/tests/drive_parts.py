"""python -m tools.mapgen.tests.drive_parts CHECKOUT [--part N] [--shots DIR] [--reset]: drives the remarks and the shapes of the page of `mg edit`.

Like drive_edit, whose browser and rules it has: a throwaway checkout, with the maps 230/0, 245/0, 25/0, 82/0, 102/0, 103/0, 104/0, 111/0, 123/0 and 176/4. It places remarks, writes and
draws, saves them and looks at the files; it sets glows; then it moves, turns, reshapes, adds and removes stencils and shapes, saves, composes, and looks
at the file and at the new picture.
"""
import json
import os
import re
import subprocess
import time

from PIL import Image

from ...style import arrows
from ..editdoc import data_of
from . import drive_edit
from .drive_edit import ALT, CTRL, SHIFT, Drive, until


class Parts(Drive):
    PARTS = (('remarks', 'remarks_there', 'older_draft', 'bad_file', 'over_a_save', 'without_text', 'left'),
             ('older_shapes', 'shapes', 'nodes', 'new_shapes', 'compose', 'alternate', 'left_shape',
              'by_nodes', 'small_things', 'one_below', 'at_the_edge', 'a_group', 'said', 'back_in_place', 'order_alone', 'compose_while_drawing', 'held_back'),
             ('glow_of_labels', 'glow_of_shapes', 'glow_under_its_own', 'glow_of_arrows', 'walls_under_arrows'))

    def pictures(self):
        self.wait('tab.stage?.ready && !tab.next && !asked && [...document.querySelectorAll("#stage > img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)

    def keys(self, text):
        for c in text:
            self.b.key(c)
            time.sleep(.01)

    def draw(self, name, a, b, **more):
        self.button(name)
        self.b.drag(self.at(a), self.at(b), **more)

    # ---- remarks

    def remarks(self):
        b, js = self.b, self.js
        there = js('tab.state.remarks.length')
        b.key('r')
        self.shot('remark-tool')
        b.click(self.at('[700, 900]'))
        self.wait("!!document.querySelector('dialog[open]')", 'it asks who writes')
        self.shot('who')
        b.key('Enter')
        self.ok('Enter chooses nobody', js("!!document.querySelector('dialog[open]')"))
        self.button('Spalose')
        self.wait("document.activeElement.classList.contains('remark')", 'the text of the remark')
        self.keys('Move thish')
        self.wait("tab.hasDraft && !tab.before && !tab.keeping && START.drafts.some(d => d.map === tab.map)", 'a pause: the draft is kept')
        self.quiet()
        b.key('Backspace')
        self.keys(' wall here, richly')
        for _ in range(13):
            b.key('Backspace')
        self.keys(' to the left')
        self.ok('each key goes into the text', js("document.activeElement.value") == 'Move this wall to the left' and js('pins') and js('tool') == 'select')
        self.shot('remark')
        high = 'document.activeElement.offsetHeight'
        h = js(high)
        k = js('tab.undo.length')
        for _ in range(5):
            b.key('Enter', SHIFT)
        self.quiet()
        grown = js(high)
        js("document.activeElement.style.height = '200px'")
        time.sleep(.1)
        for _ in range(5):
            b.key('Backspace')
        self.quiet()
        self.ok(f'the field grows from {h} to {grown}, and a height that a person gives stays', grown > h + 40 and abs(js(high) - 200) < 3 and js("document.activeElement.value") == 'Move this wall to the left')
        js('textHigh = 0')
        n = js('oneRemark(tab)')
        self.ok('a remark for the decorator', js('tab.state.remarks.length') == there + 1 and n['role'] == 'decorator' and n['by'] == 'Spalose' and n['text'] == 'Move this wall to the left')
        self.draw('Circle', '[700, 900]', '[760, 900]')
        self.draw('Arrow', '[1000, 700]', '[800, 860]')
        self.draw('Rectangle', '[500, 1000]', '[640, 1100]')
        b.key('Escape')
        self.ok('Esc lets go of it', js('tab.sel') == [])
        b.click(self.at('[700, 900 - HEAD_UP / tab.view.z]'))
        self.ok('a click on the pin chooses it', js('oneRemark(tab)?.id') == n['id'])
        b.key('f')
        p = self.at('[900, 1000]')
        b.mouse('Moved', p)
        b.mouse('Pressed', p, buttons=1)
        for i in range(1, 60):
            b.mouse('Moved', [p[0] + i * 2, p[1] + 30 * (i / 12 % 2 - 1) ** 2], buttons=1)
        self.quiet_frame()
        self.ok('no handles cover the line that one draws', not js("$('over').innerHTML.includes('rotate(45')"))
        self.shot('freehand')
        b.mouse('Released', [p[0] + 118, p[1]])
        self.quiet()
        self.ok('they are there when it is done', js("$('over').innerHTML.includes('rotate(45')"))
        d = js('oneRemark(tab).drawings')
        self.ok(f'four drawings, the one by hand with {len(d[3]["points"])} points', [x['shape'] for x in d] == ['circle', 'arrow', 'rectangle', 'line'] and 5 < len(d[3]['points']) < 40)
        self.ok('the circle', abs(d[0]['r'] - 60) < 4 and abs(d[0]['at'][0] - 700) < 3)
        self.shot('drawings')
        p = self.at('[640, 1050]')                        # the side of the rectangle
        b.drag(p, [p[0] + 30, p[1]])
        now = js('oneRemark(tab).drawings[2].box')
        self.ok('a drawing moves by its line', js('tab.node') == 2 and abs(now[0] - d[2]['box'][0] - 30 / js('tab.view.z')) < 3 and now[2] - now[0] == d[2]['box'][2] - d[2]['box'][0])
        p = self.at('[oneRemark(tab).drawings[2].box[2], oneRemark(tab).drawings[2].box[3]]')
        b.drag(p, [p[0] + 20, p[1] + 20])
        self.ok('a corner changes it', js('oneRemark(tab).drawings[2].box[2]') > now[2] + 20)
        self.shot('reshaped')
        p, d = self.at('[oneRemark(tab).pin[0], oneRemark(tab).pin[1] - HEAD_UP / tab.view.z]'), js('oneRemark(tab)')
        b.drag(p, [p[0] + 30, p[1] + 12])
        now = js('oneRemark(tab)')
        by = [now['pin'][k] - d['pin'][k] for k in (0, 1)]
        self.ok(f'the drawings go along with the pin by {by}', by[0] > 50 and abs(now['drawings'][0]['at'][0] - d['drawings'][0]['at'][0] - by[0]) < .1 and abs(now['drawings'][3]['points'][0][1] - d['drawings'][3]['points'][0][1] - by[1]) < .1)
        b.drag([p[0] + 30, p[1] + 12], p, mods=ALT)
        self.ok('with Alt the pin goes alone', js('oneRemark(tab).drawings') == now['drawings'] and abs(js('oneRemark(tab).pin[0]') - d['pin'][0]) < 3)
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('undone', js('oneRemark(tab)') == d)
        b.click(self.at('[oneRemark(tab).drawings[2].box[0], oneRemark(tab).drawings[2].box[1] + 20]'))
        k = js('tab.undo.length')
        b.key('Delete')
        self.ok('Delete takes the chosen drawing', js('oneRemark(tab).drawings.length') == 3)
        b.key('z', CTRL)
        self.ok('undo brings it back', js('oneRemark(tab).drawings.length') == 4 and js('tab.undo.length') == k)
        js("document.querySelector('#panel select').value = 'cartographer'; document.querySelector('#panel select').dispatchEvent(new Event('change'))")
        self.ok('for the cartographer, and still chosen', js('oneRemark(tab).role') == 'cartographer')
        b.key('c')
        self.ok('the tool for a circle', js('tool') == 'draw')
        b.key('Delete')
        self.quiet()
        self.ok('without its remark the drawing tool goes', js('tool') == 'select' and not js('oneRemark(tab)'))
        b.drag(self.at('[300, 300]'), self.at('[350, 350]'))
        b.key('z', CTRL)
        js("showRemark(tab, 'cartographer:_1')")
        b.key('h')
        self.quiet()
        self.ok('H hides them', js('pins') is False and js("!hitAt([700, 900 - HEAD_UP / tab.view.z])?.startsWith('remark')") and js("!$('over').innerHTML.includes(REMARK)"))
        self.shot('hidden')
        js("document.querySelectorAll('.remarks button')[0].click()")
        self.ok('the list shows them again and goes there', js('pins') and js('!!oneRemark(tab)'))
        was = js('oneRemark(tab)')
        b.key('Enter')
        js('document.activeElement.setSelectionRange(3, 3)')
        self.keys(' rch')
        b.key('Backspace')
        now = js('oneRemark(tab)')
        self.ok('the words of a remark that was there', now['text'] == was['text'][:3] + ' rc' + was['text'][3:] and (now['by'], now['at']) == ('Spalose', time.strftime('%Y-%m-%d')))
        self.shot('words-changed')
        for _ in range(3):
            b.key('Backspace')
        self.ok('and as they were', js('same(oneRemark(tab), tab.base.state.remarks[0])'))
        b.key('Escape')
        role = js("(e => [e.value, e.value === 'reviewer' ? 'decorator' : 'reviewer'])(document.querySelector('#panel select'))")
        order = js('tab.state.remarks.map(idOf)')
        for r in (role[1], role[0]):
            js(f"document.querySelector('#panel select').value = '{r}'; document.querySelector('#panel select').dispatchEvent(new Event('change'))")
            self.quiet()
        self.ok('to another role and back: the order as it was', js('tab.state.remarks.map(idOf)') == order)
        self.shot('went-there')
        b.key('0')
        self.quiet()
        js("panBy(300, 200)")
        self.quiet()
        b.key('r')
        b.click(self.at('[-60, 400]'))
        self.wait("document.activeElement.classList.contains('remark')", 'one at the edge')
        self.keys('Edge')
        self.draw('Circle', '[20, 300]', '[-80, 300]')
        c = js('oneRemark(tab)')
        self.ok('nothing gets off the map', c['pin'][0] >= 0 and c['drawings'][0]['at'][0] - c['drawings'][0]['r'] >= -.01)
        js('select(tab, tab.sel)')
        b.key('Delete')
        b.key('0')
        b.key('r')
        b.click(self.at('[1400, 1500]'))
        self.wait("document.activeElement.classList.contains('remark')", 'another')
        b.key('Escape')
        k = js('tab.state.remarks.length')
        b.key('Escape')
        self.ok('a pin without a word goes', js('tab.state.remarks.length') == k - 1)
        self.ok('Save is the button to press', js('onlyRemarks(tab)') and js("$('save').className") == 'main' and js("$('compose').className") == 'line')
        b.key('0')
        self.shot('only-remarks')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('no word of composing', js("$('notes').textContent.includes('nothing to compose')"))
        got = next(r for r in self.file('230/0', 'cartographer.feedback.json')['remarks'] if r['id'] == 'move-this-wall-to-the')
        self.ok('in the file with pin, drawings, box and cell', got['by'] == 'Spalose' and len(got['drawings']) == 4 and got['applies_to'].get('cell') and got['units'] == 'px' and got['pin'] == n['pin'])
        self.ok('no other file changed', self.git() == ['zones/230/0/cartographer.feedback.json'])

    def remarks_there(self):
        b, js = self.b, self.js
        self.open('245', '245/0')
        self.pictures()
        self.shot('remarks-there')
        i = js('tab.state.remarks.findIndex(r => r.box && !r.pin)')
        self.ok(f'245/0 has {js("tab.state.remarks.length")} remarks', i >= 0)
        js(f"document.querySelectorAll('.remarks button')[{i}].click()")
        self.shot('remark-there')
        self.ok('one with a box is chosen', js('extentOf(oneRemark(tab))') == js(f'tab.state.remarks[{i}].box'))
        n = js('tab.state.remarks.length')
        self.button('Take this remark away')
        self.ok('and removed', js('tab.state.remarks.length') == n - 1)
        b.key('z', CTRL)
        self.ok('and there again', js('tab.state.remarks.length') == n and not js('tab.dirty'))
        js("showRemark(tab, idOf(tab.state.remarks.find(r => r.box && r._more.why && !r.pin)))")
        was = js('oneRemark(tab)')
        b.key('x', CTRL)
        b.key('v', CTRL)
        self.ok('cut and pasted here it is the same', js('oneRemark(tab)') == was and not js('tab.dirty'))
        js("clip = {map: '230/0', times: 0, things: [['remark', tabs[0].state.remarks.find(r => idOf(r) === 'cartographer:move-this-wall-to-the')]]}")
        b.key('v', CTRL)
        self.ok('a copied remark goes to another map', js('oneRemark(tab).text') == 'Move this wall to the left' and js('oneRemark(tab).id') == '_1' and js('tab.state.remarks.length') == n + 1)
        self.wait('!tab.touched && !tab.keeping', 'the draft is kept')
        b.call('Page.reload')
        self.wait("typeof tabs !== 'undefined' && tabs.length === 2 && tab?.map === '245/0' && !!tab.state", 'the page again', 20)
        self.ok('the draft has it', js('tab.dirty') and js("remark(tab, 'cartographer:_1').drawings.length") == 4)

    def older(self, key, bare):
        """A draft of the page as it was before the remarks and the shapes. `bare`: one that does not name them at all."""
        js = self.js
        doc = js(f"call('GET', '/api/map/{key}')")
        state = json.loads(json.dumps(doc['base']['state']))
        e = state['labels'][0]
        e['label']['text'] = 'An older draft'
        e.pop('_from', None)
        if bare:
            del state['remarks'], state['decor']
        os.makedirs(os.path.join(self.repo, 'build/edit/drafts'), exist_ok=True)
        with open(os.path.join(self.repo, 'build/edit/drafts', key.replace('/', '-') + '.json'), 'w', encoding='utf-8') as fh:
            json.dump({'map': key, 'at': '2026-12-27T12:00:00', 'state': state, 'base': doc['base']}, fh)
        self.open(key.split('/')[0], key)
        self.ok(f'a draft from before opens on {key}', js("tab.dirty && !document.querySelector('dialog[open]') && tab.state.labels[0].label.text") == 'An older draft')
        self.only_labels()

    def only_labels(self):
        self.ok('and its labels are the only change', self.js("same({...tab.state, labels: 0}, {...tab.base.state, labels: 0})"))

    def older_draft(self):
        self.older('111/0', False)
        self.older('103/0', True)

    def bad_file(self):
        """A file of remarks that nobody can read: the map opens without them, and the file is left alone."""
        b, js = self.b, self.js
        path = os.path.join(self.repo, 'zones/123/0/reviewer.feedback.json')
        old = open(path, 'rb').read() if os.path.exists(path) else None
        with open(path, 'w') as fh:
            fh.write('{"map": "123/0", "remarks": null}')
        self.open('123', '123/0')
        said = js("(tab.doc.problems || []).join(' ')")
        self.ok(f'a file of a wrong form is said: {said}', 'reviewer.feedback.json' in said and js("!tab.state.remarks.some(r => r.role === 'reviewer')"))
        self.shot('bad-file')
        js("closeTab(tab)")
        js("document.querySelectorAll('.note').forEach(e => e.remove())")
        if old is None:
            os.remove(path)
        else:
            open(path, 'wb').write(old)

    def quiet_frame(self):
        self.wait('!asked', 'it is painted')

    def over_a_save(self):
        """Typing goes on while a new remark is saved and gets its id; a circle over the whole map; a remark whose box the tools use, elsewhere."""
        b, js = self.b, self.js
        self.open('230', '230/0')
        b.key('Escape')
        b.key('0')
        b.key('r')
        b.click(self.at('[1200, 1700]'))
        self.wait("document.activeElement.classList.contains('remark')", 'a new remark')
        b.key('s', CTRL)
        self.keys('Widen it')
        self.ok('Ctrl+S before the first letter says that a text is missing, and the field stays', js("$('notes').textContent.includes('has no text yet')") and js('oneRemark(tab)?.text') == 'Widen it')
        js("window.real = fetch; window.fetch = async (u, o) => { const r = await real(u, o); if (/api.save/.test(u)) await wait(1200); return r; }")
        for _ in ' it':
            b.key('ArrowLeft')
        b.key('s', CTRL)
        self.wait('!!tab.saving', 'saving')
        n = 0
        while js('!!tab.saving'):
            b.key('abc'[n % 3])
            n += 1
            time.sleep(.08)
        self.quiet_frame()
        self.keys('xy')
        b.key('Backspace')
        b.key('Backspace')
        self.keys('hr')
        want = 'Widen' + ''.join('abc'[i % 3] for i in range(n)) + 'hr it'
        self.ok(f'the field keeps the focus and the cursor after Ctrl+S, while the save gives the remark its id: {js("oneRemark(tab)?.text")}', n > 3 and js('oneRemark(tab).text') == want and js('oneRemark(tab).id') == 'widen-it' and js('pins') and js('tool') == 'select')
        js('window.fetch = real')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        got = next(r for r in self.file('230/0', 'decorator.feedback.json')['remarks'] if r['id'] == 'widen-it')
        self.ok('and its place is in the file', got['text'] == want and got['units'] == 'px' and got['applies_to'] == {'box': [1184, 1684, 1216, 1716], 'cell': 'I-13'})
        b.key('Escape')                                   # out of the field, which a save leaves as it is
        b.key('0')
        self.draw('Circle', '[100, 100]', '[2000, 2000]')
        self.ok('a circle is no wider than a save takes', js('oneRemark(tab).drawings[0].r') == 2048)
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        js("clip = {map: '245/0', times: 0, things: [['remark', {id: 'beam', role: 'surveyor', by: 'Akaden', text: 'Take the beam out', pin: null, drawings: [], box: [500, 500, 700, 600], _more: {kind: 'exclude', why: 'w', applies_to: {box: [125, 125, 175, 150]}}}]]}")
        b.key('v', CTRL)
        self.ok('a remark that the tools go by says that it is an ordinary one elsewhere', js("$('notes').textContent.includes('ordinary remark, with a rectangle')") and js('oneRemark(tab).drawings[0].shape') == 'rectangle' and not js('oneRemark(tab)._more.kind'))
        self.shot('pasted')
        b.key('z', CTRL)
        js("document.querySelectorAll('.note').forEach(e => e.remove())")

    def without_text(self):
        """A remark that has no text yet, or lost it, stops no save: all the rest is saved, and it stays on the page and in the draft."""
        b, js = self.b, self.js
        i, never = 'place.manor', 'new Promise(() => {})'
        self.open('230', '230/0')
        self.wait('!tab.dirty && !tab.keeping && !tab.saving', 'nothing is changed')
        filed = lambda role='decorator': self.file('230/0', f'{role}.feedback.json')['remarks']
        notes = lambda: js("$('notes').textContent")
        asked = lambda: js("!!document.querySelector('dialog[open]')")
        saves = lambda: js("performance.getEntriesByType('resource').filter(r => /api.save/.test(r.name)).length")

        def nudge():
            b.key('Escape')
            b.key('Escape')
            b.key('0')
            self.quiet()
            b.click(self.middle(i))
            b.key('ArrowRight')
            return self.label(i)['label']

        def pin(at):
            b.key('Escape')
            b.key('Escape')
            b.key('r')
            b.click(self.at(at))
            self.wait("document.activeElement.classList.contains('remark')", 'a new remark')

        def in_draft(test):
            self.wait('!tab.saving && !tab.keeping && !tab.touched && !aside.maps().length', 'the draft is kept')
            return test in [(r['id'], r['text'], len(r['drawings'])) for r in (self.draft('230/0') or {'state': {'remarks': []}})['state']['remarks']]

        def again():
            b.call('Page.navigate', url='about:blank')
            time.sleep(.3)
            b.call('Page.navigate', url=self.server.url)
            self.wait("typeof tab !== 'undefined' && tab?.map === '230/0' && !!tab.state", 'the page', 20)
            self.quiet()
        pin('[900, 1500]')
        self.draw('Circle', '[900, 1500]', '[960, 1500]')
        empty = js('oneRemark(tab).id')
        pin('[1200, 1500]')
        self.keys('Raise it')
        want, n = nudge(), len(filed())
        b.key('s', CTRL)
        self.wait('!tab.saving && !!missing', 'the save says what is missing')
        self.ok('the rest is saved', self.saved('230/0', i)['label'] == want and [r['text'] for r in filed()][n:] == ['Raise it'])
        self.ok('the remark without a text stays, with its pin and drawing', js(f"tab.state.remarks.filter(r => r.id === '{empty}' && r.pin && r.drawings.length === 1).length") == 1 and js('tab.dirty && onlyRemarks(tab)') and not asked())
        self.ok(f'the note names its number: {notes()}', f"Remark {js(f'''numberOf(tab, 'decorator:{empty}')''')} has no text yet, so it is not saved" in notes() and 'is saved.' in notes())
        self.ok('it is in the draft', in_draft((empty, '', 1)))
        self.shot('without-text')
        remarks = js('tab.state.remarks')
        b.key('z', CTRL)
        self.ok('undo goes on', self.label(i)['label'] != want)
        b.key('y', CTRL)
        self.ok('and redo', self.label(i)['label'] == want)
        self.ok('the page is as it was', remarks == js('tab.state.remarks') and js('onlyRemarks(tab)'))
        again()
        self.ok('it is back after closing the page', js(f"!!remark(tab, 'decorator:{empty}')") and js('onlyRemarks(tab)') and not asked())
        k = saves()
        b.key('s', CTRL)
        self.wait('!!missing', 'a note')
        self.ok('nothing else to save: only that the text is missing', 'has no text yet. Write' in notes() and 'is saved' not in notes() and saves() == k and js("document.activeElement.classList.contains('remark')"))
        self.keys('Fill the holex')
        b.key('Backspace')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        got = next((r for r in filed() if r['text'] == 'Fill the hole'), None)
        self.ok('with a text it is saved, with its drawing', got and len(got['drawings']) == 1 and not notes().count('no text') and self.draft('230/0') is None)

        js("showRemark(tab, 'decorator:raise-it')")
        self.quiet_frame()
        self.field('Text of the remark')
        b.key('a', CTRL)
        b.key('Backspace')
        want = nudge()
        js("showRemark(tab, 'decorator:raise-it')")
        self.quiet_frame()
        self.field('Text of the remark')
        b.key('s', CTRL)
        self.wait('!tab.saving && !!missing', 'saved but for that')
        self.ok(f'a text that was emptied: the file keeps the old one: {notes()}', self.saved('230/0', i)['label'] == want and any(r['id'] == 'raise-it' and r['text'] == 'Raise it' for r in filed()) and 'has no text any more' in notes())
        self.ok('it is empty on the page and in the draft', js("remark(tab, 'decorator:raise-it').text") == '' and js('onlyRemarks(tab)') and in_draft(('raise-it', '', 0)))
        self.keys('Raise it upx')
        b.key('Backspace')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('the field stayed, and the new text is in the file', [r['text'] for r in filed() if r['id'] == 'raise-it'] == ['Raise it up'])

        js("(e => { e.value = 'reviewer'; e.dispatchEvent(new Event('change')); })($('panel').querySelector('select'))")
        self.quiet_frame()
        self.field('Text of the remark')
        b.key('a', CTRL)
        b.key('Backspace')
        want = nudge()
        b.key('s', CTRL)
        self.wait('!tab.saving && !!missing', 'saved but for that')
        self.ok('emptied and given to another role: the file of the old one keeps it', self.saved('230/0', i)['label'] == want and any(r['id'] == 'raise-it' for r in filed()) and js("!!remark(tab, 'reviewer:raise-it') && !remark(tab, 'decorator:raise-it')"))
        js("showRemark(tab, 'reviewer:raise-it')")
        self.quiet_frame()
        b.key('Delete')
        self.wait("!remark(tab, 'reviewer:raise-it')", 'removed')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('removed, it goes from the file', not any(r['id'] == 'raise-it' for r in filed()))

        pin('[1100, 1600]')
        empty = js('oneRemark(tab).id')
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins, with nothing but a pin without a text')
        self.wait('!tab.job', 'compose ends', 180)
        self.ok('the pin stays over the compose', js('tab.result.state') == 'done' and js(f"!!remark(tab, 'decorator:{empty}')") and js('tab.dirty') and 'has no text yet' in notes())
        self.ok('also in the draft', in_draft((empty, '', 0)))
        for arrives in (True, False):
            want = nudge()
            js(f"window.real = fetch; window.fetch = (u, o) => /api.save/.test(u) ? ({'real(u, o), ' if arrives else ''}{never}) : real(u, o)")
            b.key('s', CTRL)
            self.wait('!!tab.saving && aside.maps().length === 1', 'saving; the pin is set aside before the answer comes')
            if arrives:
                until(lambda: self.saved('230/0', i)['label'] == want, 'the file has the label')
            again()
            self.ok(f'closed during such a save, which {"arrived" if arrives else "did not arrive"}: the pin is there', js(f"!!remark(tab, 'decorator:{empty}')") and self.label(i)['label'] == want and js('onlyRemarks(tab)') is arrives and not asked())
            self.ok('and in the draft', in_draft((empty, '', 0)))
        b.key('Escape')
        b.click(self.middle(i))
        self.ok('a click elsewhere does not take it away', js(f"!!remark(tab, 'decorator:{empty}')"))
        js(f"showRemark(tab, 'decorator:{empty}')")
        b.key('Delete')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('removed, all is saved', self.draft('230/0') is None and not js('missing'))

    def left(self):
        """The page is closed while a new remark is being saved, and the save arrives: it is there once, also when it was changed after that."""
        b, js = self.b, self.js
        for more in (False, True):
            self.open('230', '230/0')
            b.key('Escape')
            b.key('0')
            n, words = js('tab.state.remarks.length'), 'Closed too soon' + (' again' if more else '')
            b.key('r')
            b.click(self.at('[1500, 1400]' if more else '[1300, 1500]'))
            self.wait("document.activeElement.classList.contains('remark')", 'a new remark')
            self.keys(words)
            js("window.real = fetch; window.fetch = (u, o) => /api.save/.test(u) ? (real(u, o), new Promise(() => {})) : real(u, o)")
            b.key('s', CTRL)
            self.wait('!!tab.saving', 'saving')
            until(lambda: any(r['text'] == words for r in self.file('230/0', 'decorator.feedback.json')['remarks']), 'the file has it')
            if more:
                self.keys(' and more')                    # the field is still open
            b.call('Page.navigate', url='about:blank')
            time.sleep(.3)
            b.call('Page.navigate', url=self.server.url)
            self.wait("typeof tab !== 'undefined' && tab?.map === '230/0' && !!tab.state", 'the page', 20)
            self.quiet()
            got = js("tab.state.remarks.filter(r => r.text.startsWith('Closed too soon')).map(r => [r.id, r.text])")
            self.ok(f'closed during a save: {got}', js('tab.state.remarks.length') == n + 1 and got[-1][1] == words + (' and more' if more else '') and got[-1][0][0] != '_'
                    and js('tab.dirty') is more and not js("!!document.querySelector('dialog[open]')"))
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('and it is saved with what was added', any(r['text'] == 'Closed too soon again and more' for r in self.file('230/0', 'decorator.feedback.json')['remarks']))

    # ---- shapes

    def older_shapes(self):
        self.older('103/0', True)
        self.b.key('m')
        self.ready()
        self.b.key('m')
        self.only_labels()

    def ready(self):
        self.wait('!!tab.stage?.decor?.ready && !asked', 'the shapes are drawn', 30)

    def item(self, i):
        return self.js(f'item(tab, {json.dumps(i)})')

    def grip(self, k, n=None):
        return self.at(f"KINDS.item.handles(tab, tab.sel[0].slice(5)).find(x => x.k === '{k}' && ({json.dumps(n)} === null || x.i === {json.dumps(n)})).p")

    def zoom(self, i, z):
        """As by the wheel, with an item in the middle."""
        self.js(f"(() => {{ zoomTo({z}); const c = toView(middleOf(formOf(item(tab, {json.dumps(i)})).box)); panBy($('view').clientWidth / 2 - c[0], $('view').clientHeight / 2 - c[1]); }})()")

    def shapes(self):
        b, js = self.b, self.js
        self.open('104', '104/0')
        self.button('Edit stencils')
        self.ready()
        self.pictures()
        self.shot('shapes')
        self.ok('labels are pale and are not hit', js("tab.stage.over.style.opacity") == '0.35' and js("tab.state.labels.every(e => { const g = KINDS.label.geom(tab, e.id); return !g || !hitAt(centre(g))?.startsWith('label'); })"))
        # a tree with nothing over its middle
        i = js("itemsOf(tab.state).filter(i => /^#rm-pine-/.test(i.attrs.href) && !i.attrs.transform).find(i => hitAt(formOf(i).use.at) === 'item:' + i.id).id")
        self.tree, was = i, self.item(i)
        self.zoom(i, 1.5)
        p = self.at(f"formOf(item(tab, '{i}')).use.at")
        b.click(p)
        self.ok(f'a click selects the stencil {i}', js('tab.sel') == [f'item:{i}'])
        b.drag(p, [p[0] + 60, p[1] + 30])
        now = self.item(i)
        self.ok('it moves', abs(float(now['attrs']['x']) - float(was['attrs']['x']) - 40) < 1.1 and 'transform' not in now['attrs'])
        b.key('ArrowRight')
        b.key('ArrowDown', SHIFT)
        self.ok('and by the arrow keys', abs(float(self.item(i)['attrs']['y']) - float(now['attrs']['y']) - 10) < .01)
        p, a = self.grip('size', 2), js(f"corners(KINDS.item.geom(tab, '{i}'))[0]")
        b.drag(p, [p[0] + 40, p[1] + 60])
        c = js(f"corners(KINDS.item.geom(tab, '{i}'))[0]")
        self.ok('a corner makes it larger, the other one stays', float(self.item(i)['attrs']['height']) > float(was['attrs']['height']) * 1.2 and abs(a[0] - c[0]) + abs(a[1] - c[1]) < .1)
        p = self.grip('rotate')
        b.drag(p, [p[0] + 90, p[1] + 20], mods=SHIFT)
        self.button('Mirror it')
        self.shot('stencil')
        u = js(f"formOf(item(tab, '{i}')).use")
        self.ok(f'turned by {u["turn"]} and mirrored', u['turn'] % 15 == 0 and u['turn'] and u['flip'] and self.item(i)['attrs']['transform'].endswith('scale(-1 1)'))
        r = js(f"(() => {{ const e = tab.stage.decor.nodes.get('{i}').e.getBoundingClientRect(), b = $('view').getBoundingClientRect(), c = toView(formOf(item(tab, '{i}')).use.at); return [e.x + e.width / 2 - b.left - c[0], e.y + e.height / 2 - b.top - c[1]]; }})()")
        self.ok(f'the picture stands where the frame is: {r}', max(map(abs, r)) < 6)
        for _ in range(3):
            b.key('z', CTRL)
        b.key('0')
        n = js('itemsOf(tab.state).length')
        q = js("(() => { const u = itemsOf(tab.state).filter(i => i.tag === 'use').map(i => formOf(i).box).filter(b => b[0] > 1220 && b[1] > 1250 && b[2] < 1450 && b[3] < 1580); return u.length; })()")
        b.drag(self.at('[1450, 1580]'), self.at('[1220, 1250]'), hold=lambda: self.shot('frame'))
        got = js('tab.sel.length')
        self.ok(f'a frame selects {got} whole ones', got >= q > 3)
        b.key('Delete')
        self.ok('Delete removes them', js('itemsOf(tab.state).length') == n - got and js('tab.state.decor.removed.length') == got)
        self.shot('removed')
        first = js('tab.state.decor.removed[0].id')
        self.button('Put it on the map again')
        self.ok('one comes back to its place', js(f"itemsOf(tab.state).findIndex(i => i.id === '{first}') === tab.base.state.decor.items.findIndex(i => i.id === '{first}')") and js('tab.state.decor.removed.length') == got - 1)
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('undo', js('itemsOf(tab.state).length') == n and js('tab.sel.length') == got)
        b.key('Escape')

    def nodes(self):
        b, js = self.b, self.js
        i = js("itemsOf(tab.state).filter(i => i.layer === 'water' && i.tag === 'path').map(i => [i.id, formOf(i).segs.length]).filter(x => x[1] > 8 && x[1] < 60).sort((a, b) => b[1] - a[1])[0][0]")
        self.lake = i
        self.zoom(i, 1)
        p = js(f"(() => {{ const f = formOf(item(tab, '{i}')), b = f.box; for (let n = 0; n < 4000; n++) {{ const p = [b[0] + (b[2] - b[0]) * ((n * .618) % 1), b[1] + (b[3] - b[1]) * n / 4000]; if (hitAt(p) === 'item:{i}' && inItem(item(tab, '{i}'), p, 0)) return p; }} }})()")
        b.click(self.at(json.dumps(p)), clicks=2)
        self.ok(f'a double click shows the nodes of {i}', js('tab.nodes') == i and js("KINDS.item.handles(tab, tab.nodes).filter(h => h.k === 'node').length") > 3)
        self.shot('nodes')
        count, step = js(f"nodesOf(formOf(item(tab, '{i}')).segs).nodes.length"), js('tab.undo.length')
        h = js("KINDS.item.handles(tab, tab.nodes).filter(h => h.k === 'node' && inSight(h.p)).map(h => [h.i, h.p]).sort((a, b) => dist(toView(a[1]), [500, 350]) - dist(toView(b[1]), [500, 350]))[0]")
        p = self.at(json.dumps(h[1]))
        b.drag(p, [p[0] + 25, p[1] - 15])
        now = js(f"nodesOf(formOf(item(tab, '{i}')).segs).nodes[{h[0]}].p")
        self.ok('a node moves', abs(now[0] - h[1][0] - 25) < 1.5 and abs(now[1] - h[1][1] + 15) < 1.5)
        m = js("KINDS.item.handles(tab, tab.nodes).filter(h => h.k === 'mid').map(h => [h.i, h.p])[0]")
        p = self.at(json.dumps(m[1]))
        b.drag(p, [p[0] + 12, p[1] + 12])
        self.ok('a small dot adds one', js(f"nodesOf(formOf(item(tab, '{i}')).segs).nodes.length") == count + 1 and js('tab.node') is not None)
        self.shot('reshaped')
        b.key('Delete')
        self.ok('Delete takes the chosen one', js(f"nodesOf(formOf(item(tab, '{i}')).segs).nodes.length") == count)
        b.click(self.at(f"nodesOf(formOf(item(tab, '{i}')).segs).nodes[{h[0]}].p"), mods=ALT)
        self.ok('and Alt+click', js(f"nodesOf(formOf(item(tab, '{i}')).segs).nodes.length") == count - 1)
        while js('tab.undo.length') > step + 1:
            b.key('z', CTRL)
        b.key('Escape')
        b.key('Escape')
        self.ok('Esc hides the nodes, then lets go', js('tab.nodes') is None and js('tab.sel') == [])
        # every curve of every shape: what is read and written again is the same line
        far = js("""Math.max(...itemsOf(tab.state).filter(i => i.tag === 'path').map(i => {
          const a = document.createElementNS(NS, 'path'), b = a.cloneNode(); a.setAttribute('d', i.attrs.d); b.setAttribute('d', formOf(i).d);
          const n = a.getTotalLength(); return Math.max(...[0, .1, .3, .5, .7, .9, 1].map(u => { const p = a.getPointAtLength(n * u), q = b.getPointAtLength(b.getTotalLength() * u); return Math.hypot(p.x - q.x, p.y - q.y); })); }))""")
        self.ok(f'paths are written as they were read, {far:.3f} px off', far < .1)

    def new_shapes(self):
        b, js = self.b, self.js
        b.key('0')
        n = js('itemsOf(tab.state).length')
        b.key('t')
        self.shot('stencils')
        self.button('Tower')
        for p in ('[500, 1500]', '[600, 1560]'):
            b.click(self.at(p))
        b.mouse('Moved', self.at('[700, 1500]'))
        self.shot('stencil-new')
        t = js('itemsOf(tab.state).filter(i => i.attrs.href === "#rm-tower" && i.id.startsWith("hand."))')
        self.ok(f'two towers: {t[0]["id"]}', len(t) == 2 and js('itemsOf(tab.state).length') == n + 2)
        self.button('Ferry')
        b.click(self.at('[250, 1850]'))
        self.button('Tower')                       # the steps after this one use the last stencil again
        b.key('v')
        self.ship = js('itemsOf(tab.state).find(i => i.attrs.href === "#rm-ship-ferry").id')
        js(f"commit(tab, setItem(tab.state, '{self.ship}', i => writeUse(i, {{ ...formOf(i).use, turn: 90 }})), [])")
        self.quiet_frame()
        self.shot('ship')
        self.ok('a ship has the mark that the addon shows it live, also when it is turned', js(f"item(tab, '{self.ship}').attrs['data-live']") == 'ship' and 'rotate' in js(f"item(tab, '{self.ship}').attrs.transform"))
        b.key('p')
        js("keepLast({kind: 'pond'}); panelSync()")
        corners = ['[400, 1700]', '[700, 1680]', '[740, 1800]', '[420, 1820]']
        for p in corners:
            b.click(self.at(p))
        b.mouse('Moved', self.at('[380, 1760]'))
        self.shot('pen')
        b.key('Backspace')
        b.click(self.at(corners[3]))
        b.key('Enter')
        self.pond = js('oneItem(tab)')
        self.ok('a pond by its nodes', self.pond['attrs']['class'] == 'rm-f-pond' and self.pond['layer'] == 'water' and self.pond['attrs']['d'].endswith('Z') and self.pond['attrs']['d'].count('L') == 3)
        b.key('f')
        js("keepLast({kind: 'wood-tree'}); panelSync()")
        p = self.at('[1500, 1700]')
        b.mouse('Moved', p)
        b.mouse('Pressed', p, buttons=1)
        import math
        for i in range(60):
            b.mouse('Moved', [p[0] + 60 * math.sin(i / 60 * 6.28), p[1] + 45 - 45 * math.cos(i / 60 * 6.28)], buttons=1)
        self.shot('freehand')
        b.mouse('Released', p)
        self.wood = js('oneItem(tab)')
        self.ok('a wood by hand', self.wood['attrs']['data-tree'] == 'tree' and 8 < self.wood['attrs']['d'].count('L') < 45)
        self.shot('new-shapes')
        self.button('What the shape is')
        self.shot('kinds')
        self.button('Wood of conifers')
        self.ok('another kind', js('oneItem(tab).attrs["data-tree"]') == 'conifer')
        b.click(self.at('[560, 1750]'))
        b.key('c', CTRL)
        b.key('v', CTRL)
        two = js('oneItem(tab).id')
        self.ok('a copy lies over it', two != self.pond['id'] and js(f"itemsOf(tab.state).findIndex(i => i.id === '{two}') > itemsOf(tab.state).findIndex(i => i.id === '{self.pond['id']}')"))
        self.quiet_frame()
        self.button('Behind the next one')
        self.ok('and now behind it', js(f"itemsOf(tab.state).findIndex(i => i.id === '{two}') < itemsOf(tab.state).findIndex(i => i.id === '{self.pond['id']}')"))
        b.key('Delete')
        self.ok('what was never saved just goes', js('tab.state.decor.removed.length') == 0)
        b.key('m')
        self.quiet()
        self.shot('labels-after')
        self.ok('the labels show the new shapes too', js("tab.stage.below.style.visibility") == 'hidden' and js("tab.stage.over.style.opacity") == '')

    def compose(self):
        b, js = self.b, self.js
        render = os.path.join(self.repo, 'zones/104/0/renders/map.webp')
        look = lambda: [Image.open(render).convert('RGB').resize((2048, 2048)).crop(box).resize((1, 1), Image.Resampling.BOX).getpixel((0, 0)) for box in ((450, 1710, 650, 1790), (1470, 1710, 1530, 1770))]
        before = look()
        want = {i['id']: i for i in js('itemsOf(tab.state)')}
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins')
        self.wait('!tab.job', 'compose ends', 180)
        self.ok('it ended well', js('tab.result?.state') == 'done')
        time.sleep(1)
        self.shot('compare')
        b.key('Escape')
        self.quiet()
        self.pictures()
        self.shot('composed')
        self.ok('the new picture has them, so the page shows it', js("tab.stage.below.style.visibility") == '' and not js('tab.dirty'))
        after = look()
        self.ok(f'the pond is green and the wood dark: {before}, {after}', before[0][0] - after[0][0] > 15 and before[0][0] - before[0][1] > after[0][0] - after[0][1] and sum(before[1]) - sum(after[1]) > 30)
        with open(os.path.join(self.repo, 'zones/104/0/decor.svg'), encoding='utf-8') as fh:
            text = fh.read()
        hand = re.findall(r'<[^>]*data-by-hand="1"[^>]*>', text)
        self.ok(f'{len(hand)} by hand in the file', len(hand) == 7 and all(re.search(r' id="([^"]+)"', h)[1] in want for h in hand))
        with open(os.path.join(self.repo, 'zones/104/0/map.svg'), encoding='utf-8') as fh:
            shown = fh.read()
        mark = re.compile(f'<use (?=[^>]*id="{self.ship}")(?=[^>]*data-live="ship")')
        self.ok('the ship is on the map, and its mark is in both files', bool(mark.search(text)) and bool(mark.search(shown)))
        diff = subprocess.run(['git', '-C', self.repo, 'diff', '--numstat', '--', 'zones/104/0/decor.svg'], stdout=subprocess.PIPE, encoding='utf-8').stdout.split()
        self.ok(f'the other lines are as they were: {diff[:2]}', int(diff[1]) <= 3)

    def alternate(self):
        b, js = self.b, self.js
        b.key('m')
        b.click(self.at('[560, 1750]'))
        b.key('c', CTRL)
        self.open('82', '82/0')
        b.key('v', CTRL)
        self.ready()
        self.ok('a shape is pasted into the alternate, in Shapes', js("shaping(tab)") and js('oneItem(tab).attrs.class') == 'rm-f-pond')
        b.key('Escape')
        self.pictures()
        self.shot('alternate')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('saved as its difference', 'zones/82/0/alternate.patch' in self.git() and not any('82/0/decor' in f for f in self.git()))
        self.ok('the page goes on showing the shapes', js('ownShapes(tab)'))
        b.key('m')
        self.ok('also under the labels, until it is composed', js('ownShapes(tab) && !shaping(tab)'))

    def left_shape(self):
        """The page is closed while a new stencil is being saved. The save gives it an area, and the page knows it again."""
        b, js = self.b, self.js
        self.open('104', '104/0')
        if not js('shaping(tab)'):
            b.key('m')
        self.ready()
        b.key('0')
        n = js('itemsOf(tab.state).length')
        b.key('t')
        b.click(self.at('[600, 1650]'))
        b.key('Escape')
        i = js('oneItem(tab).id')
        js("window.real = fetch; window.fetch = (u, o) => /api.save/.test(u) ? (real(u, o), new Promise(() => {})) : real(u, o)")
        b.key('s', CTRL)
        until(lambda: i in open(os.path.join(self.repo, 'zones/104/0/decor.svg'), encoding='utf-8').read(), 'the file has it')
        b.key('ArrowRight', SHIFT)
        b.call('Page.navigate', url='about:blank')
        time.sleep(.3)
        b.call('Page.navigate', url=self.server.url)
        self.wait("typeof tab !== 'undefined' && tab?.map === '104/0' && !!tab.state", 'the page', 20)
        self.ok('closed during the save of a new stencil: it is there once, and no question', js('itemsOf(tab.state).length') == n + 1 and js('tab.dirty') and not js("!!document.querySelector('dialog[open]')"))
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')

    # ---- faults of the first review

    def in_shapes(self):
        self.open('104', '104/0')
        self.b.key('Escape')
        self.b.key('Escape')
        if not self.js('shaping(tab)'):
            self.b.key('m')
        self.ready()
        self.b.key('0')
        self.quiet()

    def slow(self, a, b):
        """As a hand drags: many steps, and seen by the page one by one."""
        self.b.drag(a, b, steps=10, pause=.04)
        self.quiet_frame()

    def count(self):
        return self.js('itemsOf(tab.state).length')

    def undo_all(self, step):
        while self.js('tab.undo.length') > step:
            self.b.key('z', CTRL)
        self.b.key('Escape')

    def by_nodes(self):
        """What one draws by nodes is not lost, whatever comes between."""
        b, js = self.b, self.js
        self.in_shapes()
        js("keepLast({kind: 'pond-edged'})")
        start, places = js('tab.undo.length'), [[300 + 70 * i, 1500 + 60 * (i % 2)] for i in range(4)]
        b.click(self.at("formOf(itemsOf(tab.state).find(i => i.tag === 'use' && hitAt(formOf(i).use.at) === 'item:' + i.id)).use.at"))
        self.ok('a stencil is chosen', js('tab.sel.length') == 1)

        def pen(n):
            b.key('p')
            for p in places[:n]:
                b.click(self.at(json.dumps(p)))
                time.sleep(.03)
            return js('tab.pen?.length')
        n = self.count()
        self.ok('four nodes', pen(4) == 4)
        b.key('z', CTRL)
        self.ok('Ctrl+Z takes back the last node and nothing else', js('tab.pen.length') == 3 and js('tab.undo.length') == start and js('tool') == 'pen')
        b.key('y', CTRL)
        b.key('Delete')
        self.ok('Delete too, and not the stencil that was chosen before', js('tab.pen.length') == 2 and self.count() == n)
        b.key('z', CTRL)
        b.key('z', CTRL)
        self.ok('back to none', js('tab.pen') is None and js('tab.undo.length') == start and js('tool') == 'pen')
        for k, mods, tool, mode in (('m', 0, 'select', 'labels'), ('r', 0, 'remark', 'shapes'), ('v', 0, 'select', 'shapes'), ('t', 0, 'stencil', 'shapes'), ('f', 0, 'free', 'shapes')):
            n = self.count()
            pen(4)
            b.key(k, mods)
            self.quiet_frame()
            self.ok(f'{k.upper()} ends the shape', self.count() == n + 1 and js('tab.pen') is None and (js('tool'), js('tab.mode')) == (tool, mode))
            b.key('Escape')
            if mode == 'labels':
                b.key('m')
                self.ready()
            b.key('z', CTRL)
            self.ok('one step of undo', self.count() == n)
        pen(2)
        b.key('t')
        self.ok('two nodes are too few: they stay, and it says so', js('tab.pen.length') == 2 and js("$('notes').textContent").startswith('The shape needs 3 nodes. The 2 so far stay'))
        b.key('p')
        b.key('s', CTRL)
        self.wait("!tab.saving && $('notes').textContent.includes('is saved')", 'saved')
        self.ok('Ctrl+S says it too, and keeps them', 'The shape needs 3 nodes. The 2 so far stay' in js("$('notes').textContent") and js('tab.pen.length') == 2 and self.count() == n)
        self.shot('too-few')
        b.click(self.at(json.dumps(places[2])))
        b.key('Enter')
        self.ok('P goes on with them', self.count() == n + 1 and js('formOf(oneItem(tab)).segs.length') == 4)
        b.key('z', CTRL)
        pen(4)
        self.open('230', '230/0')
        self.open('104', '104/0')
        self.ok('to another map and back: it is there', self.count() == n + 1 and js('tab.pen') is None)
        pen(4)
        b.key('Escape')
        self.ok('Esc drops it', self.count() == n + 1 and js('tab.pen') is None and js('tool') == 'select')
        b.key('z', CTRL)
        pen(4)
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        i = js('oneItem(tab).id')
        self.ok('Ctrl+S saves it', self.count() == n + 1 and i in self.decor())
        b.key('Delete')
        places[:] = [[x, y + 200] for x, y in places]
        pen(4)
        b.call('Page.navigate', url='about:blank')
        time.sleep(.3)
        b.call('Page.navigate', url=self.server.url)
        self.wait("typeof tab !== 'undefined' && tab?.map === '104/0' && !!tab.state", 'the page', 20)
        self.ok('the page is closed: the draft has it', self.count() == n + 1 and js('tab.dirty') and js("itemsOf(tab.state).some(i => i.attrs.d?.startsWith('M300,1700'))"))
        b.key('m')
        self.ready()
        js("select(tab, ['item:' + itemsOf(tab.state).find(i => i.attrs.d?.startsWith('M300,1700')).id])")
        b.key('Delete')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')

    def decor(self, key='104/0'):
        with open(os.path.join(self.repo, 'zones', key, 'decor.svg'), encoding='utf-8') as fh:
            return fh.read()

    def small_things(self):
        """Things of a few px on the screen move at the second and the third drag too."""
        b, js = self.b, self.js
        self.in_shapes()
        start = js('tab.undo.length')
        small = {'circle': {'cx': '400', 'cy': '1700', 'r': '6'}, 'rect': {'x': '500', 'y': '1700', 'width': '12', 'height': '10'}, 'line': {'x1': '600', 'y1': '1700', 'x2': '620', 'y2': '1712'},
                 'ellipse': {'cx': '700', 'cy': '1700', 'rx': '14', 'ry': '5'}, 'path': {'d': 'M800,1700 L814,1700 L808,1712 Z'}, 'use': {'href': '#rm-tuft', 'x': '900', 'y': '1700', 'width': '24', 'height': '16'}}
        for tag, attrs in small.items():
            cls = {} if tag == 'use' else {'class': 'rm-s-stair' if tag == 'line' else 'rm-f-ink_deco'}
            js(f"addItem(tab, {{id: 'hand.{tag}-test', area: null, layer: '{'stairs' if tag == 'line' else 'decorations'}', tag: '{tag}', attrs: {json.dumps({**attrs, **cls})}, inside: null}}); select(tab, [])")
            size = lambda: js(f"(b => [b[2] - b[0], b[3] - b[1]].map(r2))(formOf(item(tab, 'hand.{tag}-test')).box)")
            was, wrong = size(), []
            for way in ([30, 12], [-20, 15], [25, -10]):
                p = self.at(f"middleOf(formOf(item(tab, 'hand.{tag}-test')).box)")
                self.slow(p, [p[0] + way[0], p[1] + way[1]])
                q = self.at(f"middleOf(formOf(item(tab, 'hand.{tag}-test')).box)")
                wrong += [] if max(abs(q[k] - p[k] - way[k]) for k in (0, 1)) < 1.1 and max(abs(x - y) for x, y in zip(size(), was)) < .03 else [(way, p, q, size())]
            self.ok(f'a small {tag} of {was} px keeps its form over three drags {wrong}', not wrong and js('tab.sel') == [f'item:hand.{tag}-test'])
            if tag in ('circle', 'line'):
                self.shot(f'small-{tag}')
        js("select(tab, ['item:hand.circle-test'])")
        p = self.grip('radius', 0)
        self.slow(p, [p[0] + 20, p[1]])
        self.ok('its handle still makes a circle larger', abs(float(self.item('hand.circle-test')['attrs']['r']) - 6 - 20 / js('tab.view.z')) < 1)
        js("select(tab, ['item:hand.line-test'])")
        p, was = self.grip('node', 1), self.item('hand.line-test')['attrs']
        self.slow(p, [p[0] + 20, p[1]])
        now = self.item('hand.line-test')['attrs']
        self.ok('and an end of the line moves alone', now['x1'] == was['x1'] and float(now['x2']) > float(was['x2']) + 20)
        js("select(tab, ['item:hand.use-test'])")
        p = self.grip('size', 2)
        self.slow(p, [p[0] + 500, p[1] + 300])
        self.ok('a corner makes a stencil no larger than the slider', abs(js("formOf(oneItem(tab)).use.h") - 4 * 16) < .1 and js("$('panel').querySelector('input.num').value") == '400')
        self.undo_all(start)

    def one_below(self):
        """One more click at a place chooses what lies below."""
        b, js = self.b, self.js
        self.in_shapes()
        start, p = js('tab.undo.length'), self.at('[420, 1720]')
        for i, r in enumerate((60, 40, 20)):
            js(f"addItem(tab, {{id: 'hand.pile-{i}', area: null, layer: 'decorations', tag: 'circle', attrs: {{class: 'rm-f-ink_deco', cx: '420', cy: '1720', r: '{r}'}}, inside: null}})")
        b.key('Escape')
        got = []
        for _ in range(4):
            b.click(p)
            got.append(js('tab.sel[0]'))
            time.sleep(.6)
        self.ok(f'down the pile and from its top again: {got}', got[:3] == ['item:hand.pile-2', 'item:hand.pile-1', 'item:hand.pile-0'] and got[3] != got[2])
        b.key('Escape')
        for _ in range(2):
            b.click(p)
            time.sleep(.6)
        self.slow(p, [p[0] + 40, p[1]])
        self.ok('a drag then moves the one that is chosen', float(self.item('hand.pile-1')['attrs']['cx']) > 450 and self.item('hand.pile-2')['attrs']['cx'] == '420')
        self.undo_all(start)
        # a lake, chosen where nothing lies on it, and a tree on the lake
        js("addItem(tab, {id: 'hand.lake', area: null, layer: 'water', tag: 'path', attrs: {class: 'rm-f-pond', d: 'M300,1600 L600,1600 L600,1800 L300,1800 Z'}, inside: null})")
        js("addItem(tab, {id: 'hand.lone', area: null, layer: 'decorations', tag: 'use', attrs: {href: '#rm-tree', x: '430', y: '1680', width: '44', height: '52'}, inside: null})")
        b.key('Escape')
        b.click(self.at('[330, 1630]'))
        time.sleep(.6)
        p, tree = self.at('formOf(item(tab, "hand.lone")).use.at'), self.item('hand.lone')
        for way in (30, 12):
            q = js("formOf(item(tab, 'hand.lake')).box[0]")
            self.slow(p, [p[0] + way, p[1]])
            self.ok('the chosen lake is dragged on, also from the tree that lies on it', js("formOf(item(tab, 'hand.lake')).box[0]") > q + way and self.item('hand.lone') == tree and js('tab.sel') == ['item:hand.lake'])
        got = []
        for _ in range(2):
            time.sleep(.6)
            b.click(p)
            got.append(js('tab.sel[0]'))
        self.ok(f'and a click there chooses the tree, then what lies under it: {got}', got == ['item:hand.lone', 'item:hand.lake'])
        b.key('Escape')
        js("select(tab, ['item:hand.lake'])")
        b.click(p, mods=SHIFT)
        self.ok('Shift and a click takes the tree as well', js('tab.sel') == ['item:hand.lake', 'item:hand.lone'])
        self.undo_all(start)

    def at_the_edge(self):
        """No middle and no node gets off the map."""
        b, js = self.b, self.js
        self.in_shapes()
        start = js('tab.undo.length')
        js('zoomTo(.4)')
        js("panBy(200, 60)")
        self.quiet_frame()
        on = lambda: js("(f => (f.use ? [f.use.at] : [middleOf(f.box), ...f.segs.map(s => s.p)]).every(p => p.every(v => v >= 0 && v <= SIDE)))(formOf(oneItem(tab)))")
        b.key('t')
        b.click(self.at('[-200, 700]'))
        self.ok('a stencil put beside the map stands on its edge', on() and js('formOf(oneItem(tab)).use.at[0]') == 0)
        b.key('Escape')
        p = self.at('formOf(oneItem(tab)).use.at')
        self.slow([p[0] + 3, p[1]], [p[0] - 60, p[1] + 20])
        self.ok('it cannot be dragged off', on() and js('tab.sel.length') == 1)
        for _ in range(3):
            b.key('ArrowLeft', SHIFT)
        self.ok('nor pushed by the keys', on())
        js("keepLast({kind: 'pond'})")
        b.key('p')
        for q in ('[-150, 1000]', '[150, 1000]', '[150, 1200]', '[-150, 1200]'):
            b.click(self.at(q))
        b.key('Enter')
        self.ok('nor a node set outside', on() and js('formOf(oneItem(tab)).box[0]') == 0)
        b.key('n')
        p = self.at('nodesOf(formOf(oneItem(tab)).segs).nodes[1].p')
        self.slow(p, [p[0] - 200, p[1]])
        self.ok('nor a node that is dragged', on() and js('nodesOf(formOf(oneItem(tab)).segs).nodes[1].p[0]') == 0)
        for _ in range(2):
            b.key('ArrowLeft', SHIFT)
        self.ok('or pushed', on())
        b.key('Escape')
        self.undo_all(start)

    def a_group(self):
        """A copy of a group has no id of the first one in it."""
        b, js = self.b, self.js
        self.in_shapes()
        inside = '<path id="inner.a" class="rm-f-ink_deco" d="M400,1700 L440,1700 L420,1740 Z"/><circle class="rm-f-ink_deco" id="inner.b" cx="460" cy="1720" r="12"/>'
        js(f"addItem(tab, {{id: 'hand.group', area: null, layer: 'decorations', tag: 'g', attrs: {{}}, inside: {json.dumps(inside)}}})")
        b.key('c', CTRL)
        b.key('v', CTRL)
        b.key('d', CTRL)
        ids = re.findall(r'\sid="([^"]+)"', ' '.join(i['inside'] or '' for i in js('itemsOf(tab.state)')))
        self.ok(f'each id is there once: {ids}', sorted(ids) == ['inner.a', 'inner.b'] and js("itemsOf(tab.state).filter(i => i.tag === 'g').length") == 3)
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        ids = re.findall(r'\sid="([^"]+)"', self.decor())
        self.ok('in the file too', len(ids) == len(set(ids)))
        js("select(tab, itemsOf(tab.state).filter(i => i.tag === 'g').map(i => 'item:' + i.id))")
        b.key('Delete')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')

    def said(self):
        """What is too small for compose, or lies where it does not show, is said; and the sizes and names are those of tokens.json."""
        b, js = self.b, self.js
        self.in_shapes()
        start = js('tab.undo.length')
        with open(os.path.join(self.repo, 'assets/style/tokens.json'), encoding='utf-8') as fh:
            t = json.load(fh)
        w = t['woods']
        self.ok('the sizes of compose', js('FADE') == t['fills']['water']['fade_px'] and js('TREES') == {'size': w['size'], 'vary': w['vary'], 'clear': w['clear_px']})
        self.ok('what stands', js("[...STANDING].map(s => s.slice(4))") == w['standing'])

        def pen(kind, size):
            js(f"document.querySelectorAll('.note').forEach(e => e.remove()); keepLast({{kind: '{kind}'}})")
            b.key('p')
            for x, y in ((0, 0), (size, 0), (size, size), (0, size)):
                b.click(self.at(f'[{400 + x}, {1600 + y}]'))
            b.key('Enter')
            self.quiet_frame()
            return js("$('notes').textContent")
        self.ok('a narrow pond fades', 'faint on the finished map' in pen('pond', 50))
        self.shot('said-water')
        self.ok('its panel says where water lies', 'under the floor' in js("$('panel').textContent"))
        b.key('z', CTRL)
        self.ok('a wide one is not talked about', pen('pond', 150) == '')
        b.key('z', CTRL)
        self.ok('nor one with an edge', pen('pond-edged', 50) == '')
        b.key('z', CTRL)
        self.ok('a wood smaller than a tree', 'A tree needs 38 x 43 px' in pen('wood-tree', 30))
        b.key('z', CTRL)
        self.ok('a wood for a few', pen('wood-tree', 90) == '')
        b.key('z', CTRL)
        n = self.count()
        js("keepLast({kind: 'road'})")
        b.key('f')
        self.slow(self.at('[400, 1600]'), self.at('[700, 1650]'))
        self.ok('a road drawn as a line: draw round it', self.count() == n and 'draw all the way round it' in js("$('notes').textContent"))
        self.shot('said-road')
        b.key('Escape')
        # what stands lies over the rest, whatever its place in the file
        self.ok('as compose lays them', js("""(() => { const g = [...tab.stage.decor.items.children].at(-1), us = [...g.children]; return us.length === itemsOf(tab.state).filter(stands).length && us.every(e => e.localName === 'use'); })()"""))
        i = js("itemsOf(tab.state).filter(stands).map(i => i.id)[0]")
        js(f"select(tab, ['item:{i}'])")
        self.quiet_frame()
        self.ok('a tree has no buttons for an order that does not count', js("!$('panel').querySelector('[aria-label=\"Order\"]') && $('panel').textContent.includes('stands lower on the map is in front')"))
        self.undo_all(start)

    def back_in_place(self):
        """What was removed and saved goes back to its place in the order."""
        b, js = self.b, self.js
        self.in_shapes()
        was = js('itemsOf(tab.state).map(i => i.id)')
        # three in a row of one area, so that what stood before the third is gone as well
        k = js("itemsOf(tab.state).findIndex((i, n, all) => n > 3 && [-1, 1, 2, 3].every(d => all[n + d]?.area === i.area))")
        ids = was[k:k + 3]
        js(f"select(tab, {json.dumps(['item:' + i for i in ids])})")
        b.key('Delete')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'removed and saved')
        self.open('230', '230/0')
        b.call('Page.reload')
        self.wait("typeof tab !== 'undefined' && !!tab?.state", 'the page', 20)
        self.in_shapes()
        gone = js("tab.state.decor.removed.map(i => [i.id, i.after])")
        self.ok(f'the state has the old places: {gone}', dict(gone).get(ids[0]) == was[k - 1] and dict(gone).get(ids[2]) == ids[1])
        for i in (ids[2], ids[0], ids[1]):
            js(f"itemBack(tab, '{i}')")
        self.ok('each is where it was', js('itemsOf(tab.state).map(i => i.id)') == was and js("itemsOf(tab.state).every(i => !('after' in i))"))
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('in the file too', js('itemsOf(tab.state).map(i => i.id)') == was)
        # the first of an area and one that stood after it: all that was before the second is gone too
        first, text = js("(l => { const lake = l.find(i => i.id === 'water.lake'); return l.filter(i => i.area === lake.area).slice(0, 2).map(i => i.id); })(itemsOf(tab.state))"), self.decor()
        for i in reversed(first):
            js(f"select(tab, ['item:{i}'])")
            b.key('Delete')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'removed and saved')
        for i in reversed(first):
            js(f"itemBack(tab, '{i}')")
        self.ok(f'{first}, the second one first: both are where they were', js('itemsOf(tab.state).map(i => i.id)') == was)
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('and the file is as before', self.decor() == text)

    def order_alone(self):
        """A draft in which only the order is another is a change, also when the file changed since."""
        b, js = self.b, self.js
        self.in_shapes()
        i = js("itemsOf(tab.state).find(i => !stands(i) && neighbour(tab, i.id, 2)?.area === i.area).id")
        js(f"select(tab, ['item:{i}'])")
        b.key('PageUp', SHIFT)
        want = js('itemsOf(tab.state).map(i => i.id)')
        self.ok('to the front', js('tab.dirty') and want != js('tab.base.state.decor.items.map(i => i.id)'))
        self.wait('!tab.touched && !tab.keeping', 'the draft is kept')
        self.ok('the page tells it from the files', not js('alike(tab.state, tab.base.state)'))
        b.call('Page.navigate', url='about:blank')
        path = os.path.join(self.repo, 'zones/104/0/decor.svg')
        text = self.decor()
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(text.replace('</svg>', '<!-- somebody was here --></svg>'))
        b.call('Page.navigate', url=self.server.url)
        self.wait("!!document.querySelector('dialog[open]')", 'the question about the changed file', 20)
        self.shot('order-asked')
        self.button('Put my changes on the new files')
        self.wait("$('notes').textContent.includes('are on the new files') && !document.querySelector('dialog[open]')", 'they are on it', 20)
        self.ok('the order is still another', js('tab.dirty') and js('itemsOf(tab.state).map(i => i.id)') == want)
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('and saved', js('itemsOf(tab.state).map(i => i.id)') == want)

    def compose_while_drawing(self):
        """A compose that ends leaves what one is doing alone."""
        b, js = self.b, self.js
        self.in_shapes()
        js("keepLast({kind: 'pond-edged'})")
        b.key('s', CTRL | SHIFT)
        self.wait('!!tab.job', 'compose begins')
        b.key('p')
        for q in ('[400, 1600]', '[500, 1600]', '[500, 1700]'):
            b.click(self.at(q))
        self.wait('!tab.job', 'compose ends', 180)
        self.wait("$('notes').textContent.includes('is composed')", 'the note')
        self.shot('composed-while-drawing')
        self.ok('the pen and its nodes stay, and there is a note', js('tool') == 'pen' and js('tab.pen.length') == 3 and not js('tab.compare'))
        self.button('Compare before and after')
        self.wait('tab.compare', 'the comparison')
        self.ok('asked for, it opens, and the shape is there', js('tab.pen') is None and js('oneItem(tab)?.attrs.class') == 'rm-f-pond rm-s-water_edge')
        self.shot('back-to-shapes')
        self.button('Back to the shapes')
        self.ok('back', not js('tab.compare') and js('shaping(tab)'))
        b.key('z', CTRL)

    def held_back(self):
        """The pictures of a map take two seconds to come: until then the old ones stay, and nobody sees a map without its land."""
        b, js = self.b, self.js
        self.in_shapes()
        self.pictures()
        path = os.path.join(self.shots, 'held.png')
        # each frame: whether a picture of the land is shown that has not come
        js("""window.empty = []; window.frames = 0; (function look() { requestAnimationFrame(look); frames++; const s = onPage; if ($('stage').hidden || !s) return;
          for (const e of [s.below, s.decor?.bare]) if (e && e.style.visibility !== 'hidden' && (!e.isConnected || !e.complete || !e.naturalWidth)) empty.push(e.src);
          if (s.below.style.visibility === 'hidden' && s.decor?.bare.style.visibility === 'hidden') empty.push('nothing'); })(); 0""")
        b.call('Network.enable')
        late = lambda ms: b.call('Network.emulateNetworkConditions', offline=False, latency=ms, downloadThroughput=-1, uploadThroughput=-1)
        lake = [int(v) for v in self.at('[1000, 660]') + self.at('[1100, 760]')]

        def colour():
            b.shot(path)
            return Image.open(path).convert('RGB').crop(lake).resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))

        def watched(what, over, least):
            """Until `over`, look at the lake again and again: it is there all the time."""
            was, far, n, t0 = colour(), 0, 0, time.time()
            while not js(over) and time.time() - t0 < 90:
                far, n = max(far, max(abs(p - q) for p, q in zip(was, colour()))), n + 1
            took, now = time.time() - t0, colour()
            far = max(far, max(abs(p - q) for p, q in zip(was, now)))
            self.ok(f'{what}: {took:.1f} s, seen {n} times, the lake differs by {far} at most', took > least and far < 12 and js('empty') == [])

        def composed():
            b.key('s', CTRL | SHIFT)
            self.wait('!!tab.job', 'compose begins')
            self.wait('!tab.job', 'compose ends', 180)

        js("keepLast({kind: 'pond-edged'})")
        b.key('t')
        b.click(self.at('[700, 1650]'))
        b.key('p')
        late(2000)
        composed()
        b.key('p')
        b.click(self.at('[400, 1600]'))
        self.wait('!!tab.next', 'the new pictures are on their way', 20)
        self.ok('the old ones are shown', js('onPage === tab.stage && !tab.next.ready'))
        watched('a compose ends in Shapes', '!tab.next', 1)
        self.shot('held-shapes')
        b.key('Escape')
        self.ok('the page is of the new pictures', js('same(tab.stage.pics, tab.doc.pics) && onPage === tab.stage && $("stage").contains(tab.stage.below)'))
        late(0)
        b.key('m')
        b.key('Escape')
        js("commit(tab, setItem(tab.state, itemsOf(tab.state).find(i => i.id.startsWith('hand.tower')).id, i => movedItem(i, [30, 0])), [])")
        self.quiet_frame()
        self.ok('in Labels the changed shape shows', js('ownShapes(tab) && !shaping(tab)'))
        late(2000)
        composed()
        self.wait('!!tab.next', 'the new pictures are on their way', 20)
        self.ok('the changed shape stays to be seen', js('ownShapes(tab) && tab.stage.below.style.visibility') == 'hidden')
        b.key('Escape')
        self.quiet_frame()
        watched('a compose ends in Labels', '!tab.next', 1)
        self.quiet_frame()
        self.ok('then the picture of the map has it', js("!ownShapes(tab) && tab.stage.below.style.visibility") == '')
        b.key('m')
        self.quiet_frame()
        self.ok('to Shapes: the land without them is on its way', not js('tab.stage.decor.ready'))
        watched('to Shapes', 'tab.stage.decor.ready && !asked', 1)
        b.key('m')
        js("closeTab(tabs.find(t => t.map === '82/0'))")
        self.wait("!tabs.some(t => t.map === '82/0')", 'one map is closed')
        js("openMap('82/0')")
        self.wait("tab.map === '82/0' && !!tab.state && !asked", 'it is opened again', 20)
        self.ok('a map that is opened waits for its land', js("$('stage').hidden && !$('wait').hidden && $('wait').textContent") == 'Opening the map ...')
        self.shot('held-opening')
        self.wait("!$('stage').hidden", 'its land', 30)
        js("openMap('104/0')")
        self.wait('!asked', 'painted')
        self.ok('back to a map that was open: it is there at once', js("!$('stage').hidden && onPage === tab.stage && tab.stage.below.complete"))
        late(0)
        time.sleep(.5)
        self.ok(f'no frame of {js("frames")} without the land {js("empty")}', js('empty') == [])
        os.remove(path)

    # ---- glows
    def slide(self, name, a, b):
        """Drag the slider from one share of its length to another."""
        find = f"document.querySelector('#panel input[type=range][aria-label=\"{name}\"]')"
        self.wait(f'!!{find}', f'the slider {name}')
        p = self.js(f"(() => {{ const e = {find}; e.scrollIntoView({{ block: 'center' }}); const r = e.getBoundingClientRect(); return [r.left, r.top + r.height / 2, r.width]; }})()")
        self.b.drag([p[0] + p[2] * a, p[1]], [p[0] + p[2] * b, p[1]])
        self.quiet()

    def number(self, name, v):
        self.field(name)
        self.b.key('a', CTRL)
        self.b.type(str(v))
        self.b.key('Enter')
        self.quiet()

    def glow_of_labels(self):
        b, js = self.b, self.js
        i = js("""(() => { const all = tab.state.labels.filter(e => tab.stage.nodes.has(e.id)), of = k => all.filter(e => labelKind(e) === k).length;
            return all.filter(e => hitAt(centre(KINDS.label.geom(tab, e.id))) === 'label:' + e.id).sort((a, b) => of(labelKind(b)) - of(labelKind(a)))[0].id; })()""")
        b.click(self.middle(i))
        kind, n = js(f"labelKind(entry(tab, '{i}'))"), js('tab.undo.length')
        opacity = lambda j: float(js(f"tab.stage.nodes.get('{j}').glow.getAttribute('opacity')"))
        self.slide('Width', .3, .5)
        self.ok('a slider sets the width of this one alone, one step', 8 < self.label(i)['look']['glow']['width_px'] < 12 and js('tab.undo.length') == n + 1 and js('Object.keys(tab.state.glow).length') == 0)
        self.number('Strength in %', 90)
        self.ok('a typed number counts, and is drawn', self.label(i)['look']['glow']['strength'] == .9 == opacity(i))
        self.shot('glow-label')
        cut = js("""tab.state.labels.filter(e => { const n = tab.stage.nodes.get(e.id); if (!n) return false; const b = n.glow.getBBox(), [x, y, w, h] = ['x', 'y', 'width', 'height'].map(k => +n.filter.getAttribute(k));
            return b.x < x || b.y < y || b.x + b.width > x + w || b.y + b.height > y + h; }).map(e => e.id)""")
        self.ok(f'no glow is cut off, of a turned label neither: {cut}', js("tab.state.labels.some(e => shownOf(tab, e)?.d.turn)") and not cut)
        self.button('All of its kind')
        self.number('Strength in %', 20)
        self.ok('one value for the kind, no copy on each', js('tab.state.glow') == {kind: {'strength': .2}} and js("tab.state.labels.filter(e => e.look?.glow).length") == 1)
        same = js(f"tab.state.labels.filter(e => labelKind(e) === '{kind}' && e.id !== '{i}' && tab.stage.nodes.has(e.id)).map(e => e.id)")
        self.ok(f'{len(same)} others of the kind follow at once, the one with its own does not', len(same) > 1 and all(opacity(j) == .2 for j in same) and opacity(i) == .9)
        other = js(f"tab.state.labels.find(e => e.id !== '{i}' && labelKind(e) === '{kind}').id")
        js(f"select(tab, ['label:{other}'])")
        self.quiet()
        self.ok('for another one it is only that one again', js("[...document.querySelectorAll('#panel button')].find(b => b.textContent === 'Only this one').getAttribute('aria-pressed')") == 'true')
        js(f"select(tab, ['label:{i}'])")
        self.quiet()
        self.button('All of its kind')
        self.button('Take their own glow away')
        self.quiet()
        self.ok('now all are as their kind', not self.label(i).get('look', {}).get('glow') and opacity(i) == .2)
        b.key('z', CTRL)
        self.ok('undo', self.label(i)['look']['glow']['strength'] == .9)
        b.key('z', CTRL)
        self.ok('undo of the kind', js('Object.keys(tab.state.glow).length') == 0)
        b.key('y', CTRL)
        self.ok('redo', js('tab.state.glow') == {kind: {'strength': .2}})
        self.button('Only this one')
        self.button('Width, softness, strength and colour as they usually are')
        self.ok('the usual look', not self.label(i).get('look', {}).get('glow'))
        b.key('z', CTRL)
        self.quiet()
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('the file has both', self.file('230/0', 'labels.json')['glow'] == {kind: {'strength': .2}} and self.saved('230/0', i)['look']['glow']['strength'] == .9)

    def glow_of_shapes(self):
        b, js = self.b, self.js
        self.open('102/0', '102/0')
        self.button('Edit stencils')
        self.ready()
        i, k = js("(() => { const all = itemsOf(tab.state).filter(i => i.attrs.href === '#rm-conifer' && hitAt(formOf(i).use.at) === 'item:' + i.id).map(i => i.id); return [all[0], all[1]]; })()")
        self.zoom(i, 2)
        b.click(self.at(f"formOf(item(tab, '{i}')).use.at"))
        self.number('Width in px', 6)
        self.number('Softness in %', 0)
        self.ok('in data-glow, in the order of the file', self.item(i)['attrs']['data-glow'] == 'width_px:6;softness:0')
        around = lambda j, what: js(f"(() => {{ const n = tab.stage.decor.nodes.get('{j}'), e = n.around; return {what}; }})()")
        self.ok('a line round its shapes grows it, by 6 px on each side', abs(float(around(i, "parseFloat(e.style.getPropertyValue('--grow'))")) * float(around(i, "Math.abs(e.transform.baseVal.consolidate().matrix.a)")) - 12) < .1)
        js("(() => { const e = document.querySelector('#panel input[type=color]'); e.value = '#ff0000'; e.dispatchEvent(new Event('input')); e.dispatchEvent(new Event('change')); })()")
        self.quiet()
        self.ok('a colour lies over the lines, and not in the fills', self.item(i)['attrs']['data-glow'].endswith(';colour:#ff0000') and around(i, 'e.parentNode === tab.stage.decor.tints.standing'))
        self.shot('glow-shape')
        self.ok('what gives way to paper is filled under it, and only there', js("(() => { const all = [...tab.stage.decor.nodes.values()].filter(n => n.fill); return all.length > 0 && all.every(n => getComputedStyle(n.e).fill === 'none' && getComputedStyle(n.fill).fill !== 'none'); })()"))
        self.button('All of its kind')
        self.number('Strength in %', 100)
        self.ok('every conifer follows at once', js("itemsOf(tab.state).filter(i => i.attrs.href === '#rm-conifer').every(i => tab.stage.decor.nodes.get(i.id).around.getAttribute('opacity') === '1')") and 'data-glow' not in self.item(k)['attrs'])
        self.button('Only this one')
        b.key('s', CTRL)
        self.wait('!tab.saving && !tab.dirty', 'saved')
        self.ok('the file has both', self.file('102/0', 'labels.json')['glow'] == {'conifer': {'strength': 1}} and
                data_of(os.path.join(self.repo, 'zones/102/0/decor.svg')).decode().count('data-glow="width_px:6;softness:0;colour:#ff0000"') == 1)
        self.b.call('Page.reload')
        self.wait("typeof tab !== 'undefined' && tab?.map === '102/0' && !!tab.state && tab.stage?.ready", 'open again', 30)
        self.ok('saved and not composed: the page draws the shapes itself', js('ownShapes(tab)'))

    def glow_under_its_own(self):
        """A stencil that does not stand over the others, as a waterfall: a colour round it lies under it, and over what is before it."""
        js = self.js
        self.open('25/0', '25/0')
        self.button('Edit stencils')
        self.ready()
        i = js("itemsOf(tab.state).find(i => i.attrs.href === '#rm-waterfall').id")
        js(f"commit(tab, setItem(tab.state, '{i}', x => withAttrs(x, {{ 'data-glow': 'width_px:9;colour:#00ff00' }})))")
        self.quiet()
        self.ok('the colour is right under the waterfall', js(f"(() => {{ const n = tab.stage.decor.nodes.get('{i}'); return n.around.parentNode.nextSibling === n.e && !stands(n.i); }})()"))
        js(f"commit(tab, setItem(tab.state, '{i}', x => withAttrs(x, {{ 'data-glow': undefined }})))")
        self.quiet()
        self.ok('and gone again', js(f"(() => {{ const n = tab.stage.decor.nodes.get('{i}'); return n.around.parentNode === tab.stage.decor.groups.paper && !tab.dirty; }})()"))

    def glow_of_arrows(self):
        """The rings of the page are those of compose."""
        js = self.js
        for v in ({'width_px': 4, 'softness': .6, 'strength': .9}, {'width_px': 20, 'softness': 1, 'strength': 1}, {'width_px': 3, 'softness': 0, 'strength': .5}, {'width_px': .2, 'softness': 1, 'strength': 1}):
            page, ours = js(f'rings({json.dumps(v)})'), arrows.rings(v)
            self.ok(f'the rings of {v}', len(page) == len(ours) and all(abs(x - y) < .001 for a, c in zip(page, ours) for x, y in zip(a, c)))
        self.open('176/4', '176/4')
        self.wait("tab?.map === '176/4' && !!tab.state && tab.stage?.ready", 'open', 30)
        self.button('Edit stencils')
        self.ready()
        i = js("itemsOf(tab.state).find(i => /-way$/.test(i.attrs.href)).id")
        self.zoom(i, 3)
        js(f"select(tab, ['item:{i}'])")
        n = js(f"tab.stage.decor.nodes.get('{i}').around.childElementCount")
        self.slide('Width', .2, .6)
        self.ok('a wider glow has more rings, under the lines', js(f"tab.stage.decor.nodes.get('{i}').around.childElementCount") > n and js(f"tab.stage.decor.nodes.get('{i}').around.parentNode === tab.stage.decor.groups.light"))
        self.button('Width: the usual one')
        self.quiet()
        self.ok('and back', js(f"tab.stage.decor.nodes.get('{i}').around.childElementCount") == n and 'data-glow' not in self.item(i)['attrs'] and not js('tab.dirty'))
        self.shot('glow-arrow')

    def walls_under_arrows(self):
        """A wall fades where a red arrow crosses it, whatever is done to the arrow, and is whole again when it is gone. How it looks beside
        the finished map is looked at by eye, and that it fades the same lines is tested in test_arrowfade."""
        b, js, i = self.b, self.js, 'drop-n'
        js("select(tab, [])")

        def crossed(who=i):
            """Where the walls fade under an arrow as it is now, as the mask has it; None for one without a part in it."""
            self.wait("!tab.stage.decor.asking && !asked", 'the server said which walls it crosses')
            return js(f"(() => {{ const n = tab.stage.decor.nodes.get('{who}'); return n?.fade?.isConnected ? n.fade.querySelector('clipPath path').getAttribute('d') : null; }})()")

        def lighter():
            """How much lighter the mask makes what is on the screen."""
            sums = []
            for mask in ('', js('tab.stage.decor.lines.style.mask')):
                js(f"tab.stage.decor.lines.style.mask = {json.dumps(mask)}")
                time.sleep(.3)
                path = os.path.join(self.shots, 'mask.png')
                b.shot(path)
                with Image.open(path) as im:
                    sums.append(sum(v * n for v, n in enumerate(im.convert('L').histogram())))
            os.remove(path)
            return sums[1] - sums[0]
        do = lambda change: (js(f"commit(tab, setItem(tab.state, '{i}', i => writeUse(i, (u => ({{ ...u, {change} }}))(formOf(i).use))), [])"), self.quiet())
        self.zoom(i, 2)
        there = crossed()
        self.ok('the wall that the arrow crosses fades', bool(there) and lighter() > 0)
        self.shot('wall-fades')
        p = self.at(f"formOf(item(tab, '{i}')).use.at")
        b.click(p)
        b.drag(p, [p[0] + 30, p[1]])
        moved = crossed()
        self.ok('it moves, and the wall fades at the new place alone', moved and moved != there)
        b.drag([p[0] + 30, p[1]], [p[0] + 30, p[1] + 150])
        self.ok('off the wall: all of it is whole', crossed() == '')
        self.undone(0)
        self.ok('undone', crossed() == there)
        for what, change in (('turned', 'turn: u.turn + 40'), ('smaller', 'w: u.w * .7, h: u.h * .7'), ('mirrored', 'flip: !u.flip')):
            do(change)
            now = crossed()
            self.undone(0)
            self.ok(f'{what}, and undone', now and now != there and crossed() == there)
        js(f"select(tab, ['item:{i}'])")
        for name, v in (('Strength in %', 0), ('Width in px', 0)):
            self.number(name, v)
            self.ok(f'{name}: 0: no glow, and the wall is whole', crossed() is None)
            self.undone(0)
        self.number('Strength in %', 20)
        self.ok('a weak glow fades the wall as any other', crossed() == there)
        self.number('Width in px', 12)
        self.ok('a wide one fades more of it', len(crossed()) and js(f"tab.stage.decor.nodes.get('{i}').fade.lastChild.querySelector('path').getAttribute('stroke-width')") == '24')
        self.undone(0)
        b.key('Delete')
        self.quiet()
        self.ok('removed: the wall is whole', js(f"!tab.stage.decor.nodes.has('{i}') && ![...tab.stage.decor.fade.children].some(e => e.querySelector('clipPath path')?.getAttribute('d') === {json.dumps(there)})"))
        self.undone(0)
        self.ok('and fades again', crossed() == there)
        js("select(tab, [])")
        b.key('t')
        self.button('Two-way arrow')
        q = js(f"add(formOf(item(tab, '{i}')).use.at, [60, 0])")
        b.click(self.at(json.dumps(q)))
        b.key('v')
        self.quiet()
        new = js("itemsOf(tab.state).find(i => i.attrs.href === '#rm-two-way')?.id")
        js(f"commit(tab, setItem(tab.state, '{new}', i => writeUse(i, {{ ...formOf(i).use, turn: 90 }})), [])")
        self.quiet()
        self.ok('a new arrow fades it too', bool(crossed(new)))
        self.shot('wall-fades-twice')
        self.undone(0)
        self.ok('all as it was', crossed() == there and not js('tab.dirty'))

    def git(self):
        return subprocess.run(['git', '-C', self.repo, 'status', '--porcelain', '--', 'zones'], stdout=subprocess.PIPE, encoding='utf-8').stdout.replace(' M ', '').replace('?? ', '').split('\n')[:-1]


if __name__ == '__main__':
    drive_edit.main(Parts, __doc__)
