"""SPEC 48: a run for a regeneration ticket. A change by hand on master stays: found in each file, told to the roles, and a whole run
with canned outputs on a finished map, up to the pull request's text. No session and no GitHub."""
import json
import os
import unittest
from unittest import mock

from lxml import etree

from tools.mapgen import late as L, made, mapqueue as Q, rendered as RD, svgpatch as P, ticket as T
from tools.mapgen.tests import test_alternate as TA, test_compose as TC, test_review as TR, test_run as RUN, test_sandbox as TS
from tools.mapgen.tests.fakegh import FakeGh
from tools.mapgen.tests.test_advance import ME

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">%s</svg>'
WALL = 'M20,20 L220,20'


def shapes(body, side=512):
    return T.shapes((SVG % (side, side, body)).encode())


class Shapes(unittest.TestCase):
    def test_what_is_the_same(self):
        a = shapes('<g id="walls"><path id="w" d="M20,20 L220,20" style="fill:none"/></g>')['w']
        for other, alike in (('<path id="w" style="fill:none" d="m 20.001,20 h 200"/>', True), ('<path id="w" d="M20,20 L221,20" style="fill:none"/>', False),
                             ('<path id="w" d="M20,20 L220,20" style="fill:red"/>', False), ('<path id="w" d="M20,20 L220,20 Z" style="fill:none"/>', False)):
            with self.subTest(other):
                self.assertEqual(T.same(a, shapes(f'<g id="walls">{other}</g>')['w']), alike)
        self.assertFalse(T.same(a, shapes('<g id="walls" transform="translate(3,0)"><path id="w" d="M20,20 L220,20" style="fill:none"/></g>')['w']))
        self.assertFalse(T.same(a, None))

    def test_what_compose_carries_over_is_not_looked_at(self):
        self.assertEqual(list(shapes('<defs><path id="a"/></defs><g id="walls"><g id="walls.art"><path id="b"/></g><g id="x.vec"><path id="c"/></g>'
                                     '<g id="walls.gen"><path id="d"/><path/></g></g>')), ['d'])

    def test_a_shape_that_compose_draws_as_a_group(self):
        a, b = (shapes(f'<g id="walls"><g id="w"><path d="M20,20 L{x},20"/><path d="M0,0 L9,9"/></g></g>') for x in (220, 230))
        self.assertEqual(list(a), ['w'])
        self.assertEqual([(e['id'], e['box']) for e in T.differ(a, b, 'map.svg', lambda i, s: 'x')], [('w', [0, 0, 920, 80])])

    def test_the_box_is_in_px(self):
        old, new = shapes(''), shapes('<g id="walls"><path id="w" d="M20,20 L220,40"/></g>')
        [e] = T.differ(old, new, 'map.svg', lambda i, s: 'cartographer')
        self.assertEqual((e['how'], e['box']), ('new', [80, 80, 880, 160]))
        self.assertEqual([x['how'] for x in T.differ(new, old, 'map.svg', lambda i, s: 'x')], ['taken out'])

    def test_changed_svg(self):
        s = shapes('<g transform="translate(5,0)"><path id="w" d="M20,20 L220,40" transform="rotate(9)"/></g>')['w']
        root = etree.fromstring(T.changed_svg([T._px(s, 'map.svg', 'w')]).encode())
        [g] = root.findall(f'{T.SVG}g')
        self.assertEqual((g.get('data-of'), g.get('transform'), root.get('viewBox')), ('map.svg', 'scale(4) translate(5,0)', '0 0 2048 2048'))
        self.assertEqual(g[0].get('transform'), 'rotate(9)')


