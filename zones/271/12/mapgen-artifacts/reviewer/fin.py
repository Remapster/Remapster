import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The three caves, their tunnels, the seven passages and the two one-way drops are all there, open where people walk, and follow the data. It reads like the game map, with the drops it leaves out. One blemish: two of the ways past flare out instead of fading as a tunnel."
d['new']=[{"role":"cartographer","cell":"F-7/d2","box":[779,815,904,928],"ids":["floor-102","floor-103"],"severity":"low","category":"design",
"title":"Two ways past flare into a pale patch",
"text":"Past the passages to 271/11 (floor-102) and 271/7 (floor-103) the tunnel turns west and gets wider; that is its true shape. But the floor stops on a slant across the wide part: the outer wall fades out just at the bend, near (831, 889) and (895, 825), while the inner wall runs on west to about (790, 917) and (853, 853). So each reads as a mouth into open land, not as a tunnel going on (E-02: the sides are the walls going on, and both fade at the open end). Right would be an open end straight across the way with both walls about equally long, as on floor-101 and floor-104: for instance end floor-102 on a line from (803, 883) to (803, 917), and floor-103 on one from (867, 819) to (867, 853). At least 32 px of way past stay. The bends themselves are fine. Also in: G-6, G-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 271/12 (Cirdas Caverns [U])

All 20 cells looked at. One finding, low: the ways past floor-102 and floor-103 flare out.

## The handoffs, judged

- ways-past-hook (decorator): the bends past the four northern passages are true, seen from above with `mg view --of zone`. The game map ends before them, but E-02 asks for at least 32 px, and that reaches the bend. I let them stand and raise only the slanted ends of two.
- two-drops, west-pocket-island: the height map shows both drops of 10 yalms, wall to wall, at ledge-101 and ledge-102. The island `reach` lists is meant.
- slopes-not-stairs: the ramps near (1080, 910) and (1143, 1230) have no steps in 3D. The one near (835, 945) I judged by the texture only.
- inner-doors-open: no wall crosses the tunnel at _pih; what `doors` says of _pio and _pip is no fault.
- nothing-to-name: the game map shows no name and no landmark.

## Unsure

- Whether the editors want the ways past to end before the bends, as the game map does. They would then be shorter than 32 px.
- The floors at -10, -20 and -30 yalms have nearly the same tone. That follows H-01 for a map with little height; the two drops read by their line, shadow and red arrow.
- `drops` lists 29 spots without a line. I checked the tallest and those that stand on open floor in the height map; I did not look at each of the small ones along the walls.
""")
