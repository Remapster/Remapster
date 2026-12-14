"""Load docs/icons/entity-rules.yaml and match entities against its rules.

Pure: no file access beyond load(). A rule is one icon key; each of its `match[]` alternatives names a
source (dat_name, dat_rid, lsb_*...). The gatherers here evaluate the dat_name and dat_rid alternatives;
the others belong to icon categories outside this subset and are skipped.
"""
import fnmatch
import re
from dataclasses import dataclass, field

import yaml

RULES_PATH = 'docs/icons/entity-rules.yaml'


@dataclass(frozen=True)
class Matcher:
    source: str
    name_type: str
    name_value: str
    zones: frozenset = None
    zones_exclude: frozenset = frozenset()
    pick: int = None  # number.from index_order: take the n-th match by index (1-based)
    lsb: dict = field(default=None, hash=False, compare=False)

    def accepts_zone(self, zone):
        return (self.zones is None or zone in self.zones) and zone not in self.zones_exclude

    def accepts_name(self, name):
        t, v = self.name_type, self.name_value
        if t == 'exact':
            return name == v
        if t == 'prefix':
            return name.startswith(v)
        if t == 'regex':
            return re.search(v, name) is not None
        if t == 'empty':
            return name == ''
        raise ValueError(f'unknown name type {t!r}')


@dataclass(frozen=True)
class Rule:
    key: str
    gather: str
    matchers: tuple
    position: dict = field(hash=False, compare=False)
    raw: dict = field(hash=False, compare=False)

    @property
    def confidence(self):
        return self.raw.get('confidence')


def _matcher(m):
    name = m.get('name') or {'type': 'empty', 'value': ''}
    number = m.get('number') or {}
    if number and number.get('from') != 'index_order':
        raise ValueError(f'unsupported number.from {number.get("from")!r}')
    return Matcher(
        source=m['source'],
        name_type=name['type'],
        name_value=name.get('value', ''),
        zones=frozenset(m['zones']) if 'zones' in m else None,
        zones_exclude=frozenset(m.get('zones_exclude', ())),
        pick=number.get('pick'),
        lsb=m.get('lsb'),
    )


def parse(doc):
    """{key: Rule} from the parsed YAML document."""
    if doc.get('version') != 1:
        raise ValueError(f'entity-rules.yaml version {doc.get("version")!r}, expected 1')
    rules = {}
    for key, r in doc['icons'].items():
        rules[key] = Rule(key, r.get('gather', 'none'), tuple(_matcher(m) for m in r.get('match') or ()),
                          r.get('position') or {}, r)
    return rules


def load(path=RULES_PATH):
    with open(path, encoding='utf-8') as fh:
        return parse(yaml.safe_load(fh))


def select(rules, patterns):
    """Rules whose key matches any of the glob patterns (all when patterns is empty)."""
    if not patterns:
        return dict(rules)
    return {k: r for k, r in rules.items() if any(fnmatch.fnmatchcase(k, p) for p in patterns)}


def match_entities(rule, zone, entities, source='dat_name'):
    """[(entity, matcher)] for the zone's entities that satisfy any of the rule's `source` matchers.

    An entity is claimed by the first matcher that accepts it. `pick` matchers rank the zone's
    name matches by entity index and keep only the n-th.
    """
    out, seen = [], set()
    for m in rule.matchers:
        if m.source != source or not m.accepts_zone(zone):
            continue
        hits = sorted((e for e in entities if m.accepts_name(e.name)), key=lambda e: e.index)
        if m.pick is not None:
            hits = hits[m.pick - 1:m.pick]
        for e in hits:
            if e.id not in seen:
                seen.add(e.id)
                out.append((e, m))
    return out


def match_rid(rule, zone, boxes):
    """RID boxes whose id satisfies one of the rule's dat_rid matchers."""
    return [b for b in boxes if any(m.source == 'dat_rid' and m.accepts_zone(zone) and m.accepts_name(b.id)
                                    for m in rule.matchers)]
