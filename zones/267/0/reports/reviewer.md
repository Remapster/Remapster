# Review r1, map 267/0 Kamihr Drifts (regeneration ticket for W-05)

The map has the new rule now. F004 is fixed, F003 is accepted, and there is no new finding: nothing sends the map back. All 35 cells were looked at in r0, and the 29 that changed or lie next to a change again in r1.

## The new rule W-05

- At the eleven cave mouths people can only drop out of (F-8, G-9, H-7, H-8, I-8, H-9, I-10, G-10 twice, H-10, H-11) a ledge line, wall-72 to wall-82, runs from side wall to side wall under the red arrow. I looked at each at zoom 9.
- In r0 I measured the heights through all cave mouths but the crevasse's low way under the field (G-11). Only these eleven fall about 7 to 8 yalms, and `stops.geojson` has its drops at the same eleven. The others stay open.
- The line over the ice in J-7 and K-7 runs under its arrow too.

## For an editor

- **The arrow to Leafallia (F003)** starts about 10 px beside the end of its road. The label is marked as placed by hand, so no role may move it. The decorator worked out values that would put it right, not tried in a preview: anchor (731, 1450), label offset (-67, 56), the arrow unchanged.

## Routes

- Woh Gates (K-11) to the crystal cave (K-10), on to the field in J-10 and the ways in I-9 and J-9: open all the way.
- J-9 north by its cave to the hollow in J-8: ends at the pit, with the east field on the other side. In the texture the hollow is dark from rock to rock.
- J-10 south to the south chasm (I-11, J-11): ends at the pit; its south side is reached from the west.
- Leafallia (F-11) to the south-west field (G-11), round by F-10 and G-10 to H-10 and I-10: open. In by the drop at G-10 (857, 1228), out by the drop at G-10 (870, 1323). The arrow to Leafallia starts beside its road: see above.
- The crevasse (G-11): in and out by its cave at H-11 only. The dashes and the closed rim say so.
- South-west field east to H-11 and I-11: open. The west arm of F-11 is a plain dead end now.
- H-9 north-west by its cave to the arm in H-9 and H-8: open both ways, no arrow.
- Outer Ra'Kaznar (F-8): the way ends at the gate; the pit parts it from the field in the east. The ways round are the caves in F-9 and F-7.
- F-7 and F-6 to G-7 by the cave: open. H-5 and H-6 to H-7 by the cave: open.
- H-7 and I-7 to the snow bank (I-6): closed at its foot, the pale piece reads as out of reach.
- H-8 and I-8 to the east field (J-8), over the ice by the red arrow to the field behind it (J-7): one way in, no way out drawn. Meant by the remark.
- The eleven one-way cave mouths, on the ways above: line and arrow together now read as a drop, one way only.

## Not sure

- **The arrows' tails** show only 1 to 3 px behind the new lines. At zoom 1 line and arrow run together into a small dark spot; from zoom 2 on they are clear.
- **The arrows in the cave mouths** are 0.3 of their size, and some heads just touch a wall, as the ways are only 5 to 7 px wide between their lines. At zoom 1 they are small red specks, at zoom 2 they read well. I raised nothing: the remark asks for this size.
- **The field behind the ice (J-7)**: a player with only this map sees a way in and none out. The map does not say that people are carried out.
- **The hollow in J-8**: the texture shows a dark surface with an ice floe in it, and the data flags water at -22.5; the game map shows a filled shape and no water. The pit stands, but it may be a pool. An editor could settle it.

## Flagged by the tools, and fine

- Reach: five places, all meant. The snow bank and the field behind the ice are as before. The tool does not count one-way drops, so it now also calls these three cut off; I followed the drops in their direction, and each has a way in and a way out:
  - the north fields (H-7, I-7): in at H-7, out at I-8;
  - the field at the west gate (F-8): in at F-8, out at G-9;
  - the south-west fields with the way to Leafallia: in and out at the two mouths in G-10.
- Doors: _7f3 is a gate across an open way; _7f4 stands free in the crystal cave.
- Loose ends (8, in J-7, K-7 and F-8): ice faces that end in the open, and walls that end at the west gate.
- The arrow to Outer Ra'Kaznar starts 28 px south of the gate: gate and name are still read together.
- Drops: I went by the pictures of every cell and the tallest of the list, not each of the 205. The tallest lie on the ice spires.
