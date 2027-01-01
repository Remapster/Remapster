import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['I-8']="unchanged and clean: doors open, the neck at (1158,1056) closed, the square hole has no arrow"
d['coverage']['H-9']="unchanged and clean: doors open, the neck at (992,1158) closed, the square hole has no arrow"
json.dump(d,open(p,'w'),indent=1)
t=open('out/report.md').read()
a=t.index('## Routes')
t='''# Review r1, map 9/3 (regeneration ticket #1741: red arrow at the round drop)

The map has the arrow the ticket asks for. No finding is open, and nothing new was found.

## Findings

- F003, decorator, fixed: one small red arrow crosses the edge of the round drop at (1045,985), from the ledge into the dark part. It touches no other wall and leaves floor free on both sides. The three square holes have none.
- F002, compose, fixed in r0: no shade is left in the four closed necks.

'''+t[a:]
old="Ledges and the dark open part are clear, but nothing says that people can drop here: F003."
assert old in t
t=t.replace(old,"From the ledge in front of the north passage the red arrow shows the drop (F003, fixed). The way round on the ledge stays open beside it.")
old="I go by the ticket. Only a try in the game can tell."
assert old in t
t=t.replace(old,"Then the cartographer changes wall-41 and the arrow goes. I go by the ticket. Only a try in the game can tell.")
open('out/report.md','w').write(t)