class Run(RUN.Base):
    """A finished map whose files somebody changes on master; then a claim and a run."""
    def setUp(self):
        super().setUp()
        self.gh = FakeGh()
        hub = lambda *a, **kw: Q.GitHub(run=self.gh.run, sleep=lambda s: None)
        for p in (mock.patch('tools.mapgen.compose.build', side_effect=self.draw), mock.patch('tools.mapgen.ticket.GitHub', hub, create=True)):
            p.start()
            self.addCleanup(p.stop)
        self.hub, real = hub(), T.number
        p = mock.patch('tools.mapgen.ticket.number', lambda b: real(b, self.hub))
        p.start()
        self.addCleanup(p.stop)
        self.review(1)
        code, text = self.go()
        self.assertEqual(code, 0, text)
        self.commit('its picture')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')

    def draw(self, bundle, repo='.', **kw):
        """compose: the map from the roles' files, with nothing of what somebody did in map.svg."""
        with open(os.path.join(bundle.zone, 'map.svg'), 'w') as fh:
            fh.write(self.map_svg())
        return os.path.join(bundle.zone, 'map.svg')

    def map_svg(self, wall=WALL):
        return TR.MAP.replace('<path d="M20,20 L220,20"', f'<path id="wall-1" d="{wall}"')

    def compose(self, bundle):
        got = super().compose(bundle)
        made.record(bundle, 'compose', [self.draw(bundle)])      # as compose does, else the times of the commits decide what is old
        return got

    def commit(self, what):
        self.git('add', '-A', '--', 'zones')
        self.git('commit', '-q', '--allow-empty', '-m', what, env={**os.environ, **ME})
        return self.git('rev-parse', 'HEAD')

    def by_hand(self, **files):
        """Change files of the map on master; its ticket is opened and claimed."""
        a = self.git('rev-parse', 'HEAD')
        for name, text in files.items():
            with open(os.path.join(self.b.zone, name.replace('__', '.')), 'w') as fh:
                fh.write(text)
        c = self.commit('by hand')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        said = []
        Q.push(RD.Repo(self.root), self.hub, a, c, say=said.append)
        self.gh.comment(max(self.gh.issues), 'kind: review-loop')             # else what compose reads is compose-only, with no run
        self.assertTrue(Q.claim(self.hub, '900/0', 'Bev', self.root)[0], said)
        self.issue = T.load('900/0', self.root)['issue']
        return c

    def again(self, *roles, **kw):
        """The run for the ticket; the roles hand in what they started from. Returns (code, text)."""
        for i, role in enumerate(('surveyor', 'cartographer', 'decorator', 'reviewer')):
            if role in roles and role != 'reviewer':
                self.can(role, 1, **{n: self.read(n) for n in {'cartographer': ('drawing.svg',), 'decorator': ('decor.svg', 'labels.json')}.get(role, ())})
        self.review(1, **kw)
        return self.go()

    def read(self, name):
        with open(os.path.join(self.b.zone, name)) as fh:
            return fh.read()

    def first_message(self, role):
        return self.message(role, 1)

    def test_a_drawing_changed_by_hand(self):
        drawing = TS.PX_DRAWING.replace('L880,80 L880,272', 'L900,80 L900,272')
        c = self.by_hand(drawing__svg=drawing)
        code, text = self.again()
        self.assertEqual(code, 0, text)
        self.assertIn('a new run: the last one is over', text)
        self.assertEqual(self.ran(), ['reviewer1'])
        said = self.first_message('reviewer')
        self.assertIn('files of this map changed on master since its last run (zones/900/0/drawing.svg)', said)
        self.assertIn('Those changes are wanted.', said)
        self.assertRegex(said, r'- changed: wall-1 \([A-Z]-\d+/\w+, px 80 80 900 480\), of the cartographer')
        self.assertEqual(self.read('drawing.svg'), drawing)
        self.assertEqual(len(c), 40)

    def test_labels_changed_by_hand(self):
        self.by_hand(labels__json=json.dumps({'units': 'px', 'labels': [{'id': 'gate', 'type': 'place', 'anchor': {'map': [400, 300]}, 'label': {'text': 'Gate'}}]}))
        code, text = self.again()
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['reviewer1'])
        self.assertIn('- new: gate', self.first_message('reviewer'))
        self.assertIn('gate', self.read('labels.json'))

    def test_feedback_of_an_editor(self):
        """The role it is for works first, and has it in its message as always."""
        self.by_hand(decorator__feedback__json=json.dumps({'format': 'remapster-feedback/1', 'role': 'decorator', 'remarks': [
            {'id': 'pond', 'by': 'Akaden', 'at': '2026-12-24', 'kind': 'draw', 'text': 'A smaller pond', 'why': 'asked for'}]}))
        code, text = self.again('decorator', remarks=[{'id': 'decorator:pond', 'text': 'It is smaller.'}])
        self.assertEqual(code, 0, text)
        self.assertEqual(self.ran(), ['decorator1', 'reviewer1'])
        self.assertIn('Feedback for you, in decorator.feedback.json: decorator:pond', self.first_message('decorator'))

    def test_a_title_moved_by_hand_needs_compose_and_the_review(self):
        self.by_hand(title__json='{"by_hand": true}')
        n = len(self.composed)
        code, text = self.again()
        self.assertEqual(code, 0, text)
        self.assertEqual((self.ran(), len(self.composed)), (['reviewer1'], n + 1))

    def test_the_finished_map_changed_by_hand(self):
        """The shape's role gets it in changed.svg, since compose would draw the old one again."""
        moved = self.map_svg('M20,20 L240,20')
        self.by_hand(map__svg=moved)
        code, text = self.again('cartographer', 'decorator')
        self.assertEqual(code, 0, text)
        self.assertIn('1 changed shapes and labels to keep, first the cartographer', text)
        said = self.first_message('cartographer')
        self.assertIn('unless you take them over into out/', said)
        self.assertRegex(said, r'- changed: wall-1 \([A-Z]-\d+/\w+, px 80 80 960 80\)')
        with open(os.path.join(self.b.root, 'agent-in', T.PLACED)) as fh:
            self.assertIn('L240,20', fh.read())
        self.assertTrue(os.path.exists(os.path.join(self.b.root, 'review-in', T.PLACED)))
        self.assertIn('check that each of them is on the map', self.first_message('reviewer'))

    def test_only_what_is_drawn_otherwise_counts(self):
        """The look of the finished map changed on master, by compose: nothing to take over."""
        real = self.map_svg
        self.map_svg = lambda wall=WALL: real(wall).replace('stroke:#000', 'stroke:#111')
        self.by_hand(map__svg=self.map_svg())
        code, text = self.again()
        self.assertEqual(code, 0, text)
        self.assertIn('0 changed shapes and labels to keep, first the compose', text)
        self.assertIn('in no shape that a role draws', text)
        self.assertEqual(self.ran(), ['reviewer1'])

    def test_the_map_is_as_it_was_after_the_look(self):
        moved = self.map_svg('M20,20 L240,20')
        self.by_hand(map__svg=moved)
        self.assertIn(b'L220,20', T.composed(self.b))
        self.assertEqual(self.read('map.svg'), moved)
        self.assertEqual(self.git('status', '--porcelain', '--', 'zones'), '')

    def test_the_text_closes_the_ticket(self):
        self.by_hand(drawing__svg=TS.PX_DRAWING.replace('L880,80 L880,272', 'L900,80 L900,272'))
        code, text = self.again()
        with open(os.path.join(self.b.root, 'pr', 'body.md')) as fh:
            self.assertIn(f'\nCloses #{self.issue}.\n', fh.read())
        self.assertFalse(T.waits(self.b))
        n = len(self.gh.calls)
        self.assertEqual(self.step(), 0)                     # nothing begins again
        self.assertEqual(self.ran(), ['reviewer1'])
        self.assertEqual({m for m, _, _ in self.gh.calls[n:]} - {'GET'}, set())

    def asked(self, *asked, changes=()):
        T.save('900/0', {'map': '900/0', 'issue': 7, 'claim': 1, 'changes': list(changes), 'asked': [{'why': w, 'fresh': f} for w, f in asked]}, self.root)

    def test_by_hand_with_a_reason_every_role_works_and_has_it(self):
        self.asked(('the walls are "thinner" now', False))
        code, text = self.again('surveyor', 'cartographer', 'decorator')
        self.assertEqual(code, 0, text)
        self.assertIn('regeneration ticket #7: opened by hand, first the surveyor', text)
        self.assertEqual(self.ran(), ['surveyor1', 'cartographer1', 'decorator1', 'reviewer1'])
        for role in ('surveyor', 'cartographer', 'decorator', 'reviewer'):
            said = self.first_message(role)
            self.assertIn('- "the walls are \\"thinner\\" now"', said)
            self.assertNotIn('changed on master', said)
            self.assertNotIn('Those changes', said)
        self.assertIn('Go on from the files as they are.', self.first_message('decorator'))

    def test_by_hand_without_a_reason_only_compose_and_the_review(self):
        self.asked((None, False))
        n = len(self.composed)
        code, text = self.again()
        self.assertEqual(code, 0, text)
        self.assertEqual((self.ran(), len(self.composed)), (['reviewer1'], n + 1))
        self.assertIn('without a reason. No file changed for it.', self.first_message('reviewer'))

    def test_a_named_kind_says_where_the_run_starts(self):
        a = lambda kind, why=None: {'why': why, 'fresh': False, **({'kind': kind} if kind else {})}
        with mock.patch('tools.mapgen.review.role_done', side_effect=lambda b, r: r != 'decorator'):
            for asked, first in (([a('review-loop')], 'compose'), ([a('compose-only'), a('review-loop')], 'compose'), ([a('full-regeneration')], 'surveyor'),
                                 ([a('review-loop'), a('full-regeneration')], 'surveyor'), ([a('full-regeneration'), a('compose-only')], 'surveyor'),
                                 ([a('compose-only'), a(None)], 'decorator')):
                with self.subTest(asked):
                    self.assertEqual(T.first_asked(self.b, asked), first)

    def test_a_review_loop_is_compose_and_the_review_with_the_reason(self):
        T.save('900/0', {'map': '900/0', 'issue': 7, 'claim': 1, 'changes': [],
                         'asked': [{'why': None, 'note': 'new floor tone', 'fresh': False, 'kind': 'review-loop'}]}, self.root)
        code, text = self.again()
        self.assertEqual((code, self.ran()), (0, ['reviewer1']), text)
        self.assertIn('- "new floor tone"', self.first_message('reviewer'))

    def test_by_hand_without_a_reason_a_role_whose_inputs_changed(self):
        with mock.patch('tools.mapgen.review.role_done', side_effect=lambda b, r: r != 'decorator'):
            self.assertEqual(T.first_asked(self.b, [{'why': None, 'fresh': False}]), 'decorator')

    def test_by_hand_and_a_change_on_master(self):
        """The earlier of the two first steps, and both in the messages."""
        self.by_hand(decor__svg=self.read('decor.svg').replace('</svg>', '<!-- x --></svg>'))
        T.save('900/0', {**T.load('900/0', self.root), 'asked': [{'why': 'thinner walls', 'fresh': False}]}, self.root)
        code, text = self.again('surveyor', 'cartographer', 'decorator')
        self.assertEqual((code, self.ran()[0]), (0, 'surveyor1'), text)
        said = self.first_message('decorator')
        self.assertIn('Those changes stay.', said)
        self.assertIn('- "thinner walls"', said)

    def test_a_drawing_from_nothing_has_no_changes_to_keep(self):
        """After `mapgen fresh` the changed files are gone; without it the run says so and goes on from the drawing."""
        change = [None, self.git('rev-parse', 'HEAD'), [['zones/900/0/drawing.svg', None]]]
        for done in (True, False):
            with self.subTest(done), mock.patch('tools.mapgen.review.record', return_value={'loops': [{'loop': 1, 'end': {}}]} if done else {}), \
                    mock.patch('tools.mapgen.review.start') as start, mock.patch('tools.mapgen.session.load', return_value={}):
                self.asked(('why', True), changes=[change])
                out = []
                T.begin(self.b, 'Bev', out)
                self.assertEqual((start.called, any('comes before the run' in x for x in out)), (done, done), out)
                said = '\n'.join(T.lines(self.b, 'cartographer'))
                self.assertIn('- "why"', said)
                self.assertEqual(('Those changes stay' in said, 'Go on from the files' in said), (done, done))

    def test_no_ticket_no_word(self):
        self.assertEqual(T.lines(self.b, 'cartographer'), [])
        self.assertIsNone(T.placed(self.b))
        self.assertFalse(T.waits(self.b))
        self.assertIsNone(T.number(self.b))
        self.assertEqual(self.gh.calls, [])

    def test_what_cannot_be_read_stops_nothing(self):
        self.by_hand(decor__svg='<svg>')
        doc = T.load('900/0', self.root)
        T.save('900/0', {**doc, 'changes': [*doc['changes'], [None, 'f' * 40, [['zones/900/0/drawing.svg', None]]]]}, self.root)
        entries, parts, lost = T.found(self.b, T.load('900/0', self.root)['changes'])
        self.assertEqual((entries, parts, len(lost)), ([], [], 2))
        self.assertIn('is not in this repository', lost[1])


