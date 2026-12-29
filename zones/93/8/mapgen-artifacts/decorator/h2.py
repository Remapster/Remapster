import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='terrace-no-arrow']
h.append({"id":"terrace-no-arrow","for":["reviewer"],"text":"No red arrow at ledge-3, on purpose: nobody can get up to the strip behind it, so it is no way down that people take (E-09).","applies_to":{"box":[1050,968,1068,1008]}})
json.dump(h,open(p,'w'),indent=1)
r='out/report.md'; s=open(r).read()
s+="""
# r1

There were no findings or remarks for the decorator. The drawing has one new line, ledge-3, the edge of the rock terrace in the east wall of the big hall. It touches nothing of the decor, which stays as it was.

- No red arrow at the ledge: nobody can get up to the strip behind it (`svgq.py reach`), so it is no one-way route (E-09).
- What is listed as unsure in r0 still holds.
"""
open(r,'w').write(s)
