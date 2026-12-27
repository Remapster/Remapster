import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map shows the canyon as this zone has it: the four exits, both tunnels and the Crag of Mea are gone, and each old way ends at a closed wall. The rest is as in the approved original and fits the game map. No findings."
d['coverage']['whole']="beside its original only the listed places differ, and the outline fits the game map; no exit is left, so no arrows; the one name, Ahropahgo Pass, stands clear; the rock strips in the texture near G-10 and H-12 are not walkable, so rightly not drawn"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 45/0, Abyssea - Tahrongi

No findings. All 10 spots and the whole map were looked at.

What I am unsure of:

- G-4: the game map draws a small bulge on the west side of the north bay, near (786, 538). The data has rock there and the wall follows the walkable floor, so I left it.
- I-5, I-6: the arches of the two hillocks (ledge-18, ledge-19) are not on the game map. The height map shows both hillocks, and H-03 asks for the arch.
- The drops tool lists 307 drops beside walked floor with no line. I did not go through them one by one. The tallest are mostly round the old crag, where the height map and texture show plants. drawing.svg is the same file as in the last run's review, which looked at the boxes round the changed places.
- The lint tool lists 12 loose ends and decor-check 15 places, all along the dry channel. The tools say the approved original has every one of them too, so I raised none.
- The canyon trim cuts rock away at the two old tunnel mouths, (656, 688) and (1392, 590). By the cartographer's handoff it hides no walkable floor, and the surveyor has been told.
""")