class Alternates(TA.Alternate):
    def test_the_original_changed(self):
        """The update comes before the run; then the review looks at it. A run without it says what is missing."""
        self.start()
        self.write(self.b, 'map.svg', '<svg/>')
        self.commit('the alternate begins')
        a = self.git('rev-parse', 'HEAD')
        self.write(self.of, 'drawing.svg', TA.DRAWING.replace(TA.FAR, 'M1200,1200 L1450,1200'))
        self.commit('by hand')
        b = self.git('rev-parse', 'HEAD')
        self.git('update-ref', 'refs/remotes/origin/master', 'HEAD')
        why = RD.touched(RD.Repo(self.root), a, b)['900/0']
        self.assertEqual(why, {('zones/901/0/drawing.svg', '901/0')})
        doc = {'map': '900/0', 'issue': 7, 'changes': [[12, b, [list(r) for r in why]]]}
        self.assertEqual(T.found(self.b, doc['changes']), ([], [], []))
        self.assertEqual(T.first_step([]), 'compose')
        for update in (False, True):
            if update:
                L.update(self.b)
            T.save('900/0', doc, self.root)
            out = []
            T.begin(self.b, 'Bev', out)
            self.assertEqual('mapgen patch 900/0 --update' in out[-1], not update, out)
            [said] = T.lines(self.b, 'decorator')
            self.assertIn('is in this map already' if update else 'does not have the change', said)

    def test_its_own_patch_changed(self):
        self.start()
        self.commit('the alternate begins')
        self.edit()
        TA.AL.ready(self.b)
        self.commit('by hand')
        b = self.git('rev-parse', 'HEAD')
        entries, _, lost = T.found(self.b, [[None, b, [['zones/900/0/alternate.patch', None]]]])
        self.assertEqual(([(e['id'], e['of'], e['how']) for e in entries], lost), ([('wall-1', 'drawing.svg', 'changed')], []))


