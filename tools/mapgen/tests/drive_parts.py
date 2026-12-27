"""python -m tools.mapgen.tests.drive_parts CHECKOUT [--shots DIR] [--reset]: drives the remarks and the shapes of the page of `mg edit`.

Like drive_edit, whose browser and rules it has: a throwaway checkout, with the maps 230/0, 245/0, 82/0, 104/0 and 123/0. It places remarks, writes and
draws, saves them and looks at the files; then it moves, turns, reshapes, adds and removes stencils and shapes, saves, composes, and looks
at the file and at the new picture.
"""
import json
import os
import time

from . import drive_edit
from .drive_edit import ALT, CTRL, SHIFT, Drive


class Parts(Drive):
    def run(self):
        b, js = self.b, self.js
        b.call('Page.navigate', url=self.server.url)
        self.wait("typeof START !== 'undefined' && START.maps.length > 0 && !!document.querySelector('#empty input')", 'the start page')
        b.type('230')
        b.key('Enter')
        self.wait("tab?.map === '230/0' && !!tab.state", '230/0 opens', 30)
        self.quiet()
        self.pictures()
        self.remarks()
        self.remarks_there()
        self.ok('no error in the page' + ''.join('\n' + e for e in b.errors), not b.errors)

    def pictures(self):
        self.wait('[...document.querySelectorAll("#stage > img")].every(i => i.complete && i.naturalWidth)', 'the pictures', 30)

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
        self.button('Spalose')
        self.wait("document.activeElement.classList.contains('remark')", 'the text of the remark')
        b.type('Move this wall to the left')
        self.shot('remark')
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
        b.mouse('Released', [p[0] + 118, p[1]])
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
        k = js('tab.undo.length')
        b.key('Delete')
        self.ok('Delete takes the chosen drawing', js('oneRemark(tab).drawings.length') == 3)
        b.key('z', CTRL)
        self.ok('undo brings it back', js('oneRemark(tab).drawings.length') == 4 and js('tab.undo.length') == k)
        js("document.querySelector('#panel select').value = 'cartographer'; document.querySelector('#panel select').dispatchEvent(new Event('change'))")
        self.ok('for the cartographer, and still chosen', js('oneRemark(tab).role') == 'cartographer')
        b.key('h')
        self.quiet()
        self.ok('H hides them', js('pins') is False and js("!hitAt([700, 900 - HEAD_UP / tab.view.z])?.startsWith('remark')") and js("!$('over').innerHTML.includes(REMARK)"))
        self.shot('hidden')
        js("document.querySelectorAll('.remarks button')[0].click()")
        self.ok('the list shows them again and goes there', js('pins') and js('!!oneRemark(tab)'))
        self.shot('went-there')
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
        js("showRemark(tab, 'cartographer:move-this-wall-to-the')")
        b.key('c', CTRL)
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
        b.key('v', CTRL)
        self.ok('a copied remark goes to another map', js('oneRemark(tab).text') == 'Move this wall to the left' and js('oneRemark(tab).id') == '_1' and js('tab.state.remarks.length') == n + 1)
        self.wait('!tab.touched && !tab.keeping', 'the draft is kept')
        b.call('Page.reload')
        self.wait("typeof tabs !== 'undefined' && tabs.length === 2 && tab?.map === '245/0' && !!tab.state", 'the page again', 20)
        self.ok('the draft has it', js('tab.dirty') and js("remark(tab, 'cartographer:_1').drawings.length") == 4)

    def git(self):
        import subprocess
        return subprocess.run(['git', '-C', self.repo, 'status', '--porcelain', '--', 'zones'], stdout=subprocess.PIPE, encoding='utf-8').stdout.replace(' M ', '').replace('?? ', '').split('\n')[:-1]


if __name__ == '__main__':
    drive_edit.main(Parts, __doc__)
