import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']=("A clean, readable cave: the exit is open, named and has its arrow, the pond, the three domes and the three ledges are in place and match the height and texture maps. "
"One blemish: wall-6 runs a little behind the foot of the rock at two mirrored corners. "
"Whether people start or land on the North Terrace, and with it red arrows or paler lines, stays with the editors, as the handoffs north-part-unreached and no-drop-arrows say.")
d['new']=[{"role":"cartographer","cell":"F-10/b2","box":[724,1266,772,1296],"ids":["wall-6"],"severity":"low","category":"correctness",
"title":"wall-6 runs behind the foot of the rock bank",
"text":"Between x 728 and 772 wall-6 lies at y 1282 to 1297, but the rock begins at about y 1268: there the height map goes up 1.5 yalms at once (-10.1 to -8.5) and on to -6.6 at the drawn line. So a strip of steep rock up to 14 px wide and 3.5 yalms high shows as floor. That is wider and higher than the bank that W-05 lets go without a line. Right would be wall-6 along the foot of the rock, about (728,1277), (737,1273), (748,1267), (759,1267), (770,1277), then back to its own line; the traced wall-t326d4 shows the foot. No second line. Also in: I-10, H-10, the mirror of it, between x 1086 and 1132, where wall-tc5781 shows the foot."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Full Moon Fountain (170/102)

One finding, `low`: wall-6 runs up to 14 px behind the foot of the rock at F-10 and, mirrored, at I-10. Nothing else is wrong that a role could fix.

## Routes

- Toraimarai Canal exit to the tunnel ledge, by J-4, I-4, H-4, G-4, G-5, G-6: open all the way, no step. It ends at ledge-t78384. Heights every 4 px show a rise of 1.2 to 3 yalms and no slope under 45 degrees; the 3D view shows a rock face from wall to wall. Cleared up: the line is right.
- Tunnel ledge to the pond, over the North Terrace, by G-6, G-7, G-8: open floor round the first dome. No way up onto the terrace from either side was found.
- North Terrace to the south part, by F-8 and by I-8: ledge-tfefaf and ledge-t6fe27 close both sides of the pond, 1.4 yalms high at the water and about 3 by the wall, steep all along. Cleared up: no gap is missing.
- South part to the end of the south tunnel, by F-9, G-10, G-11, G-12, G-13, H-13: open all the way. The end is a wall. The 3D view shows the tunnel open there, but the geometry stops and the data has no exit, so E-01 asks for the wall.
- The named places: only the exit has a name. There is no game map to lay beside the map.

## Unsure

- From the only exit people reach the tunnel and nothing more. Ledges cut off the terrace and the south part, and the data gives no other way. This is probably where the battle takes place, but nothing here says how people get in. For an editor: do people start or land on the North Terrace? If so, three red arrows belong on its ledges; if nobody ever gets there, its walls should be paler (F-03).
- The south tunnel's end at x 1040: if it leads on in the game, it should be open. For an editor.
- The carved stone spout over the pond is left out. I agree: from above it would read as an island. For an editor, as it may be what the map is named after.
- `finish` still lists two drops beside walked floor, at (858,744) and (858,762). They lie on the rock shelf outside the wall and need no line.
""")
