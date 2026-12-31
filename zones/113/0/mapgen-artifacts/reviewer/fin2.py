import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The rock steps at the east passage now run from cliff to cliff and have their red arrows, and the three small rocks lie in their places. The beach tunnel keeps its brown arrow. Nothing is left open; whether the ledges are one way in the game is still untried."
d['changes']=[
{"id":"F006","status":"fixed","why":"wall-18, wall-3 and wall-17 are small rounded outlines on their rocks in the texture, within about 1 px, each with a gap to the cliff."},
{"id":"F007","status":"fixed","why":"ledge-5 meets the east cliff at (1098, 944) and ledge-6 its corner at (1097, 981), as the rock does in the texture. Both ends join, and the handoffs give the reason for the exit that reach calls cut off."},
{"id":"F008","status":"fixed","why":"Each ledge has a small red arrow pointing south, anchored on the edge. Heads and tails are clear of the cliffs and of each other; standing one below the other instead of side by side reads well."}]
json.dump(d,open(p,'w'),indent=1)
s=open('out/report.md').read()
i=s.index('## Routes')
s='''# Review r1 of Cape Teriggan (113/0), regeneration ticket

F006, F007 and F008 are fixed, and there are no new findings. The remark valley-arrow-beach-tunnel is still followed. Nothing sends the map back.

'''+s[i:]
a='''- Main field south, east of the hills, by I-7, H-8: raised. The map shows a way round ledge-5 and ledge-6, but rock runs from cliff to cliff.
'''
assert a in s
s=s.replace(a,'''- Main field south, east of the hills, by I-7, H-8: walked again in r1, clear. ledge-5 and ledge-6 cross the whole way, and a red arrow at each shows the drop to the south (raised in r0, fixed).
''')
a='- East passage to the Valley of Sorrows, by I-8, J-8, K-8: clear, arrow and name at the end.'
assert a in s
s=s.replace(a,'- East passage to the Valley of Sorrows, by I-8, J-8, K-8: clear, arrow and name at the end. As drawn, people get in only from the north over ledge-5, and out to the south over ledge-6.')
a='- My last review let the openings at ledge-5 and ledge-6 pass on the cartographer\'s word. The rule on gaps in W-05 (2026-12-29) and the finer heights and 3D views are why I raise them now.\n'
assert a in s
s=s.replace(a,'')
a='nobody gets from the south of the map to the north on foot.'
assert a in s
s=s.replace(a,'nobody gets from the south of the map to the north on foot, nor from the south to the north exit to the Valley of Sorrows. The map now says so, which makes this the point most worth trying.')
open('out/report.md','w').write(s)
