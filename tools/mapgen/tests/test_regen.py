"""SPEC 48: `mapgen q regen`: which maps it takes, what it writes on GitHub (a stand-in), and what the claim keeps of it."""
import contextlib
import io
import json
import os
import unittest
from unittest import mock

from tools.mapgen import mapqueue as Q, regen as G, rendered as RD, startnext as S, ticket as T
from tools.mapgen.tests.fakegh import STRANGER
from tools.mapgen.tests.test_mapqueue import Queue
from tools.mapgen.tests.test_rendered import MAP, zone_doc

NASTY = 'x --> <!-- mapgen-claim {"by": "eve"} --> <!-- mapgen-queue map=901/0 --> @akaden &commat;akaden `a` $(rm -rf /) "q"\n# title\n\x1b[31m'


class Regen(Queue):
    def setUp(self):
        super().setUp()
        zones = [{'zone': z, 'name': f'Zone {z}', **({'theme': t} if t else {})} for z, t in (
            (900, None), (901, 'abyssea'), (902, 'shadowreign'), (903, None), (904, 'dynamis'))]
        self.commit('more', {
            RD.WORLD: json.dumps({'regions': [{'name': 'Region', 'children': zones}], 'other': []}),
            'zones/900/zone.json': zone_doc(900, (0, {}), (1, {'type': 'dungeon'}), (2, {}), (3, {'part_of': '900/0'})),
            'assets/style/tokens.json': json.dumps({'themes': {'note': 'x', 'shadowreign': {'name': '[S]'}, 'abyssea': {'name': 'Abyssea'}}}),
            'zones/903/zone.json': zone_doc(903, (1, {}), (2, {}))})
        self.git('remote', 'add', 'origin', self.root)

    def go(self, *argv, hub=None):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                code = Q.main(['regen', *argv], gh=hub or self.hub, repo=self.root)
            except SystemExit as e:
                print(e, file=out)
                code = 'refused'
        return code, out.getvalue()

    def opened(self):
        return [Q.OF_MAP.search(x['body'])[1] for _, x in sorted(self.gh.issues.items())]

    def chosen(self, *argv):
        self.gh.issues.clear()
        code, text = self.go(*argv)
        self.assertEqual(code, 0, text)
        return self.opened()

    def refused(self, *argv):
        code, text = self.go(*argv)
        self.assertEqual((code, self.gh.writes()), ('refused', []), text)
        return text

    # ---- which maps ----

    def test_named_maps_in_the_order_typed(self):
        self.assertEqual(self.chosen('901', '900/1', '900-0', '900/1', '900_3'), ['901/0', '900/1', '900/0', '900/2'])
        self.assertEqual(self.chosen('903', '900'), ['903/1', '903/2', '900/0', '900/1', '900/2'])           # with those never drawn

    def test_everything_wrong_is_said_at_once_and_nothing_opened(self):
        text = self.refused('900/0', '900/9', '900/3', '904/0', '905', 'foo', '--type', 'town', '--event', 'wog', '--except', '900/8')
        for part in ('there is no map 900/9. Zone 900 has 900/0 (Floor 0)', '900/3 is not drawn, zone.json says: part of 900/0', 'zone 904, Zone 904, has no zone.json',
                     'there is no zone 905', 'foo: no map or zone', '--type town: the types are city, world, dungeon, battlefield',
                     '--event wog: the events are abyssea, dynamis, shadowreign ([S])', 'there is no map 900/8'):
            self.assertIn(part, text)

    def test_the_shortcuts_take_finished_maps(self):
        self.assertEqual(self.chosen('--all'), ['900/0', '900/1', '901/0', '902/0'])                    # the alternate last
        self.assertEqual(self.chosen('--type', 'dungeon'), ['900/1'])
        self.assertEqual(self.chosen('--type', 'dungeon,City'), ['900/0', '900/1', '901/0', '902/0'])
        self.assertEqual(self.chosen('--event', 'abyssea, [s]'), ['901/0', '902/0'])
        self.assertEqual(self.chosen('--event', 'abyssea', '--event', 'dynamis', '--type', 'city'), ['901/0'])
        self.assertEqual(self.chosen('903/2', '--event', 'abyssea'), ['903/2', '901/0'])
        self.assertEqual(self.go('--type', 'dungeon', '--event', 'abyssea')[0], 1)

    def test_except_always_wins(self):
        self.assertEqual(self.chosen('--all', '--except', '900/1,902'), ['900/0', '901/0'])
        self.assertEqual(self.chosen('900', '901', '--except', '900', '--except', '904'), ['901/0'])      # 904 has no map: no harm
        self.assertEqual(self.chosen('901', '--alternates', '--except', '902'), ['901/0'])

    def test_alternates(self):
        code, text = self.go('901/0')
        self.assertEqual(self.opened(), ['901/0'])
        self.assertIn('901/0 has the alternates 902/0: left out, --alternates takes them too', text)
        self.assertEqual(self.chosen('901/0', '--alternates'), ['901/0', '902/0'])
        self.assertIn('This map is an alternate of 901/0. It has the ticket #', self.gh.issues[max(self.gh.issues)]['body'])
        self.assertEqual(self.chosen('902'), ['902/0'])

    def test_master_counts_and_not_this_checkout(self):
        self.git('checkout', '-q', '-b', 'work')
        self.commit('drawn here', {'zones/900/2/map.svg': MAP})
        self.assertEqual(self.chosen('--type', 'city'), ['900/0', '901/0', '902/0'])

    def test_what_it_does_not_take(self):
        for argv in ((), ('--except', '900'), ('--type', ','), ('900', '--why', ' \n'), ('900', '--why', 'like the art there'), ('900', '--why', 'x' * 2001),
                     ('900', '--by', '@akaden')):
            with self.subTest(argv):
                self.refused(*argv)

    # ---- the tickets ----

    def test_the_text(self):
        self.go('900/1', '900/2', '--why', 'the walls are thinner')
        a, b = (self.gh.issues[i] for i in sorted(self.gh.issues))
        self.assertEqual((a['title'], a['labels']), ('Regeneration ticket: Test Zone (900/1)', ['mapgen-queue', 'mapgen-full-regeneration']))
        for part in ('goes on from the drawing it has', '- Map: 900/1, Floor 1', 'Reason: the walls are thinner', 'Asked for by Bev for Akaden.'):
            self.assertIn(part, a['body'])
        self.assertIn('This is a new map', b['body'])
        self.assertEqual((Q.told_changes(a['body']), Q.told_asked(a['body'])), ([], [{'why': 'the walls are thinner', 'fresh': False}]))

    def test_a_reason_can_do_nothing(self):
        n = self.ticket('900/0')
        self.go('900/0', '900/1', '--why', NASTY, '--fresh')
        for text in (self.gh.said[n][0]['body'], self.gh.issues[max(self.gh.issues)]['body']):
            self.assertNotIn('@', text)
            self.assertNotIn('&commat;', text.replace('&amp;commat;', ''))
            self.assertNotIn('\x1b', text)
            self.assertNotIn('\n# ', text)
            self.assertIsNone(Q.CLAIM.search(text))
            self.assertNotIn('901/0', Q.OF_MAP.findall(text))
            [got] = Q.told_asked(text)
            self.assertEqual(got, {'why': Q.one_line(NASTY), 'fresh': True})
        self.assertIsNone(Q.holder(self.hub.comments(n)))

    def test_an_open_ticket_gets_a_comment_once(self):
        n = self.ticket('900/0')
        self.assertIn(f'900/0: commented #{n}', self.go('900/0', '--why', 'a')[1])
        self.assertIn(f'900/0: said before #{n}', self.go('900/0', '--why', 'a')[1])
        self.assertIn('commented', self.go('900/0', '--why', 'b')[1])
        self.assertIn('commented', self.go('900/0', '--why', 'b', '--fresh')[1])
        self.assertEqual((len(self.gh.issues), len(self.gh.said[n])), (1, 3))

    def test_a_claimed_ticket(self):
        n = self.ticket('900/0')
        self.go('900/0', '--why', 'a')
        Q.claim(self.hub, '900/0', 'remy', self.root)
        self.assertIn('said before #%d; claimed by remy for Akaden, whose run has it' % n, self.go('900/0', '--why', 'a')[1])
        for _ in range(2):
            self.assertIn('claimed by remy for Akaden: the run under way does not take this in', self.go('900/0', '--why', 'b')[1])
        self.assertEqual([x['why'] for x in T.load('900/0', self.root)['asked']], ['a'])

    def test_a_dry_run_writes_nothing(self):
        n = self.ticket('900/0')
        code, text = self.go('--all', '--dry-run', '--why', 'a')
        self.assertEqual((code, self.gh.writes(), len(self.gh.issues)), (0, [], 1))
        self.assertIn(f'900/0: would comment on #{n}', text)
        self.assertIn('900/1: would open a ticket', text)
        self.assertIn('4 maps: 3 tickets to open, 1 comment, 0 said before. Nothing was written', text)

    def test_a_command_that_broke_off_is_given_again(self):
        def before(method, path):
            if (method, path) == ('POST', 'issues') and len(self.gh.issues) == 2:
                self.gh.fail = [(500, 'broken')]
        self.gh.before = before
        code, text = self.go('--all', '--why', 'a')
        self.assertEqual((code, self.opened()), ('refused', ['900/0', '900/1']))
        self.assertIn('2 of 4 maps are done. The same command again goes on', text)
        self.gh.before = lambda *a: None
        code, text = self.go('--all', '--why', 'a')
        self.assertEqual((code, self.opened(), sum(map(len, self.gh.said.values()))), (0, ['900/0', '900/1', '901/0', '902/0'], 0))
        self.assertIn('4 maps: 2 tickets opened, 0 comments, 2 said before', text)

    def test_what_it_opens_and_comments_on_is_muted_at_once(self):
        self.settings(muteTickets=True)
        n = self.ticket('900/0')
        self.assertEqual(self.go('--all', '--dry-run', hub=Q.GitHub(run=self.gh.run))[0], 0)
        self.assertEqual(self.gh.muted, [])
        code, text = self.go('--all', '--why', 'a')
        self.assertEqual((code, self.gh.muted), (0, [sorted(self.gh.issues)]), text)
        self.assertIn(n, self.gh.muted[0])
        self.gh.no_mute = 'broken'
        code, text = self.go('--all', '--why', 'b')
        self.assertEqual((code, text.count('warning: not muted')), (0, 1), text)
        self.assertIn('4 maps: 0 tickets opened, 4 comments', text)

    def test_a_command_that_broke_off_mutes_what_it_opened(self):
        self.settings(muteTickets=True)

        def before(method, path):
            if (method, path) == ('POST', 'issues') and len(self.gh.issues) == 2:
                self.gh.fail = [(500, 'broken')]
        self.gh.before = before
        self.assertEqual(self.go('--all')[0], 'refused')
        self.assertEqual(self.gh.muted, [sorted(self.gh.issues)])

    def test_the_workflow_and_a_hand_share_a_ticket(self):
        self.go('900/1', '--why', 'a')
        a = self.git('rev-parse', 'HEAD')
        c = self.commit('by hand', {'zones/900/1/decor.svg': 'new'})
        self.assertEqual(self.push(a, c), {'900/1': 'commented'})
        Q.claim(self.hub, '900/1', repo=self.root)
        doc = T.load('900/1', self.root)
        self.assertEqual((len(doc['changes']), doc['asked']), (1, [{'why': 'a', 'fresh': False}]))

    def test_an_edited_marker(self):
        long, note = 'y' * 3000, lambda **kw: f'<!-- mapgen-asked {json.dumps(kw)} -->'
        self.assertEqual(Q.told_asked(note(why=long, fresh='yes') + note(why=['x']) + '<!-- mapgen-asked {broken} -->'),
                         [{'why': 'y' * 2000, 'fresh': False}, {'why': None, 'fresh': False}])
        self.gh.comment(self.ticket('900/0'), Q.asked_note('see img/maps', False))
        _, lines = Q.claim(self.hub, '900/0', repo=self.root)
        self.assertIn('no role gets it', lines[-1])
        self.assertIsNone(T.load('900/0', self.root)['asked'][0]['why'])

    def test_a_claim_says_that_fresh_comes_first(self):
        self.go('900/0', '--fresh')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            Q.main(['claim', '900/0'], gh=self.hub, repo=self.root)
        self.assertIn('./mg fresh 900/0 --by WHO', out.getvalue())

    def test_the_types_are_those_of_the_style(self):
        """Master.type and zonefile.style_of say the same."""
        from tools.mapgen import zonefile
        m = G.Master(self.root, 'HEAD')
        for key in ('900/0', '900/1', '901/0'):
            self.assertEqual(m.type(key), zonefile.style_of(key, self.root)[0])

    def test_without_the_network_nothing_is_opened(self):
        with mock.patch.object(S, '_git', side_effect=S.Cannot('no network')):
            self.assertIn('no network', self.refused('900/0'))

    # ---- the kind of work ----

    def only(self):
        [x] = self.gh.issues.values()
        return x

    def kind(self):
        x = self.only()
        return Q.kind_of([x, *self.hub.comments(x['number'])])

    def test_each_kind_shows_on_a_new_ticket(self):
        for kind, labels, says in (('compose-only', ['mapgen-compose-only'], 'No role works'),
                                   ('review-loop', ['mapgen-queue', 'mapgen-review-loop'], 'only when a finding sends the map back'),
                                   ('full-regeneration', ['mapgen-queue', 'mapgen-full-regeneration'], 'generated again')):
            with self.subTest(kind):
                self.gh.issues.clear()
                text = self.go('900/0', '--kind', kind, '--why', 'thinner walls')[1]
                x = self.only()
                self.assertEqual((x['labels'], self.kind()), (labels, kind))
                for part in (f'Kind of work: {kind}', says, 'Reason: thinner walls'):
                    self.assertIn(part, x['body'])
                self.assertIn(f'kinds of work: {kind} 1', text)
                self.assertTrue(set(labels) - {'mapgen-queue'} <= set(self.gh.labels))

    def test_below_full_older_code_reads_no_reason(self):
        """It takes a `why` to mean that all roles work."""
        self.go('900/0', '--kind', 'compose-only', '--why', 'repairs')
        [a] = Q.told_asked(self.only()['body'])
        self.assertEqual((a['why'], a['note'], a['kind']), (None, 'repairs', 'compose-only'))

    def test_without_a_kind_it_is_as_before(self):
        for argv, kind in (((), 'review-loop'), (('--why', 'a'), 'full-regeneration'), (('--fresh',), 'full-regeneration')):
            with self.subTest(argv):
                self.gh.issues.clear()
                self.go('900/0', *argv)
                self.assertEqual((self.kind(), 'kind' in Q.told_asked(self.only()['body'])[0]), (kind, False))
        self.gh.issues.clear()
        self.go('900/2')                                                        # never drawn
        self.assertEqual(self.kind(), 'full-regeneration')

    def test_the_larger_kind_wins_in_either_order(self):
        for first, second in (('compose-only', 'review-loop'), ('review-loop', 'compose-only'), ('compose-only', 'full-regeneration'), ('full-regeneration', 'review-loop')):
            with self.subTest((first, second)):
                self.gh.issues.clear()
                self.go('900/0', '--kind', first)
                text = self.go('900/0', '--kind', second)[1]
                larger = max(first, second, key=Q.KINDS.index)
                x = self.only()
                self.assertEqual((self.kind(), sorted(x['labels'])), (larger, sorted(Q.labels_of(larger))))
                self.assertIn(f'Kind of work: {larger}', x['body'])
                self.assertIn(f'the larger one counts: {larger}', self.gh.said[x['number']][-1]['body'])
                self.assertIn('the larger kind', text)
                self.assertIn('said before', self.go('900/0', '--kind', second)[1])

    def test_a_line_by_hand_in_either_order(self):
        for asked, by_hand in (('compose-only', 'review-loop'), ('review-loop', 'compose-only')):
            with self.subTest((asked, by_hand)):
                self.gh.issues.clear()
                self.go('900/0', '--kind', asked)
                self.gh.comment(self.only()['number'], f'Please look.\r\nKind: {by_hand}\r\n')
                self.assertEqual(self.kind(), 'review-loop')
        self.gh.issues.clear()
        n = self.ticket('900/0')                                                # by hand first, then the command
        self.gh.comment(n, 'kind: full-regeneration')
        self.go('900/0', '--kind', 'compose-only')
        self.assertEqual((self.kind(), self.only()['labels']), ('full-regeneration', ['mapgen-queue', 'mapgen-full-regeneration']))

    def test_the_bare_name_on_a_line_of_its_own(self):
        for text, kind in (('review-loop', 'review-loop'), ('Please.\r\n\r\n  Full-Regeneration  \r\n', 'full-regeneration'),
                           ('> a quote\n\ncompose-only', 'compose-only'), ('kind: review-loop', 'review-loop')):
            with self.subTest(text):
                self.assertEqual(Q.by_hand(text), [kind])
        self.go('900/0', '--kind', 'compose-only')
        self.assertIn('on a line of its own', self.only()['body'])
        self.assertEqual(Q.by_hand(self.only()['body']), [])                    # the ticket's own words ask for nothing
        self.gh.comment(self.only()['number'], 'review-loop')
        self.assertEqual(self.kind(), 'review-loop')

    def test_what_is_no_line_by_hand(self):
        for text in ('this could be kind: full-regeneration', 'this is no review-loop', 'full', '> kind: full-regeneration', '> review-loop',
                     '> they wrote\nreview-loop', '    review-loop', '`review-loop`', '- review-loop', '```\nreview-loop\n```',
                     'review-loop, maybe', 'kind: huge'):
            with self.subTest(text):
                self.assertEqual(Q.by_hand(text), [])
        self.go('900/0', '--kind', 'compose-only')
        self.gh.comment(self.only()['number'], 'kind: full-regeneration', by=STRANGER)
        self.assertEqual(self.kind(), 'compose-only')

    def test_compose_only_has_no_claim_until_it_is_raised(self):
        self.go('900/0', '--kind', 'compose-only')
        n = self.only()['number']
        held, lines = Q.claim(self.hub, '900/0', repo=self.root)
        self.assertEqual((held, T.load('900/0', self.root)), (False, None))
        self.assertIn('compose-only', lines[0])
        self.gh.comment(n, 'kind: review-loop')
        held, lines = Q.claim(self.hub, '900/0', repo=self.root)
        self.assertTrue(held, lines)
        self.assertEqual([x.get('kind') for x in T.load('900/0', self.root)['asked']], ['compose-only', 'review-loop'])
        self.assertEqual(sorted(self.only()['labels']), ['mapgen-queue', 'mapgen-review-loop'])     # the claim brings the label up
        self.assertIn('Kind of work: review-loop', self.only()['body'])

    def test_a_change_on_master_raises_compose_only(self):
        for path, text, kind in (('zones/900/0/decor.svg', 'moved', 'compose-only'), ('zones/900/0/map.svg', MAP + ' ', 'review-loop'),
                                 ('zones/900/0/decorator.feedback.json', json.dumps({'remarks': [{'id': 'a', 'text': 'b'}]}), 'review-loop')):
            with self.subTest(path):
                self.gh.issues.clear()
                self.go('900/0', '--kind', 'compose-only')
                a = self.git('rev-parse', 'HEAD')
                c = self.commit('by hand', {path: text})
                self.assertEqual(self.push(a, c), {'900/0': 'commented'})
                x = self.only()
                self.assertEqual((self.kind(), sorted(x['labels'])), (kind, sorted(Q.labels_of(kind))))
                self.assertIn(f'Kind of work: {kind}', x['body'])
                said = self.gh.said[x['number']][-1]['body']
                self.assertEqual(f'was compose-only and is now {kind}' in said, kind != 'compose-only')
                n = len(self.gh.writes())
                self.assertEqual(self.push(a, c), {'900/0': 'said before'})
                self.assertEqual(len(self.gh.writes()), n)

    def test_the_list_says_the_kind(self):
        self.go('900/0', '--kind', 'compose-only')
        self.go('900/1', '--kind', 'compose-only')
        self.gh.comment(max(self.gh.issues), 'kind: full-regeneration')
        self.assertRegex('\n'.join(Q.listed(self.hub, repo=self.root)), r'900/0 .*  compose-only  open for .*\n.*900/1 .*  full-regeneration  open for ')

    def test_what_a_kind_does_not_go_with(self):
        self.assertIn('--fresh', self.refused('900/0', '--kind', 'compose-only', '--fresh'))
        self.assertIn('never drawn', self.refused('900/0', '900/2', '--kind', 'review-loop'))
        self.assertEqual(self.go('900/2', '--kind', 'full-regeneration')[0], 0)

    def test_a_dry_run_of_a_kind_writes_nothing(self):
        self.ticket('900/0')
        self.assertEqual((self.go('--all', '--kind', 'compose-only', '--dry-run')[0], self.gh.writes()), (0, []))

    def test_tag_closes_the_compose_only_tickets_of_the_maps_it_has_made(self):
        self.go('900/0', '900/1', '901/0', '--kind', 'compose-only')
        self.go('902/0', '--kind', 'full-regeneration')
        a, b, c, d = sorted(self.gh.issues)
        picture = lambda key, status='modified': {'filename': f'zones/{key}/{RD.PICTURE}', 'status': status}
        self.gh.files[77] = [picture('900/0'), picture('900/1'), picture('902/0'), {'filename': 'zones/901/0/map.svg', 'status': 'modified'}]
        self.gh.bodies[77] = f'Composed again.\n\nCloses #{a}.'
        lines = Q.tag(self.hub, 77)
        self.assertEqual(self.gh.bodies[77], f'Composed again.\n\nCloses #{a}.\n\nCloses #{b}.')
        self.assertIn(f'#{a}, #{b}', lines[1])
        self.gh.files[77].append(picture('901/0'))
        Q.tag(self.hub, 77)
        self.assertTrue(self.gh.bodies[77].endswith(f'Closes #{b}.\n\nCloses #{c}.'))
        was = self.gh.bodies[77]
        Q.tag(self.hub, 77)
        self.assertEqual(self.gh.bodies[77], was)


if __name__ == '__main__':
    unittest.main()
