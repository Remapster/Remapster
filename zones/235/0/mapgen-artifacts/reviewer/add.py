"""Merge a JSON object from stdin into out/review-delta.json (coverage/notes update, new append)."""
import json, os, sys
P = 'out/review-delta.json'
d = json.load(open(P)) if os.path.exists(P) else {
    "format": "remapster-review-delta/1", "summary": "", "notes": {}, "coverage": {}, "new": [], "changes": []}
a = json.load(sys.stdin)
d['coverage'].update(a.get('coverage', {}))
d['notes'].update(a.get('notes', {}))
d['new'] += a.get('new', [])
if 'summary' in a:
    d['summary'] = a['summary']
json.dump(d, open(P, 'w'), indent=1, ensure_ascii=False)
print(len(d['coverage']), 'cells', len(d['new']), 'findings')
