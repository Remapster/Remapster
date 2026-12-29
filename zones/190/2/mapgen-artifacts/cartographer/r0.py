import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='courtyard-walls-drawn':
        e['text']="The free-standing stone walls in the courtyard are 8 yalms high and change how people walk, so they are drawn (W-08). The game map leaves them out. The courtyard's walls, and those of the way south, stand on grass, so they are natural and uneven (W-01), as on 190/1 (F003). Only the three-sided line at the stairs stands on laid stone and is straight. The free ends of the walls inside taper (W-10)."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
ids=["wall-tcdd6d","wall-t4d4f3","wall-ta238b","wall-t717b2","wall-7","wall-8"]
json.dump([{"id":"F003","reply":"fixed","text":"The six walls are now rm-s-wall, with their points as they were. The texture shows grass on both sides of the walls in the courtyard and along the way south. wall-t2ec20, wall-5 and wall-6 stay rm-s-wall_built. The handoff courtyard-walls-drawn, which gave the reason for straight walls, has new words. In my preview the free ends of wall-t4d4f3 now taper, which F002 asked for; so do the two ends at 1048,1094 and 1064,1094. I could not compare with 190/1 itself, as its drawing is not in my folder.","changed":ids}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# 190/2, round r0

F003: fixed. The courtyard's walls and those of the way south stand on grass, so they are now natural and uneven, as the finding says 190/1 has them. Their points are the same. The lines at the stairs stand on laid stone and stay straight. Nothing else in the drawing changed.

F002 (for compose): in the preview the free wall ends at (1026, 1010) and (1086, 1010) now taper, as natural walls do.

The drawing as a whole:

- Tunnels: natural walls and floor on level 0, from the traced lines, simplified. The two stairways and the tiles at the door are laid floor.
- Courtyard: one floor on level 1, with natural walls; the tunnel walls under it are dashed. Its free-standing walls are drawn, which the game map does not do. It is closed to the south; the way south behind it has paler walls, as nobody can reach it.
- Door _5a1: an opening of 10 px (6 yalms) in a built wall.
- Passages to 190/1 and 190/14: open, with a short way past each.

Left out on purpose: the two short cave ends at (950, 928) and (1226, 1120), closed off by rock with nothing behind; the game map leaves them out too. Buttresses on the courtyard's walls and small nooks.

Unsure:
- How close the courtyard now looks to those of 190/1: that map is not in this folder.
- The two wall ends at (1048, 1094) and (1064, 1094), on both sides of an opening, now taper too. W-10 keeps full width only at openings in built walls.
- Whether the rock in the mouth of those two cave ends, and at the way to 190/14, opens in the game.
- What the way south of the courtyard is for. Players cannot reach it from the courtyard, and it is left open where the data ends.
- One traced id stands on each long line; several short traced lines were joined into it.
""")
