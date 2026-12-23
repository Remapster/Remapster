import json
p="out/review-delta.json"; d=json.load(open(p))
d["coverage"]["H-9"]="entrance corridor and its bend match the game map; the east end is open and fades as there; clean"
d["summary"]="The halls, their four rooms and the entrance corridor match the game map and the data, and the arena beyond it is drawn well from the pictures. One place misleads: the terrace edge is open above door _479, so the north bridge seems to climb onto the terrace. The rest is small: the buttresses under the long ramps are missing, and the corridor's north end does not fade like the east one."
json.dump(d,open(p,"w"),indent=1)
open("out/notes.md","w").write("""# Review 1, map 151/4: what I am unsure of

- Terrace edge over door _479: the cartographer left it open on purpose, for the door. I ask for the edge of the upper floor to be closed, with the passage dashed below, as at y 656. The door check will then flag _479.
- Buttresses under the long ramps: left out on purpose too. They are solid in the 3D view, but small on the map, so the finding is low.
- Channels south of the middle platform: the data calls them water, the pictures show dark pits. I left the water as drawn.
- Reach reports islands because the map has no exits and the arena has stacked levels. I found no place wrongly cut off.
- The trap floor mark is small and sits close to the dashed corridor walls. It can still be read.
""")
