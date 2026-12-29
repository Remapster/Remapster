import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map follows the data and the game map closely: every chamber, corridor and passage is there, open and reachable, and the walls join. The canal is filled as water all round the walkways. No faults found."
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 259/2, Rala Waterways [U]

All 35 cells looked at; no findings. reach, lint, labels, leaders and decor-check are clean. The four doors that `svgq.py doors` lists (_770, _773, _774, _775) are measured by the whole round gate; the walkway through each is open. The drops with no line beside walked floor that I looked up are crates, barrels and planks.

Unsure, for the editors:

- **Water in the north and south basins** (H-5, H-11). The game map leaves the south basin plain and does not draw the north one. The map fills both, because the data has the same canal bed there as in the east basins. S-01 says water is drawn where the game map shows it, so this is a judgement. I left it: plain, the basins would read as floor.
- **The canal is dry in the data** (bed at -5 yalm, no water surface). It is water here because the game map fills it green.
- **The west stairway** (D-6) fades out like a passage. The game map draws it as a closed box, and the data has nothing beyond it. Where it leads is not known.
- The handoff `hall-canal-square` calls the water at the hall's south-east corner a closed square. In the data and on the game map it is open to the east canal, and it is drawn so.
""")
