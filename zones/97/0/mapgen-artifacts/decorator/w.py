import json
H=[("outpost-name",["reviewer"],"The label Outpost and its leader are taken out: the guard house of the original is gone here, a Yagudo tower nobody can enter stands in its place, and the game map of this zone does not print the name.",{"box":[655,668,676,692]}),
("yagudo-posts",["reviewer"],"The small brown rings are the low Yagudo platforms (15, larger rings) and the round watchtowers (13, smaller rings) that are new here. The game map does not draw them; places and rough sizes are from the texture. The watchtower at F-9 is drawn 3 px north of its true place, to keep it off the ledge.",{"sub_area":"yagudo-posts"}),
("small-changes",["reviewer"],"Left as they were: the small patches of new ground in the table beside the road and on the open land (too small to show), the camp of posts at J-4, the gate house of Castle Oztroja beyond its wall line, and the round towers over the cliff ramps, which would hide the ramps. The ramps are smooth earth in the texture, so they have no stair lines.",None),
("west-exits",["reviewer"],"The ways at C-7 and C-8 share one name (E-05), but a label holds only one arrow. The entry exit.zone_line:z2p6 has an empty text and carries the arrow of C-7. It is meant.",{"box":[230,800,410,1020]}),
("fort-name-break",["reviewer"],"Fort Karugo-Narugo [S] is broken at its hyphen on all three labels: broken only at spaces it takes three lines and a grid line runs through it.",None)]
o=[]
for i,f,t,a in H:
    e={"id":i,"for":f,"text":t}
    if a:e["applies_to"]=a
    o.append(e)
json.dump(o,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Report of the decorator, map 97/0, round r0

There were no remarks and no findings.

## Changed from the original
- Outpost: the house shape and the name are gone; the Yagudo tower at that spot has a paper fill and a small ring.
- New small landmarks: 15 Yagudo platforms and 13 watchtowers, as plain rings.
- Exits: all arrows start where the drawn ways end. Sauromugue Champaign [S] stands left of its arrow, as on the game map. Two ways to Fort Karugo-Narugo [S] in the west share one name; those at C-11 and J-12 have their own.
- Galesmouth moved east, clear of the new cliff ramp at H-8.
- Road, hills, bones and Drogaroga's Spine are as on the original. There is no water and there are no stairs.

## Unsure of
- Whether the platforms and watchtowers should show at all: the game map has none of them.
- Whether the editors want the name Outpost kept.
- The entry with an empty text that carries the second western arrow.
''')
