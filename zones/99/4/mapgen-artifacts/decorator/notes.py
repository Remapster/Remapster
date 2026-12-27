import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='trap-room-stands':
        e['text']="The original has a statue (trap-room-statue) at (992, 857), which came into this map with the regeneration. In this zone the texture and the 3D view show two fire stands at (988, 856) and (996, 856) and nothing between them, so the statue is taken out and the two stands stay. The banner and the lamp hang on the wall and from the ceiling and are not drawn."
    if e['id']=='trap-floor-sign-kept':
        e['id']='trap-floor-label-kept'
        e['text']="The red sign at the trap floor is gone from the decor this run began with, which fits R-07. The label Trap Floor was still in the labels and is kept, because the brief says to leave approved work alone. R-07 asks for a label only where the game map or a remark names the trap floor, and the game map does not. If R-07 should win here too, remove the label trap-floor."
    if e['id']=='one-way-arrow-past-the-way':
        e['text']+=" The regeneration had put a second, identical arrow on top of it. One is left, with the id one-way-north; drop-arrow, the id that F003 and F005 cite, is gone."
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','a').write("""
# Regeneration run, round r0

No remarks and no findings for the decorator were open. Two things that came in with the regeneration were put right:

- **Trap room**: the statue at (992, 857) is taken out. This zone has only the two fire stands there, seen in the texture and in the 3D view.
- **North drop**: two identical one-way arrows lay on top of each other. One is left, `one-way-north`; `drop-arrow` is gone.

The rest of the decor and the label "Trap Floor" are as they came.

Unsure of:

- Whether the label "Trap Floor" should stay. Its red sign is gone, and R-07 wants a label only where the game map or a remark names the trap floor. It was left because the brief says to leave approved work alone.
- F005 (the arrow's light border makes the lines under it pale) is for compose and still open. It cites `drop-arrow`, which is now `one-way-north`.
- Whether the arena belongs on this map (F001) still waits for the editors.
""")
