import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage'].update({
"G-9":"the way east, the narrow way west and the side tunnel south all open from the junction; clean",
"H-9":"only the south wall of the tunnel above; clean",
"G-10":"foot of the south end chamber, closed as on the game map; its marker is a question mark, which is not drawn (N-02)"})
d['summary']="The cave is drawn whole: walls join, all ways are open, and the three lava pits are closed and filled. Ra'Kaznar Inner Court is not named in I-6, and rightly: people only arrive there, and N-02 gives places of arrival no name. The teleport that people do leave by, to Morimar Basalt Fields in E-9, has no name and needs one."
d['remarks']={"decorator:ticket-2026-12-31":"not followed, and rightly: the brief marks the point at 1120,768 \"people only arrive here\", and N-02 (Akaden and Spalose, 2026-12-30) ends \"Teleports inside the zone and places of arrival have none\". The editors' rule ranks above this remark by Bev, which leaves that sentence out. No finding for I-6."}
d['new']=[{"role":"decorator","cell":"E-9/c3","box":[650,1120,694,1176],"ids":[],"severity":"medium","category":"missing",
"title":"The teleport to Morimar Basalt Fields has no name",
"text":"The brief's table of exits has a teleport to Morimar Basalt Fields (265) at 672,1153, marked \"people only leave here; Teleport to\". N-02 (Akaden and Spalose, 2026-12-30) gives a teleport to another zone that zone's name beside it, small and pale. The map has nothing there, so this end chamber reads as a dead end though it is a way out of the zone. Right: one label \"Morimar Basalt Fields\", type door, beside the chamber on the bare paper, clear of the walls and between two horizontal grid lines, with no arrow and no opening in the wall. The place in your handoff teleport-265-name (anchor 672,1153, offset -90,-2.6, wrap 169) will do if the label check passes it. ticket-2026-12-31 says nothing else needs to change, but it is by Bev and the editors' rule ranks above it. The name at I-6 stays left out."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 for the regeneration ticket, map 269/2, Moh Gates

One new finding, medium, for the decorator: the teleport to Morimar Basalt Fields in E-9 has no name (N-02).

The name the ticket asks for, Ra'Kaznar Inner Court in I-6, is not on the map. I did not raise that. The brief marks the point as a place where people only arrive, and N-02 gives those no name. The editors' rule ranks above the remark, which is by Bev.

## Routes

- South-west end chamber (E-9) to the west hall (E-8) and round the ring by F-8 and F-9: open all the way. The chamber looks like a dead end, though a teleport leaves from it: raised.
- West hall by F-7, G-8 and H-7 to the north end chamber (H-7): open. The chamber is a dead end on the game map too, and no marker lies there.
- H-7 by H-8 and I-7 to the east hall (J-6) and the end chamber in I-6: open. That chamber is where people arrive from Ra'Kaznar Inner Court, and it has no name, as N-02 has it.
- East hall by I-7 and I-8, with the loop round the rock in J-8, to the south-east bend (I-9): open. The way passes the south pit on both sides.
- South-east bend by H-8 to the junction in G-9 and the south end chamber (G-10): open. Only a question mark lies there, which is not drawn.
- G-9 by the narrow way west to F-9 and back to the west hall: open.

Against the game map, all three lava places are there. The squiggles of its walls are vent shafts and are left out (W-07).

## What I am unsure of

- Both teleport directions rest on marks set by hand in the brief. If they are wrong or swapped, the name belongs at I-6 and not at E-9. An editor who knows the place can settle it.
- An editor may want the name at I-6 all the same. The decorator's handoff teleport-276-arrival has a place ready for it.
- `drops` lists 8 places with no line, 1.0 to 1.5 yalm high and at most 3.3 yalm long. I take them for uneven cave floor.

Settled since the last report: whether people can walk on the lava. `stops.geojson` has unseen walls round all three pits, so they are pits (W-12).
""")
