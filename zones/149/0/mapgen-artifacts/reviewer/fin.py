import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Walls, ways, huts, exits and names are right, and both remarks are still followed. The ticket asks for a gold north pool, but the newer rule W-12 makes every hollow with water in the data a pond: the north pool is right in green, and the three gold pools are the ones to change. Two blemishes are left: the stakes across the river's ends, and the glow of one exit sign."
d['new']=[
{"role":"decorator","cell":"E-8/a2","box":[592,994,622,1010],"ids":["well.west","well.south","well.east"],"severity":"medium","category":"wrong",
"title":"Three pools are gold like buildings, but they hold water",
"text":"well.west (604,1003), well.south (996,1237) and well.east (1580,1124) have the gold fill of a building. The brief lists all three under 'Hollows with water': deep water, 11.3 yalm under the floor beside them. W-12 (Akaden, 2026-12-31) says that such a hollow is a pond, filled with rm-f-pond, and the brief adds that at the bottom of a hollow the data decides, not the game map, which tints these three gold. So the gold of R-06 and L-01 does not hold here. Right: the same three outlines with rm-f-pond on the water layer, drawn as water.north-pool is, in place of the gold shapes on landmarks; the cartographer's walls round them stay. water.north-pool (1130,741) is right in green and stays, though the ticket asks for gold there: with this change all four have one fill, as L-01 wants. The handoff gold-wells needs a new text. Also in: H-10, L-9."},
{"role":"decorator","cell":"H-6/b2","box":[1008,726,1022,746],"ids":["barrier.north","barrier.west"],"severity":"low","category":"design",
"title":"The stakes across the river's two ends are a thin brown line, not the bar of E-15",
"text":"At (1016,737) and (521,929) wooden stakes stand across the river. At the north end the texture shows the river bed going on west behind them, and people can walk in the river. The map closes both ends with a thin rm-s-decoration line, which looks like a bank. E-15 (Akaden, 2026-12-31) gives a barrier that always closes such water a red-brown bar from shore to shore: one closed shape with four corners, 4 px wide, rm-f-barrier with rm-s-barrier, on decorations, its ends on the wall lines, in place of barrier.north and barrier.west. That the stakes never open is read from the data, not tried in the game; if that is not enough for you, keep the lines and ask the editor in your handoff. Also in: D-7."},
{"role":"compose","cell":"I-9/a1","box":[1080,1082,1124,1110],"ids":["ledge-971","wall-962"],"severity":"low","category":"readability",
"title":"The glow of the exit sign at z45a pales the lines beside it",
"text":"Round the blue sign at the cave mouth the light glow lies over the lines: the east end of the pit ledge-971 near (1086,1086) and the river bank wall-962 near (1121,1087) and (1100,1107) fade beside it. L-06 lets a halo take away from fills, but from no line. Right: the glow lies under the walls, and the sign itself stays on top."}]
d['changes']=[{"id":"F005","status":"withdrawn","why":"My request was wrong by the newer rule W-12 (Akaden, 2026-12-31): the brief lists this hollow with deep water, so the pond green of water.north-pool is right. That the four pools should have one fill goes on in the new finding on well.west, well.south and well.east, which are to become ponds too."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes');j=r.index('## What I am unsure of')
routes=r[i:j].replace("- River to the north pool (H-6, I-6): the pool's colour raised.","- River to the north pool (H-6, I-6): clear; the pool is green as W-12 asks. The gold pools at E-8, H-10 and L-9 are raised, and so are the stakes at the river's two ends (D-7, H-6).").replace("clear; the name stands apart with a leader.","clear; the way ends at a blue sign.").replace("- Footbridge in I-8 to the terrace and the cave mouth z45a (I-8, I-9): clear.","- Footbridge in I-8 to the terrace and the cave mouth z45a (I-8, I-9): clear; the sign's glow pales the lines beside it, raised.")
head="""# Review r0 of map 149/0 (Davoi), regeneration ticket of 2026-12-31

The map does not have what the ticket asks for, and should not get it. The ticket wants the north pool (I-6) gold like the other three. W-12, dated 2026-12-31, says that a hollow with water in the data is a pond, and the brief lists all four pools with deep water. So the green north pool is right, and the three gold ones (E-8, H-10, L-9) are to become green. F005 is withdrawn, and a new medium finding for the decorator takes its place; it sends the map back.

Two low findings are new as well: the stakes across the river's ends should be the red-brown bar of E-15 (decorator), and the glow of the exit sign at z45a pales the lines beside it (compose). All 44 cells were looked at. Both remarks are still followed.

"""
uns="""## What I am unsure of

- **The pools' colour.** The ticket, and the game map for three of the pools, say gold; W-12 and the brief say pond. I followed the style guide, as it ranks before the ticket. An editor who wants gold here has to say so in a remark.
- **The stakes in the river.** That they never open is read from the data. At the west end I saw the stakes only from a bad angle.
- **Gates.** The data has doors across the ways to z456 (_459) and z454 (_45c, _45d, _45e). The 3D view shows no gate leaf at either, so I left the ways open. If they stand shut in the game, R-03 wants two thin lines there; an editor would have to say so.
- **Small arrows.** At 0.3 of their size the four arrows are hard to see on the whole map. The remark asks for that size.
- **The plank over the palisade.** That people can cross eastwards is read from its heights; nobody has tried it in the game.
- **The hut at (1428,1230), wall-51087.** The walkable floor runs through it, so people may be able to walk there.
- **Long leaders.** Those of Devil's Finger and Bellenorque Abbey cross more lines than N-11 allows; the game map leads both the same way. The leaders of the exits to Monastic Cavern that the tool still flags are not on the finished map: signs stand there now (E-12).
- **Subtitle.** The game map has "~La Vaule~" under the title; ours has no second line. This is for the editors.
"""
open('out/report.md','w').write(head+routes+uns)
