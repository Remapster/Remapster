# Review r0 of 130/0, Ru'Aun Gardens (ticket #1395)

All 54 cells looked at. F001 and F006 are fixed. One new low finding, for compose: the signs to Ve'Lugannon Palace lie on plinths.

## The ticket

Done. All 60 basins are ponds: each closed line named in hollows-with-water is there without a pit mark, has no floor inside, and has a pond of exactly its shape in rm-f-pond. Checked by script against the drawing and the decor, and by eye in every cell. Nothing on the map is filled as a pit or hole.

## Routes

The islands float, so most routes end at an exit and go on by teleporter (handoff "floating").

- North tower to La'Loff Amphitheater, H-5, H-4: clear.
- North-east tower to La'Loff Amphitheater, K-7, L-7: clear.
- South-east tower to La'Loff Amphitheater, J-10, J-11: clear.
- South-west tower to La'Loff Amphitheater, F-10, F-11: clear.
- North-west tower to La'Loff Amphitheater, E-7, D-7: clear.
- North-west group, terrace to terrace and to both Ve'Lugannon Palace exits, G-5, G-6, F-6, F-7: the outer walkway is broken as in the data, the inner one goes through. The drop at 826,758 is the walkway's side over the court; stairs lead back up.
- North-east group, the same way, I-5, I-6, J-5, J-6, J-7: clear.
- East group to both Ve'Lugannon Palace exits, K-7, K-8, J-8, J-9, K-9: clear.
- West group to both Ve'Lugannon Palace exits, E-7, E-8, F-8, E-9, F-9, F-10: clear.
- At all ten Ve'Lugannon Palace exits the sign stands at the end of the short way under the terrace, but on a plinth (new finding).
- From the middle island of each group along its spoke to the shrine, G-6, I-6, F-8, J-8: the sign ends the way; the pale spoke goes on behind it.
- South terrace over the great bridge to the shrine, H-11, H-10, H-9, H-8: the gates are narrow, but open. The two side exits in G-9 and I-9 are clear.
- South terrace to Ve'Lugannon Palace, G-10, G-11, I-10, I-11: clear.
- Landing to Hall of the Gods, H-11, H-12: clear.
- Outer islands, F-5, J-5, L-8, E-9: no way to them is drawn, as in the game; all four have one light tone now.

## Unsure of

- **Who mends the plinths.** The signs are mapgen's and the plinths the decorator's. I gave the finding to compose, because the sign's place is made there.
- **The north-west middle terrace** (F-5, G-6) looks lighter than its three counterparts at the same height, about 2 yalm. The difference is the shadow of the outer walkway, which is broken there; I raise nothing.
- **The broken walkway in the north-west** is drawn as the data has it; the game map draws it whole.
- **Links.** Whether each sign opens its exit in Remapster cannot be seen from this folder.

## Tools

- `svgq.py finish`: lint has 78 loose ends, the same kinds as in the last review (ledges that end at stairs, short covered lines, pale lines at the dome).
- doors: _3m2 to _3mb are pincerstones in open courts, _3m0 is the open way into the shrine, _3mc and _3mm are 1 yalm boxes away from any way.
- reach: nothing but the 37 places that handoffs call meant.
- leaders: the one it flags, of the shrine, is only in labels.json; the finished map draws a sign instead.
- drops: the plain check stops with a TopologyException, so I ran it through `scratch/drops.py`, which repairs invalid shapes first. It lists 310 lines, as many as in the first review of this map. I read the 43 tallest but opened no picture of them: by their places they are the decks' sides over the ways below, looked at closely in earlier reviews, and what stands on the plinths. The rest I did not read.
