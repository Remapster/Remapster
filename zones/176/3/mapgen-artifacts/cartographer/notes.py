import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='west-pool-cut':
        e['text']="The deep hollow and the low tunnel going west from it are a dry pit (W-12, F004): wall-10 is one closed outline with data-pit, and compose fills it brown. No floor in it on purpose. Draw no water here, though the game map tints it greenish: the 3D view shows bare rock at the bottom."
    if e['id']=='deck':
        e['text']="Chamber the game map leaves out. Wooden deck (-17.0) as laid floor, its holes left out; rock ground 0.8 yalm lower in the south-east as natural floor. No line between them, nor at the 1.5 yalm rise to the west platform at x 396, on purpose (W-05 for low stages, F003): only the floor colour changes at the deck's edge. The drops check still lists the platform. Rope fences stand along parts of the deck's edge, and the data calls the low ground out of reach; it is drawn as plain floor. The short line wall-18 beside the ramp stays: the drop there is 1.6 to 2.2 yalm. Its west end is open on purpose, where the drop falls to about 1.5. The ramp of planks at x 512 to 536 may be steps."
json.dump(h,open(p,'w'),indent=2)
json.dump([
{"id":"F003","reply":"fixed","text":"ledge-16 and ledge-17 are out; the floor is as it was. wall-18 stays unchanged: its open end at (516, 1286) is already where the drop falls to about 1.5 (ramp -16.2 over ground at -17.8 is 1.6 yalm; at x 514 the ramp is at -16.4, 1.4 yalm). Without ledge-16 it reads as a short spur of about 11 px on the wall. I kept it for the drop and for F001; if you find it stray, it can go without harm to the rest.","changed":["ledge-16","ledge-17"]},
{"id":"F004","reply":"fixed","text":"wall-10 is now one closed rm-s-wall outline with data-pit=\"1\" round the hollow and its low tunnel, on the old course of wall-10 and ledge-11; ledge-11 is out. wall-1 and wall-2 still end on it, and so does ledge-12. The preview fills it brown up to the line. My own 3D view from (530, 1175) shows bare rock too. The handoff no longer asks for water there.","changed":["wall-10","ledge-11"]}
],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 176/3

## This run, round r0

- **F003, fixed:** the lines at the edge of the wooden deck and at its west platform are out, after the new rule for low stages (W-05). The floor is unchanged. The short line beside the ramp (wall-18) stays, as the drop there is 1.6 to 2.2 yalm.
- **F004, fixed:** the dry hollow in D-9 and its low tunnel are one closed pit outline (wall-10), filled brown. The old line ledge-11 is part of it now.
- Nothing else in the drawing changed.

## The drawing

- **Walls:** taken from the outline of the rock in the height map, simplified, instead of the traced lines, which had gaps, hooks and data edges at the deck chamber. So they carry new ids, not the traced ones. All natural, but for the two short pieces at door _4w7.
- **Added beyond the game map:** the way south to its dead end, door _4w7 and the deck chamber.
- **Drops:** the two rock faces of about 10 yalm, a short bank beside the pit, the south side of the ramp, the steep foot of two boulders.
- **Left out on purpose:** the edges of the low wooden stages, small rocks and lips at the walls, holes in the deck, bunks, level-1 piece P33, low banks round the dark patches of ground.
- **Floor:** natural, except the wooden deck. None in the pit.

## Unsure

- Whether wall-18 still helps: without the deck's ledge it is a short spur of about 11 px.
- Whether people get to the low ground south-east of the deck. The data says no, and rope fences stand along parts of the edge; the step is only 0.8 yalm. Drawn as plain floor.
- Whether the dark patches flagged as water should show as pools. Drawn as floor, after the game map.
- Whether people jump down the two 10 yalm drops (a red arrow, E-09). The data lists both as drops with another way back.
""")
