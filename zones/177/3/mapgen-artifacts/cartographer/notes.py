import json
e=lambda i,f,t,b:{"id":i,"for":f,"text":t,"applies_to":{"box":b}}
D,R="decorator","reviewer"
json.dump([
e("ramp-end-is-passage",[D,R],"The west ramp climbs from -16 to about 0 yalm and leads on to map 1 at its east end. It does not open into the south oval hall beside it, whose floor lies 16 yalm lower. The gap between them is meant.",[800,1128,860,1176]),
e("ramp-end-short",[R],"The floor of the way past the passage runs from x 812 to 844, so it starts 20 px before the data's cut at x 832. A piece of 32 px past the cut would lie over the south oval hall. It is marked data-covered=no: the same tunnel goes on, and the game map shows the ramp as an open way.",[808,1130,848,1174]),
e("oval-halls-plain-floor",[D,R],"The middle of both oval halls has no picture in the data. It is walkable, and the game map shows plain floor: no pit and no hole. The grey bars east and west in the texture are pillars, no ways.",[848,828,940,1220]),
e("hall-gates",[R],"The oval halls open into the corridors between thick pillars, about 5.6 yalm wide. The game map draws these openings as wide as the corridor; here they have their true width (R-06 of the dungeon page).",[880,880,962,1168]),
e("side-rooms-as-walls",[D,R],"The four small chambers and the coffer chamber have doors, but the data keeps none of them apart as a room (rooms.geojson is empty) and the game map draws them as floor. So they are floor with walls, open at the doors, and not in interiors.",[972,838,1078,1210]),
e("side-rooms-crosses",[D,R],"The four small chambers are crosses, as in the data and on the other maps of the zone (F001). The game map draws them round.",[972,838,1078,1210]),
e("great-hall-pillars",[D],"Round pillars, about 3 yalm wide, stand in a ring in the great hall, near (1216,960), (1171,992), (1171,1024), (1171,1056), (1216,1088), (1260,1056), (1260,1024). The game map does not show them, so the floor is plain there.",[1160,950,1272,1098]),
e("simplified-edges",[R],"The scalloped corridor walls and the half pillars on the great hall's wall are left out: they are about 1.5 yalm deep or little more, and the game map has none of them.",[940,838,1308,1210]),
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Report, 177/3, round r1

There were no remarks. One finding:
- F001 (small rooms are crosses on the other maps of the zone): fixed. The four small chambers are now straight-edged crosses after the traced walls. Their openings to the corridor are as they were. Nothing else in the drawing changed. The brief's changes only repeat my own handoff.

## What I drew
- One laid floor (level 0) for the whole map, with built walls: west ramp, two oval halls, corridors with four small chambers, great hall, coffer chamber.
- The north and south halves mirror each other in the data, so they do in the drawing. The west ramp has no counterpart.
- All five doors are open at their true width. The passage to map 1 is open.

## Moved or left out on purpose
- The oval halls' outline comes from the walkable floor and the thin ring, not from the traced lines, which follow the edge of the missing mesh.
- The traced line from the ramp to the south oval hall and the short strokes at the ramp's corners are left out.
- Scalloped walls and half pillars are ruled straight, as on the game map.
- The openings between the oval halls and the corridors are narrower than on the game map: that is their true width.
- The twelve small level 1 pieces along the ramp are slivers of its leaning walls (45 square yalms in all). They have no floor of their own.
- The heights of the tone are not set; the measured main floor (-16) is right.

## What the checks still report
- lint: two stubs of 6 px. They are the two sides of the coffer chamber's door.
- drops: 21 beside walked floor without a line. Most are pillar parts at about -22 yalm, below the oval halls' missing mesh; the others are wall bases at the ramp and the great hall. The tallest is 1.8 yalm. None is an edge people walk along.

## Unsure
- The way past the passage starts 20 px before the data's cut, because the south oval hall leaves no space for 32 px after it.
- The small chambers and the coffer chamber could also be rooms (R-01). The data keeps none of them apart, so I drew them as floor with walls (R-02).
- The round pillars in the great hall are not drawn.
- The ramp climbs 16 yalm, but its tone does not change in the preview.
""")
