"""Who changed which map in the editor, and whether it was composed since (editwork.py): over a save, a compose, a branch, a merge and a pull."""
import json
import os
import subprocess
import time
import unittest

from tools.mapgen import edit, editwork as W
from tools.mapgen.tests.test_editdoc import MAP, Repo

ME, OTHER = 'Spalose', 'Akaden'


class Work(Repo):
    def setUp(self):
        super().setUp()
        self.git('init', '-q', '-b', 'master')
        self.commit()
        self.n = 0

    def git(self, *args):
        subprocess.run(['git', '-C', self.repo, '-c', 'user.name=t', '-c', 'user.email=t@example.com', '-c', 'core.autocrlf=false', *args], check=True, capture_output=True)

    def commit(self):
        self.git('add', 'zones')
        self.git('commit', '-qm', 'x')

    def save(self, who=ME, name='labels.json', text=None):
        """A save that changes one file."""
        self.n += 1
        was = W.before(self.b)
        self.write(name, text or f'{{"labels": [], "n": {self.n}}}')
        W.saved(self.b, who, was)

    def compose(self, svg=None):
        since = time.time_ns()
        self.write('map.svg', svg or f'<svg n="{self.n}"/>')
        W.composed(self.b, since)

    def now(self, who=ME):
        return W.states(self.repo, edit.changed(self.repo)).get(who, {}).get(MAP)

    def test_the_newest_of_save_and_compose_counts(self):
        self.assertIsNone(self.now())
        self.save()
        self.assertEqual(self.now(), 'saved')
        self.compose()
        self.assertEqual(self.now(), 'composed')
        self.save()
        self.assertEqual(self.now(), 'saved')

    def test_a_compose_that_changes_nothing_on_the_picture_counts(self):
        self.save()
        self.compose('<svg/>')
        self.assertEqual(self.now(), 'composed')

    def test_what_is_saved_while_it_composes_is_not_in_the_picture(self):
        since = time.time_ns()
        self.save()
        self.write('map.svg', '<svg older="1"/>')
        W.composed(self.b, since)
        self.assertEqual(self.now(), 'saved')
        self.commit()
        self.assertEqual(self.now(), 'saved')

    def test_each_person_has_their_own(self):
        self.save(ME)
        self.compose()
        self.save(OTHER, 'title.json', '{}')
        self.assertEqual((self.now(ME), self.now(OTHER)), ('composed', 'saved'))
        self.compose()                            # whoever composes, it has the changes of both
        self.assertEqual((self.now(ME), self.now(OTHER)), ('composed', 'composed'))

    def test_without_a_name_nobody_changed_it(self):
        self.save(None)
        self.assertEqual(W.states(self.repo, []), {})

    def test_remarks_need_no_compose(self):
        self.save(name='decorator.feedback.json')
        self.assertEqual(self.now(), 'remarks')
        self.save()
        self.compose()
        self.save(name='decorator.feedback.json')
        self.assertEqual(self.now(), 'composed')

    def test_sent_and_not_merged_yet(self):
        for how in ('saved', 'composed'):
            with self.subTest(how):
                self.git('switch', '-qc', how)
                self.save()
                if how == 'composed':
                    self.compose()
                self.commit()
                self.assertEqual(self.now(), how)
                self.git('switch', '-q', 'master')     # which does not have it
                self.assertEqual(self.now(), how)

    def test_merged_and_composed_later_by_a_tool(self):
        self.git('switch', '-qc', 'mine')
        self.save()
        self.commit()
        self.git('switch', '-q', 'master')
        self.git('merge', '-q', 'mine')
        self.assertEqual(self.now(), 'saved')
        self.write('map.svg', '<svg by="a tool"/>')
        self.commit()
        self.assertEqual(self.now(), 'composed')
        self.write('labels.json', '{"labels": [], "by": "an agent"}')
        self.commit()
        self.assertEqual(self.now(), 'composed')

    def test_a_picture_that_came_with_a_pull_does_not_have_what_is_only_here(self):
        self.save()
        self.git('switch', '-qc', 'theirs')       # the change comes along, not committed
        self.write('map.svg', '<svg pulled="1"/>')
        self.git('add', f'zones/{MAP}/map.svg')
        self.git('commit', '-qm', 'all maps composed again')
        self.assertEqual(self.now(), 'saved')

    def test_what_was_dropped_or_taken_back_does_not_count(self):
        old = self.file('labels.json')
        self.save()
        self.git('restore', '--staged', '--worktree', f'zones/{MAP}')
        self.assertIsNone(self.now())
        self.save(name='title.json', text='{}')   # and a later change does not bring it back
        self.assertEqual(self.now(), 'saved')
        with open(W._path(self.repo), encoding='utf-8') as fh:
            self.assertEqual(list(json.load(fh)[ME][MAP]['was']), ['title.json'])
        self.git('restore', f'zones/{MAP}')
        self.save()
        self.save(text=old)                       # back by hand
        self.assertIsNone(self.now())

    def test_an_alternate_counts_by_its_patch(self):
        self.write('alternate.patch', 'a')
        self.commit()
        self.save(name='alternate.patch', text='b')
        self.assertEqual(self.now(), 'saved')
        self.write('decor.svg', 'built')
        self.assertNotIn('decor.svg', W.before(self.b))

    def claim(self, who=ME):
        W.claim(self.repo, who, lambda: edit.changed(self.repo))

    def later(self, name, seconds):
        path = os.path.join(self.b.zone, name)
        at = os.stat(path).st_mtime + seconds
        os.utime(path, (at, at))

    def test_the_first_name_gets_what_is_not_committed(self):
        for svg, want in ((None, 'saved'), (-5, 'saved'), (5, 'composed')):       # when it was composed, seen from the save
            with self.subTest(want, svg=svg):
                self.save(None)
                if svg:
                    self.write('map.svg', f'<svg at="{svg}"/>')
                    self.later('map.svg', svg)
                self.claim()
                self.assertEqual(self.now(), want)
                self.claim(OTHER)                 # who comes second gets nothing
                self.assertIsNone(self.now(OTHER))
                self.commit()
                self.assertEqual(self.now(), want)
                os.remove(W._path(self.repo))
        self.claim()                              # all is committed: nobody can say whose that was
        self.assertIsNone(self.now())
        self.save(None)
        self.claim()                              # and only the first time counts
        self.assertIsNone(self.now())

    def test_after_the_first_name_a_compose_and_dropping_it_count_as_ever(self):
        self.save(None)
        self.claim()
        self.compose()
        self.assertEqual(self.now(), 'composed')
        self.git('restore', f'zones/{MAP}')
        self.assertIsNone(self.now())

    def test_a_map_that_only_a_tool_composed_is_nobodys(self):
        self.write('map.svg', '<svg by="a tool"/>')
        self.claim()
        self.assertIsNone(self.now())

    def test_the_first_name_gets_nothing_where_somebody_else_wrote_a_remark(self):
        remarks = lambda *rows: json.dumps({'format': 1, 'role': 'decorator', 'remarks': [{'id': i, 'by': by, 'text': 'x'} for i, by in rows]})
        self.write('decorator.feedback.json', remarks(('a', OTHER)))
        self.commit()
        for rows, want in (([('a', OTHER), ('b', ME)], 'saved'), ([('a', OTHER), ('b', OTHER)], None)):
            with self.subTest(rows):
                self.save(None)
                self.write('decorator.feedback.json', remarks(*rows))
                self.claim()
                self.assertEqual(self.now(), want)
                os.remove(W._path(self.repo))
        self.git('restore', f'zones/{MAP}')
        self.write('decorator.feedback.json', remarks(('a', OTHER), ('b', ME)))
        self.claim()
        self.assertEqual(self.now(), 'remarks')

    def test_a_damaged_file_or_no_git_is_no_error(self):
        os.makedirs(os.path.dirname(W._path(self.repo)), exist_ok=True)
        with open(W._path(self.repo), 'w') as fh:
            fh.write('{')
        self.assertEqual(W.states(self.repo, []), {})
        self.save()
        self.assertEqual(self.now(), 'saved')
        self.assertEqual(W._sent(os.path.dirname(self.repo), {'0' * 40}), set())


if __name__ == '__main__':
    unittest.main()
