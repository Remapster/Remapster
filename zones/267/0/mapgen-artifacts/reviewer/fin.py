import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is complete and reads well: the three new remarks are drawn as asked, and both old findings are fixed. The snow bank is closed at both feet, the cave in the west is gone, and eleven small red arrows mark the cave mouths people can only drop out of. One blemish is left: the arrow to Leafallia starts beside its road, which is longer now, and not at its end."
d['remarks']={"cartographer:west-cave-closed":"followed","cartographer:snow-bank-closed":"followed","decorator:cave-drops-one-way":"followed"}
d['coverage']['F-8']+="; it stands off the gate because the ranges fill the west, and gate and name are still read together"
d['coverage']['F-11']+="; the exit arrow now starts beside that way, a low finding"
d['new']=[{"role":"decorator","cell":"F-11/a4","box":[683,1444,746,1485],"ids":["exit.leafallia"],"severity":"low","category":"design",
"title":"The arrow to Leafallia starts beside its road, not at its end",
"text":"The covered way past z7f2 now runs on to x 733 and fades there, at about y 1445 to 1452. The arrow still starts at (742, 1462), about 9 px east of that end and 10 px south of the way, so it leaves from the side of the road (E-05). The arrow to Woh Gates starts just past the end of its road. Right: move the anchor so that the arrow starts just west of the open end, near (725, 1452), in the same direction, and move the name with it as far as it needs, so that the tip lies on no text."}]
d['changes']=[
{"id":"F001","status":"fixed","why":"ice.4 stands at the tallest spire, clear of wall-65, the red arrow and the other crystals; what still shows of wall-66 and wall-68 now reads as the faces of the ice beside it, and there is no room for one more crystal"},
{"id":"F002","status":"fixed","why":"floor-36 runs on to x 733 without a seam, both dashed sides go on along it and fade out at the open end"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 267/0 Kamihr Drifts (regeneration ticket)

The map is in good order. All 35 cells were looked at. The three new remarks are followed, F001 and F002 are fixed, and there is one new low finding. Nothing sends the map back.

## The new remarks

- **west-cave-closed**: wall-69 closes the west arm in F-11; the dashed cave behind it is gone, the covered way to Leafallia is still there.
- **snow-bank-closed**: wall-70 and wall-71 close both feet of the bank, the piece between them is paler, and there is no arrow.
- **cave-drops-one-way**: all eleven arrows are there, each at its mouth and in the right direction. These are also the only cave mouths where `stops.geojson` has a drop.

## Routes

- Woh Gates (K-11) to the crystal cave (K-10), on to the field in J-10 and the ways in I-9 and J-9: open all the way.
- J-9 north by its cave to the hollow in J-8: ends at the pit, with the east field on the other side. In the texture the hollow is dark from rock to rock.
- J-10 south to the south chasm (I-11, J-11): ends at the pit; its south side is reached from the west.
- Leafallia (F-11) to the south-west field (G-11), round by F-10 and G-10 to H-10 and I-10: open. The arrow to Leafallia starts beside its road: raised.
- The crevasse (G-11): in and out by its cave at H-11 only. The dashes and the closed rim say so.
- South-west field east to H-11 and I-11: open. The west arm of F-11 is a plain dead end now.
- H-9 north-west by its cave to the arm in H-9 and H-8: open both ways, no arrow.
- Outer Ra'Kaznar (F-8): the way ends at the gate; the pit parts it from the field in the east. The ways round are the caves in F-9 and F-7.
- F-7 and F-6 to G-7 by the cave: open. H-5 and H-6 to H-7 by the cave: open.
- H-7 and I-7 to the snow bank (I-6): closed at its foot, the pale piece reads as out of reach.
- H-8 and I-8 to the east field (J-8), over the ice by the red arrow to the field behind it (J-7): one way in, no way out drawn. Meant by the remark.

## Not sure

- **The arrows in the cave mouths** are 0.3 of their size, and some heads just touch a wall, as the ways are only 5 to 7 px wide between their lines. At zoom 1 they are small red specks, at zoom 2 they read well. I raised nothing: the remark asks for this size.
- **The field behind the ice (J-7)**: a player with only this map sees a way in and none out. The map does not say that people are carried out.
- **The hollow in J-8**: the texture shows a dark surface with an ice floe in it, and the data flags water at -22.5; the game map shows a filled shape and no water. The pit stands, but it may be a pool. An editor could settle it.

## Flagged by the tools, and fine

- Reach: two islands, both meant (the snow bank and the field behind the ice).
- Doors: _7f3 is a gate across an open way; _7f4 stands free in the crystal cave.
- Loose ends (8, in J-7, K-7 and F-8): ice faces that end in the open, and walls that end at the west gate.
- The arrow to Outer Ra'Kaznar starts 28 px south of the gate: gate and name are still read together.
- Drops: I went by the pictures of every cell and the tallest of the list, not each of the 205. The tallest lie on the ice spires.
""")
