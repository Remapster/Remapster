import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']["C-14"]="empty, right: the game map's shapes here are only its compass, ours stands in the southeast"
d['summary']="The map is true to the data and to the game map: every way is open, walls join, and all five gates, both halls and both footbridges are there. The south footbridge's ends are now dashed like the north one's, as the remark asks. No finding is open."
d['remarks']={"cartographer:south-footbridge-ends-dashed":"followed"}
d['new']=[]
d['changes']=[{"id":"F001","status":"fixed","why":"floor-5, floor-6, floor-32 and floor-33 all have data-covered=\"yes\", and in the finished map all four ends are dashed from the side wall on and fade out. The sides over both chambers, x 596 to 708, are solid."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review of 259/13, Rala Waterways [U], r0 for the regeneration ticket

All 55 cells looked at. The change from master is kept: floor-5 and floor-6 are marked as covered, and floor-32 and floor-33 now too, as the remark south-footbridge-ends-dashed asks. F001 is fixed. No new finding, none open.

## Routes

- North gate (259/11) to the central platform: E-4, E-5, under the footbridge, E-6, F-6, F-7, G-7, H-7, H-8. Open all the way; the footbridge reads as lying above.
- Northeast gate (259/12) to the chamber in H-6, from there west and south to G-7, and east into the north hall, I-6 to J-7. Open.
- West gate (259/4) to the central platform and on to the junction in I-8: E-8, F-8, G-8, H-8. Open.
- North hall to south hall, by the west way (I-7 to I-10) and by the east chamber (J-7 to J-10). Both open. Cleared up: the ways down into the north hall are smooth in the height map, so they are ramps and need no stairs.
- Central platform to the southwest gate (259/5): H-9, G-9, F-9, F-10, E-10, E-11, under the footbridge, E-12. Open.
- G-9 to the southeast gate (259/14): G-10, H-10, H-11; and from H-10 into the south hall, I-10. Open.
- South hall: the walks round and between the four openings all join, I-10 and J-10.
- The two footbridges: from this map nobody gets onto them. Their dashed, fading ends show that they go on elsewhere.

## Unsure of

- **Colour of the channels, for an editor.** They have the river colour, because the game map tints them green. The data has no water there, and the 3D view at (652, 640) shows dry paving about 11 yalms below the planks. W-12 (dry hollow, 2026-12-29) says that a deep dry hollow nobody can walk in is a brown pit, also where the game map tints it like water. Its examples are hollows on Beaucedine Glacier, not the ground round walkways that fills most of a map. I do not know whether it is meant here, so I raised nothing: it concerns every map of the zone, and changing this one alone would set it apart (Z-01). My earlier reports said that the style guide does not settle the colour; this rule may.
- **Gate bars.** The game map draws each gate as one bar across the way. Ours leaves the way open between two halves (E-01). The west gate stands where the data has it, about 12 px west of the game map's.
- **Floor tone.** The two halls lie about 5 yalms below the ways, yet the floor looks even. That is compose's normal scale for a map with little height (H-01).
- I see only this map, so I did not compare the gates and footbridges with the neighbouring maps.

## What the tools flagged, and why it is no finding

- doors: `_77q` has no line because it is the southeast gate, an open passage.
- drops: those in the north hall are timber and crates on the deck, those in the chambers low things under 2.5 yalms at the edges, as the cartographer's handoff left-out says.
- decor-check: the ten gate halves lie on the end walls on purpose.
- reach: the two islands are the footbridges, which a handoff names as meant.
- C-14: the game map's shapes there are its compass.
""")
