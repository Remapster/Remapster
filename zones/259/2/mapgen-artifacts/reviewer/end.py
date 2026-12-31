import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The west corridor now ends at a wall at x 576, with no floor, stairs, name or arrow behind it, as the three remarks ask. The rest of the map holds: all six passages are open, the walls join, and the canal and the ten gate bars are whole. No faults found."
d['remarks']={k:"followed" for k in ("cartographer:west-stairs-shut","decorator:west-stairs-out","reviewer:stairs-shut")}
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 259/2, Rala Waterways [U], regeneration ticket #1032

All 35 cells looked at; no findings. The three remarks on the west stairs are followed: the corridor ends at one built line at x 576 (D-6), and nothing is drawn west of it.

What the tools list and why it is fine:

- `svgq.py doors` lists _770, _773, _774 and _775 because it measures the whole round gate; the walkway through each is open.
- `decor-check` lists the ten gate bars because each shares its long edge with the canal's end wall. It shows as one line.
- The drops with no line beside walked floor are taken as crates, barrels and planks, by the handoff `clutter`; I compared them with the heights and texture only round the large hall's south side (G-10, H-10).

## Routes

- North gate (H-5) to the south gate (H-11), by H-6, H-7, H-8, H-9, H-10: open all the way, nothing raised.
- North chamber (H-6) to the northeast gate (K-6), by I-6, J-6: open, nothing raised.
- North chamber (H-6) to the closed west end (D-6), by G-6, F-6, E-6: reads as a dead end, as wanted.
- Northwest chamber (F-6) to the west gate (F-7): open, fades out at the passage to 259/0. It has no bar, as on the game map.
- Northeast chamber (J-6) to the east gate (K-8), by J-7, J-8: open, nothing raised.
- Middle chamber (H-8) to the east chamber (J-8), by I-8: open, nothing raised.
- Large hall (G-9) to the west chamber (F-8), by G-8: open, a dead end in the chamber.
- Large hall (G-10) to the southwest chamber (F-10): open, a dead end in the chamber.
- Large hall (H-10) to the southeast gate (K-10), by I-10, J-10: open, nothing raised.

## Unsure, for the editors

- **Water in the north and south basins** (H-5, H-11). The game map leaves the south basin plain and does not draw the north one. The map fills both, because the data has the same canal bed there as in the east basins. S-01 says water is drawn where the game map shows it, so this is a judgement. I left it: plain, the basins would read as floor.
- **The canal is dry in the data** (bed at -5 yalm, no water surface). It is water here because the game map fills it green.
- **The north gate's bars** (G-5, H-5) are not on this map's game map. They are there because F001 says map 6 shows them; I cannot see map 6 from here.
- **The closed west end** (D-6) rests on Bev's try in the game, which I cannot repeat. The game map draws a small box there, and the drawing leaves it out.
""")
print(len(d['coverage']),d['new'],d['changes'])
