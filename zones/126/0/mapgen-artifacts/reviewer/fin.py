import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The map is close to done: coast, plateaus, both caves, the tower, the great wall, conduits and sea stacks are where the data and the game map have them, and all three exits are open. One landmark is lost: the pit in H-7 shows floor where the game map has water. Beside that, only one word of a label stands on a grid line."
d["new"]=[
{"role":"cartographer","cell":"H-7/b4","box":[996,932,1020,956],"ids":["floor-1","ledge-t20ba0"],"severity":"medium","category":"missing",
 "title":"Floor lies over the water in the pit",
 "text":"The pit at (1008, 944) is drawn as a ring with floor inside, so it reads as a rock or a low mound. The game map fills it with the colour of the sea, and the brief's water table has a piece here: 93.7 square yalms at height 17.34, (1002, 942) to (1012, 952). The decorator's water.pit is in decor.svg with the very outline of ledge-t20ba0, but floor-1 runs over it and hides it. The brief also lists the pit's bottom as floor nobody walks; the water goes first here, as the game map shows it and nobody gets down there. Right: cut a hole into floor-1 along the ring of ledge-t20ba0, with the same points, and keep the ring as it is. The water then shows, without a change to the decor."},
{"role":"decorator","cell":"E-6/c4","box":[612,804,704,836],"ids":["exit.zone_line:z3i4"],"severity":"low","category":"readability",
 "title":"The word Lower stands on the grid line",
 "text":"In the label Lower Delkfutt's Tower the feet of the word Lower lie on the grid line y 832: the letters end at about y 831.5, the line runs from 831 to 833. The gap between the first and the second line of text goes from about 832 to 847, so the grid line can run through the middle of it. Right: move the whole label up by about 7 px (offset y from 91 to about 84). Lower then ends at about 825 and Delkfutt's begins at about 840; the arrow above and the tower's ring stay clear, the ring by about 5 px."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 126/0 (Qufim Island)

All 59 cells looked at. Two findings: the pit's water is hidden under the floor (medium, cartographer), and the word Lower stands on a grid line (low, decorator).

## What I am unsure of

- **The pit.** The brief says two things: its water table has water in the pit, its list of floor nobody walks has the same spot as floor, and the surveyor's and cartographer's handoffs say the data has no water there. I went by the water table and the game map, as the decorator's handoff pit-water-hidden does.
- **The tower's leader** crosses both sides of the cave corridor, two lines where N-11 allows one. I left it: from the free land north of the tower no leader gets past the cave, and it reads clearly.
- **Lower Delkfutt's Tower's arrow** starts on the far side of the tower from its entrance, because the way in ends under the tower. It points in the exit's direction, so I left it.
- **The sea stacks** have lines at full strength. S-02 halves the lines of islets that only the game map has; these are in the data too, so I took them as coast (S-04). An editor may see it the other way.
- **The coast west and east** is from the game map alone, as the data has no ground there. I could compare it with nothing else.

## What the checks print, and why it is no finding

- Loose ends: the four coast ends stop where the game map's do; the ledges end open there too.
- Islands: the pit nobody gets down to, and the two feet of the great wall's buttresses, hidden under it.
- Drops: I looked at the tallest ones listed, not at all 431. Those lie at plateau rims, whose foot has its line, or under the tower and the great wall.
- Port Jeuno lies on the sea, as S-05 colours the sea to the map's edge and no land is near.
- The empty cells B-2, C-2, F-2 and G-2 hold only the game map's title banner, which P-01 leaves out.
""")
