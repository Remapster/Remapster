# Review r0 of 259/2, Rala Waterways [U], after the zone review

19 cells looked at; F001 is fixed, no new findings. My first review missed the gate bars: I took the decorator's reason for leaving them out, though the game map draws them (L-01).

decor-check lists the ten bars because each shares its long edge with the canal's end wall. That is meant: it shows as one line. `svgq.py doors` lists _770, _773, _774 and _775 because it measures the whole round gate; the walkway through each is open. The drops it lists with no line beside walked floor, those that I looked up, are crates, barrels and planks.

Unsure, for the editors:

- **Water in the north and south basins** (H-5, H-11). The game map leaves the south basin plain and does not draw the north one. The map fills both, because the data has the same canal bed there as in the east basins. S-01 says water is drawn where the game map shows it, so this is a judgement. I left it: plain, the basins would read as floor.
- **The canal is dry in the data** (bed at -5 yalm, no water surface). It is water here because the game map fills it green.
- **The west stairway** (D-6) fades out like a passage. The game map draws it as a closed box, and the data has nothing beyond it. Where it leads is not known.
- The handoff `hall-canal-square` calls the water at the hall's south-east corner a closed square. In the data and on the game map it is open to the east canal, and it is drawn so.
- **The north gate's bars** (G-5, H-5) are not on this map's game map. They are there because F001 says map 6 shows them; I cannot see map 6 from here.
