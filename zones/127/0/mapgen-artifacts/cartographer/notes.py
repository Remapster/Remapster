import json
json.dump([{"id":"F005","reply":"fixed","text":"wall-16 is a closed natural outline round the trunk, 723,940 to 730,947, and floor-2 has a hole there. wall-4 cut the corner south of it and would have left about 1 px of floor between the two lines, so wall-4 and the edge of floor-2 now bend by way of 731,950, 737,947 and 741,941, as the floor data does. In the preview floor shows between the trunk and the wall. The other trunks and the logs stay out.","changed":["wall-16","floor-2","wall-4"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hall-boulders':
        e['text']="The small loops ledge-t2fda2, ledge-t6ecab, ledge-1 and the arc ledge-t0d5c0 are boulders about 2 yalms high that people walk round. The game map leaves them out. Since ticket-2026-12-31 floor-1 has a hole in each, so bare paper shows inside once the fills rock-1 to rock-4 are gone (F004, the decorator's). The outlines are unchanged."
h.append({"id":"boulder-at-crystal","for":["decorator","reviewer"],"applies_to":{"box":[994,1028,1014,1043]},"text":"The boulder of ledge-t0d5c0 stands half behind the crystal of the west hall. Its outline is open to the north-east, and the hole in floor-1 ends on a straight edge from 1005,1030 to 1012,1039. The crystal has to cover that edge and both line ends. If a bare straight edge shows there, tell the cartographer: the outline then needs closing."})
h.append({"id":"trunk-north-way","for":["decorator","reviewer"],"applies_to":{"box":[722,939,742,956]},"text":"wall-16 is a thick tree trunk people walk round (F005), no hole to fall into, so it has no mark and no fill. wall-4 was bent south-east here on purpose, to the edge of the floor data, so that the floor between them stays open."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write("""# Cartographer, 127/0, round r0 (regeneration ticket)

## ticket-2026-12-31

- F005, the trunk in F-7: drawn as a small closed natural outline (wall-16), with no floor inside. wall-4 cut the corner beside it and left almost no floor between the two, so it now follows the floor data there, up to about 2.5 px from where it was.
- The four boulders: their outlines are as they were. The floor ran on under them, so it now has a hole in each, and bare paper shows inside (F-05). The fills rock-1 to rock-4 (F004) are the decorator's to take out; I did not touch them.

Nothing else in the drawing changed.

## Checks

- reach and doors: nothing to report.
- lint names 12 loose ends. None is new: they are the ends the crystals cover and the open ends of the far cliffs.
- drops names three short ones without a line, 1.2 to 2.2 yalms long, at the plateau's north wall and in G-9. I left them as they were and did not look at them closely.

## Unsure of

- The boulder ledge-t0d5c0 stands half behind the west hall's crystal. Its hole ends on a straight edge that the crystal has to cover. My preview has no crystals, so I could not check it.
- From earlier, and still so: where the covered ways begin and end in the east, and the far cliffs, read by eye, may be a few px off.
""")
