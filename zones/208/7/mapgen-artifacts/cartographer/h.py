import json
A=["decorator","reviewer"]
def h(i,t,b,**k): return dict(id=i,**{"for":k.pop('to',A)},text=t,applies_to={"box":b},**k)
json.dump([
h("hole-in-hall","The hole in the hall reaches from the north wall to the south wall, as in the texture and in 3D, so the hall's east part is cut off from its west part. That is so in the data and is no mistake. People drop through it to the cave's south end, about 21 yalms down; there is no way back up. It is a hole, so it gets no red arrow (E-09).",[1120,978,1348,1044],meant=True),
h("cave-under-hall","The cave lies far below the hall and runs on under it to the hole. The hall's north wall stands above the cave, so it crosses the cave's way on the map on purpose. The dashed line east of the hole is the cave's east wall under the hall; on the west side it runs along the hole's rim and is left out.",[1120,940,1188,1044]),
h("open-ends","The data ends at the hall's east end (x 1344) with no wall, and nothing lies beyond. The last 36 px of its floor are drawn as a way past, so that it fades out as on the game map. The cave's end at y 704 is the way past the exit to the Western Altepa Desert and fades in the same way.",[1300,976,1690,1048]),
h("exit-label","The zone line of the exit to the Western Altepa Desert lies inside the cave at (1546, 632); the way goes on east and then south to (1664, 704). The label starts on top of that way and needs another place.",[1540,600,1700,745],to=["decorator"]),
h("cave-not-on-game-map","The game map leaves out the cave and the hole. Both are walked floor in the data, so they are drawn.",[1120,600,1690,1044]),
h("rocks","The two closed outlines in the chamber are free-standing boulders, not holes. The boulders at the walls are bumps of the wall line. Small rubble in the square corridor is left out.",[1130,600,1690,960]),
h("hall-plinths","A row of low stone plinths and a step of under 1 yalm run along the middle of the hall; they have no line. There are no stairs on this map.",[1000,990,1344,1030],to=["decorator"])
],open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write('''# Report, 208/7, round r0

There were no remarks and no findings.

**Drawn.** The square corridor, the chamber between the two doors and the hall have straight built walls. The cave from the hole to the desert has natural walls. Both doors are openings of their true width. The west passage and the desert exit are open and fade out.

**Moved or left out on purpose**
- The walls run straight along the wall face; the pilasters, about 1 yalm deep, are left out. The two door walls are single lines at the doors.
- The rim of the hole comes from the texture. The traced ring inside the shaft is not used.
- The boulders at the cave's walls are part of the wall line. The two that stand free have outlines of their own.
- The hall is on the upper level, as the cave runs on under it. One dashed line shows the cave's east wall there.
- The last 36 px of the hall's floor in the east fade out, as the data ends there without a wall.

**Unsure**
- Whether people fall through the hole in the game: the data has no opening in the dark surface in the shaft. The surveyor's reading is used, and it is marked as a hole.
- What lies past the hall's east end: the zone has no geometry there.
- The hole reaches both walls, so people may not get past it to the hall's east part.
''')
