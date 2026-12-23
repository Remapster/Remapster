import json
json.dump([
{"id":"exit-name-spelling","for":["surveyor","reviewer"],"text":"exits.json and brief.md spell the exit to zone 111 'Beaucidine Glacier'. The game's map prints 'Beaucedine Glacier', and the label uses that. The zone's name in the source data looks misspelled.","applies_to":{"box":[1354,600,1560,704]}},
{"id":"lift-added","for":["reviewer"],"text":"The game's map draws the shaft as an empty circle and names nothing in it. The small disc with a triangle pointing down, and the label Lift, are added on purpose: they mark lift @091 down to map 9/0. The label's leader crosses the shaft's own rings and passes out at their north-east corner, (1065, 983); the shaft has no room for the word.","applies_to":{"box":[1008,900,1160,1040]}},
{"id":"exit-label-row","for":["reviewer"],"text":"The game's map prints the two lines of the exit name across the grid line at y 704. The label sits just above that line, with the same left edge.","applies_to":{"box":[1354,600,1560,704]}}
],open('out/handoff.json','w'),indent=2)
open('out/notes.md','w').write("""# Decorator, map 9/2, round 1

No notes or findings came with this round.

- Water: none. There is no water.webp and the game's map shows none.
- Landmarks: the game's map draws only the round shaft, which the floorplan has. Added the lift in its middle: a disc with a triangle pointing down.
- Labels: the exit, spelled Beaucedine as the game's map prints it (exits.json has Beaucidine), and "Lift", from the brief.
- The rooms and corridors are bare in the textures, so they stay empty.

Unsure of:
- "Lift" is not on the game's map. Its leader crosses the shaft's rings, which the leader check counts as too many lines.
- The short lines across the stair ring are drops by the cartographer's account. I did not mark them as one-way: nothing here shows that people can jump there.
""")
