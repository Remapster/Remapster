# Review r0, map 267/0 Kamihr Drifts (regeneration ticket for W-05)

The map does not have the new rule yet, so it goes back to the cartographer with one medium finding. All 35 cells were looked at; the rest is in good order. F003 (the arrow to Leafallia, low) is still open.

## The new rule W-05

- At eleven cave mouths people can only drop out: F-8, G-9, H-7, H-8, I-8, H-9, I-10, G-10 (two), H-10 and H-11. Each has its red arrow and none has the ledge line across. Raised as one finding, with a place for each line.
- I measured the heights through all cave mouths but the crevasse's low way under the field (G-11), which the cartographer's handoff says was tried in the game. Of those measured, only these eleven fall about 7 to 8 yalms; the others are level or a slope. `stops.geojson` has its drops at the same eleven.
- The line over the ice in J-7 and K-7 already runs under its arrow.

## Routes

- Woh Gates (K-11) to the crystal cave (K-10), on to the field in J-10 and the ways in I-9 and J-9: open all the way.
- J-9 north by its cave to the hollow in J-8: ends at the pit, with the east field on the other side. In the texture the hollow is dark from rock to rock.
- J-10 south to the south chasm (I-11, J-11): ends at the pit; its south side is reached from the west.
- Leafallia (F-11) to the south-west field (G-11), round by F-10 and G-10 to H-10 and I-10: open. The arrow to Leafallia starts beside its road: F003, still open.
- The crevasse (G-11): in and out by its cave at H-11 only. The dashes and the closed rim say so.
- South-west field east to H-11 and I-11: open. The west arm of F-11 is a plain dead end now.
- H-9 north-west by its cave to the arm in H-9 and H-8: open both ways, no arrow.
- Outer Ra'Kaznar (F-8): the way ends at the gate; the pit parts it from the field in the east. The ways round are the caves in F-9 and F-7.
- F-7 and F-6 to G-7 by the cave: open. H-5 and H-6 to H-7 by the cave: open.
- H-7 and I-7 to the snow bank (I-6): closed at its foot, the pale piece reads as out of reach.
- H-8 and I-8 to the east field (J-8), over the ice by the red arrow to the field behind it (J-7): one way in, no way out drawn. Meant by the remark.
- The eleven one-way cave mouths, on the ways above: the arrow says down, but the mouth looks like an open way: raised.

## Not sure

- **Where the arrows' tails end up**: they start at the mouth, so only 1 or 2 px of a tail will show behind the new line. The decorator may have to move an arrow back by a px or two once the lines are drawn; the remark allows that.
- **`svgq.py reach` after the change**: the lines close one end of each cave. Every cave keeps an open end, but a one-way link may then show up as a split. I did not try it.
- **The arrows in the cave mouths** are 0.3 of their size, and some heads just touch a wall, as the ways are only 5 to 7 px wide between their lines. At zoom 1 they are small red specks, at zoom 2 they read well. I raised nothing: the remark asks for this size.
- **The field behind the ice (J-7)**: a player with only this map sees a way in and none out. The map does not say that people are carried out.
- **The hollow in J-8**: the texture shows a dark surface with an ice floe in it, and the data flags water at -22.5; the game map shows a filled shape and no water. The pit stands, but it may be a pool. An editor could settle it.

## Flagged by the tools, and fine

- Reach: two islands, both meant (the snow bank and the field behind the ice).
- Doors: _7f3 is a gate across an open way; _7f4 stands free in the crystal cave.
- Loose ends (8, in J-7, K-7 and F-8): ice faces that end in the open, and walls that end at the west gate.
- The arrow to Outer Ra'Kaznar starts 28 px south of the gate: gate and name are still read together.
- Drops: I went by the pictures of every cell and the tallest of the list, not each of the 205. The tallest lie on the ice spires.
