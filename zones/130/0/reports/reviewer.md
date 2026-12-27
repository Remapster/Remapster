# Review r0 of 130/0, Ru'Aun Gardens

All 54 cells looked at. Four findings: one medium for compose (tone of the outer islands), three low (dome ribs, two plinths, one covered line).

## Unsure of

- **The shrine's one name for seven exits.** E-05 lets exits share a name within 160 px; four of these arrows are up to about 330 px from it. I took the decorator's reason: every arrow points at the dome, and the name stands right above it. An editor may prefer a second name.
- **Exits without text** (z3mc, z3mi, z3mo, z3mu, z3m2, z3m4, z3m8). Their arrows and empty texts are in map.svg under their own ids. Whether each keeps its link in Remapster cannot be seen from this folder.
- **Natural and laid floor.** Only the four outer islands and the ring are natural ground. The terraces have about as much grass, but their edges are built, so I left it.
- **The broken walkway in the north-west** is drawn as the data has it; the game map draws it whole. M-03 puts the data first for shape.
- **The cause of the tone fault** is a guess from the brief's list of reached floor. The difference itself is measured.

## Tools

- `measure.py drops` stops with a TopologyException near 1083,632, so `svgq.py finish` ran no drops check. I ran it with `scratch/drops.py`, which repairs invalid shapes first. I followed up the 6 yalm drops beside the middle islands' ramps, looking closely at the west and north-east ones: they lie under the outer walkway. I read the 60 tallest lines of the list, not all of it.
- lint's 78 loose ends: those I saw in the pictures are ledges that end at stairs or ramps, or pale lines that end at the dome.
- doors: _3m2 to _3mb are pincerstones in open courts, _3m0 is open, _3mc and _3mm are 1 yalm boxes away from any way.
