import json
p='out/handoff.json'
d=[e for e in json.load(open(p)) if e['id']!='columns-not-drawn']
json.dump(d,open(p,'w'),indent=2)
p='out/report.md'; s=open(p).read()
a='- The five broken columns are left out, as on the game map. They could be small landmarks if the editors want them.\n'
assert a in s
s=s.replace(a,'').rstrip()+'''

## r1

No findings for me. The cartographer added the five pillars (F003) and the upper bank of the mound (F002). I looked at the new preview: neither touches a label, and the pillars have the paper colour inside and do not look like pits. They need nothing from me, so `decor.svg` and `labels.json` are unchanged. I took my note `columns-not-drawn` out of the handoff, as the pillars are now drawn.
'''
open(p,'w').write(s)
