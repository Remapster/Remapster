import json
p='out/handoff.json'; h=json.load(open(p)); d={e['id']:e for e in h}
d['crystals-mushrooms-gone']['applies_to']['box']=[1260,784,1556,1310]
d['crystals-mushrooms-gone']['text']="The crystals (places 4, 6, 8) and the mushrooms of Spore Hollow (place 10) of the original are left out on purpose: the game no longer has them. crystal-chain-1 to -3 had come in with the original's changes and are taken out in this run: 3D views show bare ground at L-7 and J-9 and plain rock at J-10. The ones at L-7 and J-9 also lay behind closed palisades (E-11)."
d['road-at-palisades']['text']="The road runs through the palisade wall-61 (J-8), as the game map and the texture show it, and people do get over there, from west to east (one-way-j8). svgq decor-check names it; it is no mistake. At wall-58 (K-7) the road ends at the palisade, by E-11."
e=d['small-orc-works']; a="at I-8 the river crossing stays as a bar, as stone slabs still cross there."
assert a in e['text']; e['text']=e['text'].replace(a,"at I-8 the river crossing stays open, as stones cross there; it has a one-way arrow and no log.")
h+=[{"id":"tree-20-gone","for":["reviewer"],"meant":True,"applies_to":{"box":[1136,955,1170,1010]},"text":"tree-20 is left out, as palisade-one-way-arrows allows: between the ramp at I-7, the rock, the river and the road no spot nearby holds a whole tree. The game map draws one there."},
{"id":"trail-1-not-carried","for":["reviewer"],"applies_to":{"box":[1250,840,1276,875]},"text":"The brief lists a change of trail-1 in the original at J-7 (1260,857) that was not carried over. The original's version is not in my folder. The drawn road lies on the painted track of the texture within about 2 px and clear of the ledges, so I left it. Please compare with the original."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 82/0, round r0

For the regeneration ticket. Four remarks were new; no findings were open.

- palisade-one-way-arrows: done. Red one-way arrows at G-6, I-7, J-8, I-9 and at the ledge in J-11, sized to stay clear of the walls beside them. tree-20 is left out: no spot nearby holds it. wall-62 and wall-64 have no arrow.
- gone-logs: done. log-8, log-9, log-11 and log-12 are out. The water runs through as two pieces, water.river-11 and water.river-9, each on its shore line. The other logs stay, but for log-10 (next remark).
- stone-crossings-one-way: done. Small arrows at I-8 (in place of log-10), J-10 and J-11.
- batallia-line-break: done. The name reads Batallia / Downs [S]; its place and arrow are the same.

Also changed, without a remark: the three crystal chains at L-7, J-9 and J-10 are taken out. They came in with the original's changes, but this game has no crystals there (places 4, 6 and 8 of the brief; 3D views show bare ground or rock).

Unsure of:
- J-10: the gap between the two ends of the river is only about 6 px wide, so the arrow touches the shore lines on both sides.
- J-7: the original changed the road (trail-1) near 1260,857. I could not see how, and left ours, which follows the texture.
- Spore Hollow, from the last run: the name stays out as part of the closed land, though this game map prints it. If the editors read it as the name of the valley of L-6, it can come back there.
""")
