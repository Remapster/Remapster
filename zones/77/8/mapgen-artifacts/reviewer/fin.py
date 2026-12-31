import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and easy to read: every hall, corridor and doorway is there, all corners join, and each way people walk is open. The lower hall is pale and closed off by its edge line, and the dais reads as a raised ring round a pit. Only two blemishes are left: two corner columns of the great hall are missing, and the foot of the dais ring has no shadow."
d['new']=[
{"role":"decorator","cell":"G-6/d3","box":[914,788,932,806],"ids":["column-hall-1","column-hall-2"],"severity":"low","category":"missing","title":"Two corner columns of the great hall are missing",
"text":"Six round columns stand along the walls of the great hall (column-hall-1 to column-hall-6), but the two in its east corners are not drawn: at about (923, 797) and (923, 1250). The texture shows the same round shaft on a round base there as at (923, 896), and the height map has a post standing up from the floor at both spots. Right would be one circle at each spot, like column-hall-2, clear of the corner of the wall. Also in: G-10."},
{"role":"compose","cell":"E-9/b1","box":[540,942,692,1106],"ids":["wall-te1dda"],"severity":"low","category":"design","title":"No shadow at the foot of the dais ring",
"text":"The ring of the dais stands about 6 yalms above the lower hall, and wall-te1dda is the line of that drop, but the lower floor round it has no soft shadow. The edge of the great hall beside it, 4.5 yalms high, has one. H-06 asks for a shadow at the foot of every drop. Right would be the same soft shadow on the lower hall's floor all round the ring. If the ring counts as a landmark without a shadow, this can be accepted. Also in: D-8, D-9, E-7, E-8."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 77/8, Nyzul Isle

47 of 47 cells looked at. Two findings, both low.

## Routes

The map has no exit and no passage, so the walk starts on its largest floor.

- Great hall to the deck over the pit (G-8, F-8, E-8): open, no line across; the deck is closed at its end. An unseen wall stops people there both ways. Nothing raised.
- Great hall to the lower hall (F-7, F-9 to E-7, E-9): reads as closed. The edge has its full line and a shadow, the walls beyond are pale. The data has an unseen wall along most of the edge. Nothing raised.
- Great hall to the east hall by the west and middle corridors (G-8, H-8, I-8, J-8, K-8): both doorways open, stairs readable. The 3D view shows steps. Nothing raised.
- East hall to the north hall (K-7, L-7, L-6, K-6, J-6, I-6): both doorways open. The bay at the west end is a shut double door in 3D, so its line is right.
- East hall to the south hall (K-9, L-9, L-10, K-10, J-10, I-10): the same, mirrored.

## What the tools flagged

- Door _k5w, wall through: its box is wider than the frame; the 26 px way is open.
- Door _k5x, no line: it lies in the floor and needs none.
- Reach, two islands: both meant. No exit is in the data, and the lower hall is out of reach.
- Drops: the 4 yalm one lies inside the pit. The rest on this map are about 1 yalm: bases of columns, platforms and piers.
- The traced bays: looked at in 3D in the north hall's north wall and the east hall's east wall, solid wall behind a half column. The others were judged by their likeness.

## Unsure

- Whether people can get down to the lower hall in the game. If so, its walls and columns need full strength and the edge a red arrow.
- Whether the shut doors in the west walls of the north and south halls ever open.
- Tone: the great hall lies about 4 yalms above the halls in the east, and 4.5 above the lower hall, in the same tone. H-01 lets a map with little height hardly change colour, so it is not raised. An editor may want the levels to differ.
- Whether the dais ring should have a shadow, or counts as a landmark without one.
- There is no game map, so no landmark could be compared with one.
""")
