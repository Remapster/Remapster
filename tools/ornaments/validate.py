"""Validate ornament map and theme files against docs/ornaments/ornament.schema.json, then check what the schema cannot:
override ids exist, merged (generated + override) ornaments still validate, ids are unique, and every
style key resolves in the theme chain.

    uv run --with jsonschema python3 -I tools/ornaments/validate.py docs/ornaments/examples/*.json
"""
import copy
import json
import os
import sys

import jsonschema

HERE = os.path.dirname(os.path.abspath(__file__))
SCHEMA = json.load(open(os.path.join(HERE, '..', '..', 'docs', 'ornaments', 'ornament.schema.json')))


def sub_validator(name):
    return jsonschema.Draft202012Validator({'$ref': f'#/$defs/{name}', '$defs': SCHEMA['$defs']})


VALIDATORS = {'remapster-ornaments/1': sub_validator('mapFile'), 'remapster-ornament-theme/1': sub_validator('themeFile')}
ORNAMENT = sub_validator('ornament')


def report(where, errs):
    """Print the most specific error per failing item; returns the count."""
    e = jsonschema.exceptions.best_match(errs)
    if e is None:
        return 0
    if e.validator in ('oneOf', 'anyOf') and e.context:
        # Skip branches rejected only for their 'type' discriminator; report the deepest remaining error.
        rest = [c for c in e.context if not (c.validator in ('const', 'enum') and list(c.path)[-1:] == ['type'])]
        e = max(rest or e.context, key=lambda c: len(c.absolute_path))
    path = '/'.join(str(x) for x in e.absolute_path)
    print(f'{where}: {path}: {e.message[:160]}')
    return 1


def merge_patch(target, patch):
    """RFC 7386."""
    if not isinstance(patch, dict):
        return copy.deepcopy(patch)
    out = dict(target) if isinstance(target, dict) else {}
    for k, v in patch.items():
        if v is None:
            out.pop(k, None)
        else:
            out[k] = merge_patch(out.get(k), v)
    return out


def theme_chain(themes, tid):
    chain = []
    while tid:
        t = themes[tid]
        chain.append(t)
        tid = t.get('extends')
    return chain


def style_exists(chain, key):
    return any(key in t.get('styles', {}) for t in chain)


def main(paths):
    docs = {p: json.load(open(p)) for p in paths}
    errors = 0
    for p, d in docs.items():
        v = VALIDATORS.get(d.get('format'))
        if v is None:
            print(f'{p}: unknown format {d.get("format")!r}')
            errors += 1
            continue
        errors += report(p, v.iter_errors(d))
    themes = {d['id']: d for d in docs.values() if d.get('format') == 'remapster-ornament-theme/1'}
    for p, d in docs.items():
        if d.get('format') != 'remapster-ornaments/1':
            continue
        gen = {o['id']: o for o in d['generated']}
        ids = [o['id'] for o in d['generated'] + d['manual']]
        for dup in {i for i in ids if ids.count(i) > 1}:
            print(f'{p}: duplicate id {dup}')
            errors += 1
        merged = []
        for oid, patch in d['overrides'].items():
            if oid not in gen:
                print(f'{p}: override for unknown id {oid} (orphan)')
                errors += 1
        for o in d['generated']:
            m = merge_patch(o, d['overrides'].get(o['id'], {}))
            errors += report(f'{p}: {o["id"]} after override', ORNAMENT.iter_errors(m))
            merged.append(m)
        merged += d['manual']
        # Owner decision 2026-12-14: a zone-line exit label replaces the `zone` marker icon, so it must say where it goes.
        for o in merged:
            if o['type'] == 'exit' and o.get('source', {}).get('rule') == 'exit.zone_line' and not o.get('link'):
                print(f'{p}: {o["id"]}: zone-line exit without link (it replaces the zone marker, so it must be clickable)')
                errors += 1
        tid = d.get('theme', 'default')
        if tid not in themes:
            print(f'{p}: theme {tid} not given on the command line; style keys not checked')
            continue
        chain = theme_chain(themes, tid)
        defaults = {}
        for t in reversed(chain):
            defaults.update(t.get('defaults', {}))
        for o in merged:
            key = o.get('style') or defaults.get(o['type'])
            if not key or not style_exists(chain, key):
                print(f'{p}: {o["id"]}: style {key!r} not in theme {tid}')
                errors += 1
        print(f'{p}: {len(d["generated"])} generated, {len(d["manual"])} manual, {len(d["overrides"])} overrides')
    print('OK' if not errors else f'{errors} problem(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
