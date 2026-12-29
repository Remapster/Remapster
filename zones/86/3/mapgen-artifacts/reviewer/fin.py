import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="A small cave with four tunnels, true to the data and close to the game map, in simple natural lines. All four ways to the other maps are open and fade out; no wall crosses a way and the outline has no gap. No findings."
d['coverage'].update({
"H-9":"the west wall runs on through the gap of the traced lines and joins at (1038, 1160); the tunnel to 86/7 is open and fades; low steps of at most 1.2 yalm rightly have no line",
"I-9":"the passage to 86/4 (door _2eg) is open at its full width and fades out to the east"})
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, review r0 of map 86/3

No findings.

Unsure of, for the editors:

- **The four tunnel ends.** They are drawn open, as the brief lists them as passages and E-01 asks. In the 3D view a rock face stands across each of the four, and the game map draws all four ends closed and rounded. Seen from above, the caves of the zone join at all four. I take the rock for doors seen shut, as the surveyor and the cartographer do, but the data does not prove that each one opens.

Judged and left as they are:

- `drops` lists 11 spots with no line, the tallest 1.2 yalm, and 1 more beside a drawn line. They are short pieces of low rock steps along the walls; the game map draws none.
- The boulder at about (1055, 1054), which the brief counts as level 1, is not on the game map. The surveyor and the cartographer found that it is no bridge; it is rightly left out.
- The two holes high in the west wall are closed, and the rock at (1044, 1002) is passed straight, as on the game map.
- The map has no labels or landmarks: the game map has none, and a passage gets no label (E-04).
""")
