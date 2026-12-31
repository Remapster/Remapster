import json
p='out/handoff.json'; h=json.load(open(p))
new={"id":"sewer-water","for":["reviewer"],"text":"The sewer beds are filled with the pond colour, rm-f-pond (S-03), as the remark sewer-channels-are-water asks; it settles F004. The shapes are water-sewer-north, water-sewer-middle (with the low part of the crossing and its way south to the hall) and water-sewer-east, as the cartographer handed them on. They have no edge of their own, because ledge-1 to ledge-27 are the edges. The water ends open, with no edge line, at the six flights of steps; the step lines there moved 1 to 2 px, so that all of them lie on the floor side. This takes back the older entry sewer-channels-open. The game map shows plain ground there. Whether 27/1 looks alike could not be checked from this folder."}
h=[new if e["id"]=="sewer-channels-open" else e for e in h]
for e in h:
    if e["id"]=="arrivals-no-arrow":
        e["text"]=e["text"].replace("they lie in the middle of a room with no edge or mouth to cross","they lie in the water in the middle of a room, with no edge or mouth to cross")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write('''# Decorator, map 27/2, round r0

There were no findings and no remarks for the decorator. The cartographer's remark `sewer-channels-are-water` changed the drawing: the sewer beds have no floor any more and are water.

**Changed**
- The three sewer beds are filled with the pond colour, up to their thin lines: north (I-2 to L-3), middle (G-8 to J-9, with the low part of the crossing) and east (K-5 to M-8).
- The step lines at the six places where steps go down to the water moved 1 to 2 px, so that they lie on the floor and the water ends beside them.
- The handoff no longer calls the channels an open question.

**Kept**
- The ten ponds, the six red two-way arrows at the ladders, the other stairs, and the ladder marks in the three narrow stubs.

**Left out**
- Labels: the game map prints only the title, and there are no exits to other zones.
- Arrows at the two places where people drop in from map 3 (H-7, J-9). They lie in the water now.

**Unsure**
- Whether 27/1 has the same look: this folder does not show it.
- Whether the editors want the three ladder marks: no rule or stencil covers them.
- Where the ladder at C-8 leads: its shaft goes up into black in 3D, and the data lists no passage.
''')