@unittest.skipUnless(TC.HAVE_RSVG, 'needs rsvg-convert')
class RealCompose(unittest.TestCase):
    def test_a_shape_moved_in_a_composed_map(self):
        """compose itself: a wall moved in map.svg is found, with its role; nothing else is, and the map stays as it was."""
        import subprocess
        with TC.TempRepo() as repo:
            b = repo.bundle(TC.TERRACES, {0: TC.street(lambda x, y: x * 0.0), 1: TC.walkway()}, decor=TC.GATE_FLIGHT)
            from tools.mapgen import compose
            compose.build(b, repo.root)
            git = lambda *a: subprocess.run(['git', '-C', repo.root, *a], check=True, capture_output=True, text=True, env={**os.environ, **ME}).stdout.strip()
            git('init', '-q')
            git('add', '-A', '--', 'zones')
            git('commit', '-q', '-m', 'one')
            p = os.path.join(b.zone, 'map.svg')
            root = etree.parse(p, etree.XMLParser(huge_tree=True)).getroot()
            for i in ('wall.mid', 'pond'):
                compose.by_id(root, i).set('transform', 'translate(6,0)')
            etree.ElementTree(root).write(p, encoding='utf-8')
            with open(p, 'rb') as fh:
                mine = fh.read()
            git('commit', '-q', '-am', 'by hand')
            entries, parts, lost = T.found(b, [[None, git('rev-parse', 'HEAD'), [[f'zones/{b.map}/map.svg', None]]]])
            self.assertEqual((sorted((e['id'], e['role'], e['how']) for e in entries), lost),
                             ([('pond', 'decorator', 'changed'), ('wall.mid', 'cartographer', 'changed')], []))
            self.assertEqual(len(parts), 2)
            with open(p, 'rb') as fh:
                self.assertEqual(fh.read(), mine)


if __name__ == '__main__':
    unittest.main()
