import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map reads well: both exits, the door and every cave can be reached, and the shore, ledges and free rocks agree with the heights. Only a blemish is left: three rocks in the sea that nobody reaches have dark lines, where the unreached shores and rocks beside them are pale."
d["new"]=[{"role":"cartographer","cell":"J-9/c1","box":[1270,1102,1292,1125],"ids":["wall-16","wall-17","wall-18"],"severity":"low","category":"design",
"title":"Three rocks in the sea are dark, not pale",
"text":"The rocks wall-18 at (1281, 1113), wall-16 at (1341, 987) and wall-17 at (1422, 972) stand in open water and nobody reaches them, but their lines have full strength. wall-18 stands right beside the far shore and its rocks wall-28 and wall-29, which are pale, so it looks like a thing people can get to. By F-03 and S-02 the lines of such rocks have half their opacity. Right: data-unreached=\"1\" on wall-16, wall-17 and wall-18; shape and paper inside stay as they are. Also in: J-8, K-8, K-7."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write('''# Review r0 of 57/0, Talacca Cove

One finding, low: three rocks in the sea (wall-16, wall-17, wall-18) should be pale.

## Routes

- Caedarva Mire to Arrapago Reef: G-10, H-10, H-9, I-8, H-7, H-6, I-6, J-6. Open all the way; both ends fade out with arrow and name.
- Caedarva Mire to the west side cave: G-10, G-9, F-9, F-8, F-7, E-7, E-6. Open. The ledges on the way can be walked round.
- West side cave to the end of the north-west tunnel: E-6 (door _1l0, open), E-5, F-5. Ends closed at rock; the data has no exit there.
- Cove to the north side cave: H-6, G-6, G-5, H-5. Open; a dead end that shows itself as a cave.
- Cove to the east arm: H-7, I-7, J-7. Open; ends at the headland.
- Cove to the south shore of the inlet: I-8, J-8. Open; the low shelf behind ledge-10 is entered from the south, past the free rock.
- Doubt cleared up: the short lines on open floor (ledge-4 to ledge-9 and the traced ones). I measured across the 13 inside the cove at five points each: they drop about 1 to 2.5 yalm, nearly everywhere steeper than 45 degrees, and floor goes round their ends. No red arrow is needed.
- Doubt cleared up: the pool and the inlet do not join; the ground between them is solid and 4 to 6 yalm high.

## Unsure

- There is no game map, so landmarks and names could not be compared with one.
- The coast north of (1358, 867) and south of (1149, 1333) is the decorator's own line, up to the edge of the map. The data has no shore there. I left it, because the sea needs an edge; an editor may want it otherwise.
- The pool has the colour of the sea, not of a pond. It lies at the sea's height, so I took it as right.
- A few planks in the inlet near (1268, 980) are not drawn, while those in the pool are. I did not raise it.
''')
