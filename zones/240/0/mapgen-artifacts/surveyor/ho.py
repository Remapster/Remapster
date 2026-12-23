import json
C="cartographer";R="reviewer"
def e(i,f,t,b): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
e("orastery-two-floors",[C,R],"The Orastery has two walkable floors. Layer street shows the upper one, the terrace (9 to 11 yalm), reached by the two outside stairs at x 137-140 and 161-164, y 212-222. Layer orastery shows the hall (sub-area 411) and the ground round it, under the terrace. The terrace's outer edge and the inner sides of both stairs have few or no wall lines in street: take them from the picture.",[136,198,165,241]),
e("orastery-tower",[C,R],"The round tower on the terrace, which the game's map draws, is cut to its base in street. The oval ring there is the tower's wall, not a room of its own. The two-coloured floor of the hall in orastery, split along a diagonal, is only how the game textures it: no edge there.",[143,204,158,223]),
e("ship-cabins",[C,R],"The game's map draws the four ships as roofed shapes. Their cabin roofs are cut to show the shop rooms (412 in the guild's ship, 413 in the other three). Only the small plank room by the entrance has a floor; the black rest of each cabin is the empty hull: no floor, and no water either.",[92,229,285,312]),
e("ships-under-95",[C,R],"Room 413 shows 94%: the rest lies under the door canopies on the ships' sides, which stay.",[250,238,258,306]),
e("warehouses",[C,R],"The three warehouses show their inside floor because the roofs, which the game's map draws, are cut. The two in the north are closed: nobody walks inside. The third, in the west, counts as street-level floor in the data. A strip of ground runs behind it to the cliff.",[100,140,238,210]),
e("rock-passages",[C,R],"The street runs through covered rock passages here and at box 304,165,336,190. The rock over them is cut, so the passage floor shows with nothing round it; the white or black beside it is land with its top removed, not water.",[186,176,242,218]),
e("land-with-no-top",[C,R],"The land pieces round the harbour are square tiles. Black squares with straight sides inside the land (x 16-80 y 176-240; x 16-48 y 336-432; x 176-208 y 176-208; x 336-368 y 176-208; x 496-512 y 176-208 and 400-432) are the sea bed showing where there is no land top, not water. The straight wall lines along them, and the one along y 495, are no edges.",[16,140,512,496]),
e("agency-roof",[C,R],"The grass roof of the air travel agency is cut to show its two rooms, 408 and 409. Nobody can get on the roof. The dark patches in 409 are floor in another texture.",[391,198,423,229]),
e("airship-cabin",[C,R],"The square room off the pier is the airship's cabin, 416: one storey at 2.5 yalm. The second storey the data gives, at 6.4, is the rim of its roof.",[436,237,451,252]),
e("pillars-and-lighthouse",[C],"The middle of each of the two ringed jetties is a solid stone pillar, about 20 yalm high, not water. The lighthouse keeps its tower.",[105,346,162,373]),
],open("out/handoff.json","w"),indent=1)
open("out/notes.md","w").write("""# Port Windurst, 240/0: survey notes

## Layers
- `street`: streets, piers, ships, shops, and the Orastery's terrace with its two outside stairs.
- `orastery`: the same place with the terrace taken off, for the hall and the ground beneath it. The hall lies under walkable floor, so one picture cannot show both.

Cover: street 99.9%, orastery 99.8%, all floor 99.8%. Only room 413 is under 95% (93.9%): door canopies on the ships.

## Removed
Tree crowns and palms, roofs over streets and rooms, ship cabin roofs and ceilings, the rock over the covered passages. The capes, the west hill, the far shores, the lighthouse and the two jetty pillars are kept.

## Counted as no floor
The west hilltop, the roofs of the third warehouse and the air travel agency, the roof and mast of the guild's ship, a palm crown, ornaments on the consulate and the rim of the airship cabin's roof. I saw no way up to any of them.

## Notes and findings
No notes for the surveyor and no open findings. The cartographer's notes `rock-passages` and `islets` are helped by the trim: the passages are open from above and the islets in the data all show.

## Unsure
- The west hilltop is a large area (about 7060 square map units) left out of the count. It is its own piece of floor in the data and the cliffs round it are 15 to 20 yalm high.
- The third warehouse counts as walkable in the data, but its door may never open.
- Land north of the harbour has no top in the pictures where the cut went through; it was left so, since it lies over or against the streets.
""")
