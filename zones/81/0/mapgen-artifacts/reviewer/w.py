"""w.py CELL=words ... : put words on cells into out/review-delta.json"""
import json, pathlib, sys
p = pathlib.Path(__file__).resolve().parent.parent / 'out' / 'review-delta.json'
d = json.loads(p.read_text()) if p.exists() else {
    "format": "remapster-review-delta/1", "summary": "", "remarks": {}, "coverage": {}, "new": [], "changes": []}
for a in sys.argv[1:]:
    c, w = a.split('=', 1)
    d['coverage'][c] = w
p.write_text(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
print(len(d['coverage']), 'cells,', len(d['new']), 'findings')
