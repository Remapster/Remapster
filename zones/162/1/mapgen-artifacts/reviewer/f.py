import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is right and reads well: rooms, 31 doors, hall, links and corridor match the data and the game map. The upper stair ends are now closed to the rooms below, and the corridor's steps are drawn. Only a hairline at zoom 8 is left, for compose."
d['coverage'].update({"G-9":"unchanged: hall corner, west link and room, doors open","H-9":"unchanged: links, rooms and doors match the data","G-10":"unchanged: both rooms and their door",
"H-10":"wall-34 closes the room fully, the east leg fades out before it, the west leg is open; a hairline at the fade's end: raised for compose"})
d['changes'].append({"id":"F002","status":"fixed","why":"stair lines stand across all three flights, thin and faint, where the 3D view and the heights have the steps; both corners are plain"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r1, map 162/1

F001 and F002 are fixed. One new finding, low, for compose: a very faint line where the fade of the south stair leg ends, seen only at high zoom.

Unsure:

- **Gallery strip on the hall's east wall.** It is drawn as floor without edges, a slightly lighter patch at the corridor's mouth. F-07 asks for solid edges, but they would close the way in, and the game map leaves the strip out. I raised nothing. The editors may prefer to leave it to map 162/2.
- **Stair lines on the east legs.** They stop where the fade starts, about 10 px before the steps end. Lines in the fade would stand out dark, so I find this right.
- **Drops report.** Beside the pillar feet and small things in the rooms, it now lists the sides of the faded stair leg. That comes from the fade and is no fault.
""")
