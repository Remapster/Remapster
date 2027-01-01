import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map reads well: five halls, their corridors and stairs are all joined, and the two cracks are clear pits with a way round each. All four soil beds of the east hall now have the natural floor colour, as the ticket asks. One blemish is left, for compose: the wall of the conflux hall is thinner where the spires meet it."
d['remarks']={"cartographer:ticket-2026-12-31":"followed: floor-3, floor-4 and floor-5 have the natural floor colour along the soil's edge in the texture, with no wall line; floor-2 still has it"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"floor-3, floor-4 and floor-5 lie on the three beds and follow the soil's edge in the texture, in the colour of floor-2 and with no wall line."},
{"id":"F002","status":"open","why":"Still so in the finished map: at all seven spires the paper fill covers the outer half of the wall line, clearest at spire-south (1080,1161) and spire-east (1157,1084)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of map 182/108, Walk of Echoes

Run for regeneration ticket #1728. All 31 drawn cells were looked at. No new finding. F001 is fixed; F002 (low, for compose) is still open.

## The ticket

The three other soil beds of the east hall have the natural floor colour: floor-3 (J-8), floor-4 (J-8, K-8, J-9, K-9) and floor-5 (K-9, K-10). Held against the texture, each follows the edge of the soil. There is no wall line round them, and floor-2 in the north-east still has its colour.

## Routes

The map has no exit or passage in a wall; the only way out is the conflux at (1104,1108). There are no names, so the halls are given by their place.

- Conflux hall to west hall: I-9, H-8, G-8, F-8. Stairs, open at both ends. Clean but for the thin wall at the spires (F002).
- West hall to south hall: E-8, F-9, G-10. Wide open, a slope with no steps by the handoff stairs-seen. Clean.
- South hall to east hall: G-10, H-10, I-10, J-10. Two flights with a landing. Clean.
- East hall, south to north: K-10, J-9, K-8, K-7. Round the west end of the south crack and the east end of the north one. The cracks read as pits, the beds as soil. Clean.
- East hall to north hall: J-7, I-7, H-7. Stairs. Clean.
- North hall to the end of its corridor: H-6, I-6. The way ends broken in the air; closed, as no exit is there.
- West hall to its west end (D-8) and its south-west end (E-9, E-10): both broken off and closed for the same reason.
- East hall to its south-east end: K-10, K-11. The same.

## Tools

lint, doors, drops, labels, leaders and decor-check are clean. reach names one island, which the handoff conflux-no-opening explains: rightly, as the way out is no gap in a wall.

## Unsure

- The foot of tree-west stands on the edge of its small bed, and its crown hides the north part of the soil. The handoff trees-moved gives the reason, so this is no finding.
- A narrow rim of the same soil along both cracks keeps the colour of laid floor (handoff crack-rims). The ticket does not ask for it; an editor may see it otherwise.
- The four broken ends have stairs that lead to a closing line. A player may wonder why they end. The style guide asks for the line (E-01).
- The game draws more ruins beyond those ends. They are left out by F-04, and an editor may want them pale (F-03); see the handoff background-halls-left-out.
- Each crack opens to the sky where it meets the outer wall. Most of it shows dark rock, so the brown fill of a pit stays accepted (W-12).
- No game map exists here, so the map could only be held against the data. In this run that was done for the beds and cracks; for the rest the 3D view and heights were not opened again, and the last review's results are relied on.
''')
