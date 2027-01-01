import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='one-way-arrow-width':
        e['text']="The one-way arrow has 0.3 of the stencil's size, the smallest L-06 allows. The corridor has 9 px of free floor and the head is 6.3 px wide, so about 1.3 px stay free on each side, not the 2 px of E-09. Its light border pales the ledge only where the shaft crosses it."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F003","reply":"fixed","text":"drop-arrow now has 0.3 of the stencil's size: width 33.6, height 12, x 1106.5, y 1093.7, rotate(-90 1119.7 1100). It still crosses the ledge at y 1100 and points north. The head runs from x 1116.8 to 1123.1, with about 1.3 px of floor free on each side; 2 px would need less than 0.3. In the preview the ledge shows on both sides of the shaft. The ledge is unchanged.","changed":["drop-arrow"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Castle Oztroja, map 151/15, round r0

No remarks from the editors. One finding, F003, which is also what the ticket asks for.

- F003: fixed. The red one-way arrow at I-9 went from 0.5 to 0.3 of its size, in the same place and direction. Its head no longer touches the walls, and the ledge shows on both sides of the shaft.
- Nothing else changed: water, shrine, stairs and the Altar Room label are as they were. The label and decor checks are clean.

Unsure:
- About 1.3 px of floor stay free on each side of the arrow, not the 2 px of E-09. L-06 allows no smaller arrow.
- The pool, from the run before: the data calls it water, but it looks nearly black in the texture, and the game map shows plain floor.
""")
