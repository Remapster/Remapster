import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map follows the game map and the data: every way is open, walls join, the exit and both passages are clear. What the ticket asks for is not done: the one-way arrow in the ring's east corridor still has 0.5 of its size, touches both walls and hides the middle of the ledge. The walls beside it are no longer washed out."
d["coverage"].update({
 "I-10":"ring corner and the low east corridor with its stairs, walls unbroken; clean",
 "J-10":"the passage to 151/5 is open and fades out; clean",
 "I-11":"two flights round the bend, corners join; clean",
 "J-11":"stairs up to the passage, corners join; clean"})
d["new"]=[{"role":"decorator","cell":"I-9/a1","box":[1113,1082,1127,1109],"ids":["drop-arrow"],
 "severity":"medium","category":"readability",
 "title":"the one-way arrow touches both walls of the corridor and hides the ledge",
 "text":"drop-arrow has 0.5 of the stencil's size (width 56, height 20). Its head is 10.5 px wide, from about x 1114.7 to 1125.2, but the corridor's free floor is only 9 px, from 1115.5 to 1124.5 between the wall lines at x 1114 and 1126. So both wings lie on the walls, and the shaft with its light border covers the middle of ledge-t4cca5 at y 1100, of which only two stubs show. E-09 asks for floor free on both sides, about 2 px. Right: the smallest size L-06 allows, 0.3, in the same place and direction (across the ledge, pointing north). With X, Y = 1119.7, 1100 the formula of L-06 gives width 33.6, height 12, x 1106.5, y 1093.7, transform rotate(-90 1119.7 1100). The head is then 6.3 px wide with about 1.3 px free on each side; the full 2 px would need less than 0.3, so this is enough. The ledge stays as it is. Also in: I-8 (the tip)."}]
d["changes"]=[{"id":"F002","status":"fixed","why":"Both corridor walls now have their full dark colour beside the arrow. The border lightens only the ledge where the arrow crosses it, as E-09 wants. That the arrow is too large for the corridor is a fault of its own, for the decorator, and is raised as a new finding."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 151/15 (ticket #1815)

The map does not have what the ticket asks for yet. The one-way arrow in the east corridor of the ring (I-9) still has 0.5 of its size: its head touches both walls and it hides the middle of the ledge. New finding for the decorator, medium: 0.3 of the size, same place and direction. F002 (the arrow's border washed out the walls) is fixed. Nothing else to raise in the 17 cells.

## Routes

- Passage to 151/6 to the ring: G-6, G-5, H-5, H-6, H-7, H-8. Clear; the stairs read as stairs.
- Ring, north side to the Altar Room by the west: H-8, G-8, G-9, H-9, H-10, G-10. Clear; the name and arrow stand at the road's end.
- Ring, south side to the north side by the east corridor: H-10, I-10, I-9, I-8. One way, north only. Raised: the arrow is too large for the corridor.
- Ring to the big hall and the shrine: G-9, G-8, H-8, H-9. Clear; the shrine room is a dead end with its statue.
- Passage to 151/5 up the low east corridor: J-10, J-11, I-11, I-10, I-9, I-8. It ends under the trapdoor room, with no sign why; the rules leave such signs out (R-07).

## Unsure of

- **Size of the arrow**: at 0.3, the smallest allowed, about 1.3 px stay free on each side, not the 2 px of E-09. The corridor has 9 px of free floor, so 2 px cannot be had within the rule.
- **Trapdoor room (I-8)**: how people get in is not clear from the data. If nobody can, F-03 would give its walls half their opacity. Not raised, as in the last review.
- **Pool in the big hall**: a pond by the brief and the texture; the game map shows plain floor there.
""")
