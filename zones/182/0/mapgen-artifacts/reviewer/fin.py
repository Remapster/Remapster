import json,re
p='out/review-delta.json'; d=json.load(open(p))
w17=re.search(r'id="(wall-t17cc[^"]*)"',open('drawing.svg').read()).group(1)
d['summary']="The map is complete, true to the texture and heights, and easy to follow from the north walkway to the south arena. One thing misleads: the drawbridge is drawn as closed frames across the only way south of the gate. The broken ends of the two stair flights and the north walkway are too dark where they cross ledges nobody reaches."
d['new']=[
{"role":"decorator","cell":"H-10/c1","box":[1024,1195,1088,1291],"ids":["drawbridge"],"severity":"medium","category":"readability",
"title":"The drawbridge reads as a barrier across the only way south",
"text":"drawbridge lays two closed frames over the floor between the gate and the middle arena, with four full-strength lines from side to side (y 1195, 1202, 1284 and 1291). On this map closed outlines on floor are pillars and towers, so a player takes this for a grate or a shut gate, and it is the only way between the north and south halves. The 3D view and the height map show a flat, freely walked bridge deck; only its ornament makes the frames. Right is plain floor with solid edges (F-07): keep the side walls that are there and take out the lines across the way and the inner frame. If the deck should still be told apart, the two lengthwise lines at x 1048 and 1064 alone, drawn lightly, do not block the way. Also in: H-9."},
{"role":"cartographer","cell":"D-4/d1","box":[553,392,584,486],"ids":[w17,"wall-td38fc","wall-3"],"severity":"low","category":"design",
"title":"Broken ends are full dark across the unreached ledges",
"text":"The end line of the west flight ("+w17+"), of the east flight (wall-td38fc) and of the north walkway (wall-3) runs on at full strength over the narrow ledges outside the parapets. Nobody reaches those ledges, and their long outer edges are rightly pale (F-03), so the dark tips stick out as hooks. The ledges' ends at K-5 and G-6 are pale, as they should be. Split each end line at the parapets: full between them, a piece with data-unreached=\"1\" across each ledge. Also in: D-3, E-3, L-3, L-4, H-2, I-2."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 182/0, Walk of Echoes

Two findings: one medium (decorator, the drawbridge), one low (cartographer, dark ends across the unreached ledges). There is no game map for this map, so I judged it by the texture map, the height map and the 3D view.

## Routes

- North walkway to the north terrace, H-2, H-3, H-4: open between its parapets; the broken north end is closed, as nothing leads on. Its climb is a smooth ramp, so no stair lines.
- North terrace to the west flight, G-3, F-3, E-3, D-3: stairs, then the closed broken end. Low finding on the end line.
- North terrace to the east flight, J-3, K-3, L-3: as in the west. Same low finding.
- Conflux to Xarcabard [S] at H-4: the name stands right under it.
- North terrace to the half-round terrace, H-5, H-6, H-7: open; the barriers of the brief at H-6 and I-6 are the parapets and have their lines.
- Half-round terrace through the gate, H-8, H-9: the opening is as wide as door _520 and the passage is open.
- Gate to the middle arena, H-9, H-10: the drawbridge looks like a barrier. Raised, medium.
- Middle arena to the south arena, H-11, H-12, H-13: open; the way down is a smooth ramp.

## Checks

- reach: all its islands come from having no exit at a wall. The walked floor is one piece, which I agree with after the walk. The ledges are out of reach and pale.
- doors, labels, leaders, lint and drops are clear. decor-check lists the gate halves lying on the walls they share; the lines coincide and nothing is hidden.
- stops: the unseen walls follow the drawn rims and bridge sides. The two long drops at y 824 and y 1541 belong to the flat floor far below the map, not to its ways.
- The bush at the edge of the paving in G-5 stands there in the 3D view.

## Unsure

- The south arena lies about 6 yalms below the rest and has the same tone. That follows the tone rule for maps with little height, so I raised nothing.
- The gate building runs far past the terrace with bare paper inside. It fits the wall feet in the texture map, but no game map can confirm how much of it should show.
""")
