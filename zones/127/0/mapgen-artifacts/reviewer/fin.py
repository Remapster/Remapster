import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="Both wishes of the ticket are in the map: the four boulders in the halls have bare paper inside their outlines, and the trunk at the mouth of the north way has its small closed outline with floor free on all sides. The way from the Qufim Island exit through both halls to the plateau is open on both branches, and nothing else got lost. One blemish is new: the sides of the exit's way are dashed, though it lies in a cave."
d['remarks']={
"cartographer:ticket-2026-12-31":"followed: wall-16 is a closed natural outline at 723,940 to 730,947 with no floor inside, and the outlines of the four boulders are kept, with a hole in floor-1 in each",
"decorator:ticket-2026-12-31":"followed: the fills rock-1 to rock-4 are gone and bare paper shows inside all four boulders; the trunk has no fill"}
d['new']=[{"role":"cartographer","cell":"M-9/a2","box":[1600,1110,1644,1134],"ids":["floor-5"],"severity":"low","category":"design",
"title":"The sides of the way past the Qufim Island exit are dashed, though it lies in a cave",
"text":"From 1603,1114 and 1603,1127 to about x 1640 both sides of floor-5 are dashed. E-02 (2026-12-30) asks for solid sides past an exit in a cave, as rock lies over everything there, and for dashes only under a gate, a building or an upper floor. The 3D views from 1595,1120 to the east and to the west show one rock tunnel with a roof on both sides of the zone line, and the view from 1290,1200 shows the same roof over the east hall, where the walls are solid. No gate or building stands at the exit, and the game map draws both sides solid up to about x 1645. Right: both sides go on solid and fade out at the open end, such as with data-covered=\"no\" on floor-5. The dashed ways wall-12 to wall-15 to the plateau are right and stay (E-08)."}]
d['changes']=[
{"id":"F004","status":"fixed","why":"rock-1 to rock-4 are gone; at zoom 4 all four boulders show bare paper inside whole outlines, and the crystal's edge closes the one at 1004,1036 with no gap and no straight floor edge"},
{"id":"F005","status":"fixed","why":"wall-16 stands round the hole of the floor data at 723,940 to 730,947, closed and bare inside; at zoom 8 floor shows between it and wall-4, whose new bend follows the floor data"}]
d['coverage']['M-9']="exit open, name and arrow clear of all lines; the sides of floor-5 are dashed though it is a cave (raised)"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 127/0 (Behemoth's Dominion)

The ticket's two wishes are in the map, and F004 and F005 are fixed. One new finding, low: the sides of the way past the Qufim Island exit are dashed, though it lies in a cave (E-02). All 27 cells were looked at.

## Routes

- Qufim Island exit to the east hall, by M-9, L-9, K-9, K-10, J-10: open, name and arrow clear. Raised: the dashed sides past the exit. The crystal closes the hall to the north.
- East hall to the west hall, by J-9, I-9, H-9: open. The boulders read as things to walk round; the crystal reads as a barrier, and the pale walls behind it as ground out of reach.
- West hall to the plateau by the north way, H-8, G-8, G-7, F-7: open; the covered part has open mouths. The trunk at its west mouth is drawn and leaves the way free.
- West hall to the plateau by the south way, H-9, G-9, G-8, F-8, E-8: open; the covered part has open mouths.

## What the checks flag, and why it is fine

- lint, 12 loose ends: ten lie under or at the edge of the two hall crystals, which close them. The other two, wall-5 and wall-11, taper out where the game map's edge of the high ground ends.
- drops, 3: at 602,883 and 590,878 at the foot of the plateau's north wall; at 904,1169 a step of 1.5 yalms at the wall. Judged from the pictures, not in 3D.
- decor-check, 1: crystal-north-west over the ends of wall-6, as its handoff says.
- Holes of over 9 square yalms in the floor data with no outline: one, 14.1 square yalms at 613,911 to 634,925 in E-7. The texture map shows two thin crossed logs there, which W-08 leaves out.
- gone.md: nothing is gone.

## Unsure

- Who mends the dashes past the exit: the cartographer can with a mark on floor-5, but compose chose them, perhaps because the map's type is world. Other world maps with a cave at an exit may have the same.
- In 3D the walls of crystal are smooth white humps with low necks, like the crystal chain of L-06. The game map draws them as wide bands in one piece, and the remarks ask for bands, so I raised nothing.
- The arrow starts about 30 px after the drawn way ends. The game map has a similar space, so I raised nothing.
""")
