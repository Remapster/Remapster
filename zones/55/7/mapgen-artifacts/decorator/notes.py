import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='east-coast-line':
        e['text']="The coast from the wall at (1383,879) south to (1381,907) and then south-west to (1359,926) is mine. The cartographer left it out of the floorplan; it is the outline of land away from the floor (S-04). It follows the shore in the geometry of the whole zone, a few px beside the game map's line. Its free end is meant, and the sea ends beside it by fading out. The land east of it, south of the mouth, belongs to 55/8."
        e['applies_to']={"box":[1354,876,1390,932]}
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 55/7, r1

Changed in this round, after the new drawing:
- Coast at the east mouth: drawn anew from the wall at (1383,879), along the shore in the geometry of the whole zone. The sea follows it and the new wall.
- Wreck: a fourth short flight, two treads, up to the stern platform between the two new ledges.

As before:
- Sea: one plain wash along the south and east coast, with the pools between the shores. It stops at floor, bridges and rocks, and runs on under the three plank ways that lead off the map, so that they fade into it.
- Wreck: three flights of stairs on the deck.
- Labels: none. The game map and the brief name no place, sea or exit.
- Remarks and findings for the decorator: there were none.

Unsure: how far the sea should reach past the two free coast ends, at (580,1279) and (1359,926). The game map only fades there. The brief calls the water "plain ground" on the game map, but its paler, greener tint there reads as water.
""")
