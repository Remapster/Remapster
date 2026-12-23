"""The style guide's reference page (tools/style/reference.py): up to date, and the guide true to the tokens."""
import os
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
sys.path.insert(0, os.path.join(REPO, 'tools', 'style'))
import reference as R  # noqa: E402


class ReferenceTests(unittest.TestCase):
    def test_the_page_is_up_to_date(self):
        """Fails after a change to the guide, the tokens, a symbol or the drawings: run tools/style/reference.py."""
        self.assertTrue(R.OUT.read_text(encoding='utf-8') == R.page(),
                        'docs/style/reference.html is out of date: run python3 tools/style/reference.py')

    def test_a_wrong_value_in_the_guide_is_named(self):
        guide, _ = R.read_guide()
        guide['T-01'] = R.types()
        self.assertEqual(R.problems(guide), [])
        name, text, notes = guide['R-03'][0]
        guide['R-03'] = [(name, text, [notes[0].replace('1.5 px', '2 px'), '`rm-s-hedge` (`#7e522e`, 2 px)'])]
        guide['E-07'] = [('city', 'Blue, `#0000ff`.', [])]
        self.assertEqual([p.split(':')[0] for p in R.problems(guide)], ['common.md R-03', 'common.md R-03', 'city.md E-07'])

    def test_what_is_under_discussion(self):
        _, open_ids = R.read_guide()
        self.assertEqual(sorted(open_ids), ['H-03', 'S-03'])

    def test_no_line_or_class_of_the_guide_is_lost(self):
        """Every bullet of the guide has an id, so it reaches the page."""
        for name in R.FILES:
            for line in (R.GUIDE / f'{name}.md').read_text(encoding='utf-8').split('\n## ', 1)[-1].splitlines():
                if line.startswith('- '):
                    self.assertRegex(line, r'^- \*\*[A-Z]-\d\d\*\* ', name)
