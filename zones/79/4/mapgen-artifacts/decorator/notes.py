import json
p='out/handoff.json'; h=json.load(open(p))
for x in h:
    if x['id']=='hills-moved':
        x['id']='bushes-moved'; x['applies_to']['box']=[840,704,1236,1184]
        x['text']="The 23 hills are now 17 clumps of two to four bushes (remark bushes-not-hills). Some clumps stand up to about 60 px from the cluster the game map draws, or stand for two of them, because the floor of the north and the east basin, which the game map lacks, or the hollow's true shape lies there. Where the land is narrow a clump has only the small bush-3, mirrored in turn."
h.append({"id":"hills-stay-or-bushes","for":["reviewer"],"applies_to":{"box":[1138,1008,1222,1072]},"text":"The remark hills-stay gives hill-13 and hill-14 exact places; the remark bushes-not-hills takes out all 23 hills, these two with them. I followed the second: it quotes Akaden, that this zone gets the bushes of Wajaom Woodlands and Bhaflau Thickets, the ticket asks for the same, and hills-stay says it was meant only to keep the correction of the ledge from changing the rest. Two clumps stand in this area in their place. If hills-stay is to hold for these two hills, they have to come back."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
r=open('out/report.md').read(); u=r[r.index('- Whether the two small inlets'):]
open('out/report.md','w').write('''# Decorator, map 79/4, round r0

Two remarks, bushes-not-hills and hills-stay, and no open findings. The decor of the last run was the start. Only the hills changed; water, pond, coast line and labels are the same.

**bushes-not-hills: done.** All 23 hills are out. In their place stand 49 bushes in 17 clumps of two to four that overlap, where the game map draws its clusters. They were fitted by the outline of their leaves, clear of walls, floor, dashed ways, water, names and the exit's arrow. Each is 90 to 106 % of the stencil's size.

**hills-stay: no longer followed to the letter.** It gives hill-13 and hill-14 exact places, and bushes-not-hills takes out every hill. The later wish counts here: bushes-not-hills quotes Akaden that this zone gets bushes, the ticket says the same, and hills-stay was meant to keep the correction of the ledge from changing the rest. Two clumps stand near the places of the two hills, at about (1201, 1026) and (1167, 1045).

**On the map:** the sea round Hediva Isle and Azouph Isle with the bay and two small inlets in the west; the pond in the hollow with its edge; the bushes, all on Hediva Isle, as on the game map. Labels: Hediva Isle, Azouph Isle, and the exit Alzadaal Undersea Ruins.

**Not at the game map's place**
- Clumps that would stand on the floor of the north or east basin, or on the hollow's line, stand beside it. The game map's cluster at about (1171, 957) lies on the east basin's floor and has no clump of its own.
- Hediva Isle is printed half over the coast; here it stands wholly beside the isle, on the sea.
- The exit's arrow starts at the south end of the way past the exit; its name is in the sea south of the isle. `svgq.py labels` reports it as over water: this is meant.

**Unsure**
- Whether hill-13 and hill-14 should stay hills after all (handoff hills-stay-or-bushes).
- Where the land is narrow only the smallest bush, bush-3, fits, so some clumps have no mix of the three.
'''+u)
