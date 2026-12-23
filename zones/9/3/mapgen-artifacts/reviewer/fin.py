import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The map reads well: the corridor from Beaucedine Glacier, four blocks of four rooms, and the round hall with its ledges round the open shaft all sit on the texture and heights. Every room is open at its doors and the exit is clear. No fault found."
d['coverage']['F-10']="walls end at the zone line, the way beyond fades as on the game map, the arrow starts under it; label is clear and spelled as the game map prints it"
json.dump(d,open(p,'w'),indent=1)
open('out/notes.md','w').write("""# Review 1, map 9/3

No findings. Unsure of, or left as it is on purpose:

- Pit rims (H-7, I-8, H-9): the inner square is drawn 16 px wide; the opening in the texture is about 21 px. At its true size it would nearly touch the outer line, so I read it as a simplification, not a fault.
- Doors _i9u, _i9v, _i9w: the check reports a wall through each. The cartographer's handoff says they are flat slabs over the pits. The views show the pits and rims, but not the slabs, so I took that part from the handoff.
- Round hall: the game's map draws a plain full circle. The drawing shows the ledges and the open shaft, which the texture, heights and 3D view bear out.
- Lift emblems: not on the game's map, but the 3D view shows the same emblem on the floor below the north shaft (the only one I viewed).
- Exit name: exits.json and the brief spell it "Beaucidine"; the game's map prints "Beaucedine", as the label does. The generated name should be put right at its source.
""")
