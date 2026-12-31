import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='castle-wall-east':
        e['text']="The game map draws the castle's outer wall in the east, off this map's floor. mg view of the whole zone shows it in the same place. It is decor on landmarks, group ways-past, from y 682 to 1306 as on the game map, and open at the two low ways east, though the game map runs its line across them (E-01). The raised middle way is shut by wall-54 at x 1176; the two short pieces beside it (castle-wall-mid-n and -s) now stand at x 1176 too, 2 px west of before, so that they make one straight line with it. It is a filled ink shape, 3 px wide, with ends that narrow to a point over 30 px (F005), as my role may not use wall classes."
h=[e for e in h if e['id']!='tower-drop-arrows-meant']
h.append({"id":"tower-drop-arrows-meant","for":["cartographer","reviewer"],"applies_to":{"box":[868,804,1116,1180]},
"text":"Each of the four round openings has one red one-way arrow (drop-nw, drop-ne, drop-sw, drop-se) over its rim, by the remark tower-drop-arrows. It goes before the rule that a hole has no arrow (W-11, E-09). The ledges inside have none, on purpose. The arrows are at the smallest size, 0.3, as the remark asks."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Castle Zvahl Baileys, map 161/2: decorator, r0

A run for a regeneration ticket. One remark, no findings.

- **tower-drop-arrows**: done. One red one-way arrow, size 0.3, at each of the four round openings, over the rim at (920,828), (1064,828), (920,1156) and (1064,1156), from the floor into the dark. The heads touch no ledge, and the ledges have no arrows.
- **Castle wall in the east**: the two short pieces beside the raised middle way moved 2 px west, to x 1176. The way is now shut by a wall there, and the pieces stood out from it by 2 px.
- **The rest** is as it was: the stairs, the long outer wall and the one exit label, Castle Zvahl Keep. The new grille walls touch none of it. The map has no water, and the game map prints no names besides its title.

## Unsure

- At size 0.3 the arrows are small on the whole map. The remark gives this size, so I kept it.
- The game map draws the outer wall across the two low ways east. I left them open (E-01).
- The faint seam at x 1151 on those two ways (F002) is for compose; see the handoff.
""")
