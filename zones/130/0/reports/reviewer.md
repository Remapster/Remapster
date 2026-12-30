# Review r1 of 130/0, Ru'Aun Gardens

The 41 cells this review needs looked at. F002 to F005 are fixed. Open: F001 (medium, compose) and one new low finding for the decorator, the shrine's leader close beside a corner of the forecourt.

## The ticket

Done. The Shrine of Ru'Avitau is the only name here with a second line, "Map #1, #2". Name and number stand together in I-12, clear of walls, landmarks and other names. All other names stand clear as well.

## Routes

The islands float, so most routes end at an exit and go on by teleporter (handoff "floating").

- North tower to La'Loff Amphitheater, H-5, H-4: clear.
- North-east tower to La'Loff Amphitheater, K-7, L-7: clear.
- South-east tower to La'Loff Amphitheater, J-10, J-11: clear.
- South-west tower to La'Loff Amphitheater, F-10, F-11: clear.
- North-west tower to La'Loff Amphitheater, E-7, D-7: clear.
- North-west group, terrace to terrace and to both Ve'Lugannon Palace exits, G-5, G-6, F-6, F-7: the outer walkway is broken as in the data, the inner one goes through. The drop at 826,758 is the walkway's side over the court; stairs lead back up.
- North-east group, the same way, I-5, I-6, J-5, J-6, J-7: clear, but for the hook of F004.
- East group to both Ve'Lugannon Palace exits, K-7, K-8, J-8, J-9, K-9: clear.
- West group to both Ve'Lugannon Palace exits, E-7, E-8, F-8, E-9, F-9, F-10: clear.
- From the middle island of each group along its spoke to the shrine, G-6, I-6, F-8, J-8: the arrows point at the dome. Their one name now stands south of the ring; its leader ends in the dome (F005 fixed).
- South terrace over the great bridge to the shrine, H-11, H-10, H-9, H-8: the gates are narrow, but open. The two side exits in G-9 and I-9 are clear.
- South terrace to Ve'Lugannon Palace, G-10, G-11, I-10, I-11: two arrows, one name between them.
- Landing to Hall of the Gods, H-11, H-12: clear.
- Outer islands, F-5, J-5, L-8, E-9: no way to them is drawn, as in the game; two of them are too dark (F001).

## Unsure of

- **The shrine's name is far from the dome**, about 480 px, beside the Hall of the Gods. The leader makes clear what it names, and I found no free place nearer. An editor may want it otherwise.
- **One name for seven exits.** The map does not show which arrow leads to Map #2. In exits.json the four spokes lead to Map #1, and the three southern exits together have Map #1, #2.
- **The leader's dot lies on no floor**, which the leaders check flags. It lies in the dome, the thing it names, so I raise nothing.
- **Links.** The name now belongs to z3m4 and seven exits have no text. In labels.json all seven ways into the shrine keep their link to zone 178; whether each works in Remapster cannot be seen from this folder.
- **The broken walkway in the north-west** is drawn as the data has it; the game map draws it whole.
- **The cause of F001** is still a guess; the difference is measured.

## Tools

The drops were not run again: of the walls only wall-130 changed.

- `svgq.py finish` ran no drops check: it stops with a TopologyException near 1083,632. In r0 I ran it with `mapgen-artifacts/drops.py`, which repairs invalid shapes first, and read the 28 tallest lines of 310. I looked closely at three spots: 754,791 (16 yalm) and 731,1095 (12 yalm) are places where the height picture cuts through a deck to the way under it, and the one in F-6 has stairs beside it. The rest of the list I did not look at one by one.
- lint's 78 loose ends: those in the pictures are ledges that end at stairs or ramps, short covered lines, or pale lines that end at the dome.
- doors: _3m2 to _3mb are pincerstones in open courts, _3m0 is the open way into the shrine, _3mc and _3mm are 1 yalm boxes away from any way.
- reach: nothing but the 37 places that handoffs call meant.
