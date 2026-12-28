import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='stairwell-east':
        e['text']="On purpose different from the original 220/0, by the remark west-flight: the stairwell in the cabin has no east arm on this ship. The dashed outline runs straight down at x 1076 to y 1626. The brief's table of differences does not list this. The wide flight and the west flight are right; no step lines belong east of x 1076."
h.append({"id":"stairwell-west","for":["decorator","reviewer"],"text":"On purpose, by the remark west-flight: the west arm of the stairwell is open at x 923, where people walk on to the Lower Deck, so the dashed line at y 1563 ends there. The parapet at y 1626 goes on west to the cabin's wall at x 860, dashed. floor-4 is the way past, to x 883; it lies on the cabin floor, so its end hardly shows.","applies_to":{"box":[856,1559,980,1632]}})
json.dump(h,open(p,'w'),indent=2); open(p,'a').write('\n')
open('out/report.md','w').write('''# Report: 58/0, cartographer, r0

- **west-flight**: followed.
  - The line across the west end of the stairwell at x 923 is gone, so the way to the Lower Deck is open. `wall-t2e6bb` is now two pieces; the north side of the arm is `wall-t2e6bb.1`.
  - The parapet along y 1626 goes on west to the cabin's wall, dashed. It ends on that wall at x 860.
  - The way past, `floor-4`, goes on 40 px west of the opening, to x 883.
  - The east side was already straight at x 1076, with no east arm.
- **cabin-dashed**: already followed, and still so.
- Everything else is as it was. The ticket's change, `title.json`, is not part of the drawing and was not touched.

## Checks

`svgq finish`: lint, reach and drops are OK. Doors names `_1m6`, a box of 1 x 1 yalm at the tarpaulin over the crates on the bow; nothing is drawn for it. The other seven doors it names are the same in the approved original.

## Unsure

- The parapet is 7 px thick (y 1626 to 1633) and is drawn as one line, on its north face.
- The way past lies on the cabin floor of the same colour, so its fading end hardly shows. The opening is what tells people that the way goes on.
''')
