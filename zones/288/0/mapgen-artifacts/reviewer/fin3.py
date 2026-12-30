import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map has what the ticket asks for: the 20 big trees and the great tree are tree-giant, and crystal-cluster stands at all 37 former trunks and in the three closed rings. Every way still reads open, and nothing else changed. The map is ready from my side."
d['new']=[]
d['changes']=[
{"id":"F003","status":"fixed","why":"All 21 trees are rm-tree-giant, each with its foot in its bite or, for the great tree, inside the unchanged outline. At zoom 6 the ways behind tree-15, tree-16, tree-17, tree-20, tree-21 and tree-22 go on at both sides of the crowns. No duplicate: F001 was about missing trunks and F002 about trunks closing ways, this one about the stencil of the big trees."},
{"id":"F004","status":"fixed","why":"All 37 trunks and tree-10, tree-13 and tree-14 are rm-crystal-cluster in nearly full size. The ten at narrow ways stand back on the land with floor clear past the tip, trunk-18 ends below the south pit, and trunk-29, trunk-31 and trunk-32 stand apart. No duplicate: F001 and F002 were about bare trunks being missing and too tall, and both stay settled; this one replaced their stencil."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
i=r.index('## Routes');j=r.index('## What I am unsure')
routes=r[i:j].rstrip()+"\n\nIn r1 I looked again at the ways near the new stencils, which is nearly all of them. All still read open. The crowns of tree-15 and tree-16 cover pieces of the narrow way in H-11, and tree-20 stands across the way in J-9, but floor shows on both sides of each.\n\n"
open('out/report.md','w').write("""# Review r1, Escha - Zi'Tah (288/0)

The map now has what the ticket asks for. F003 and F004 are fixed, there is no new finding, and nothing is open.

"""+routes+"""## What I am unsure of, for the editors

- **Which trunks have crystals.** The ticket does not list them. `crystal-cluster` stands at all 37 former trunks. I saw crystals in 3D at a few places only; elsewhere I went by pale spots in the texture map, and some of those may be plants.
- **The three closed rings** (1011, 1044), (851, 1324), (884, 1363) have `crystal-cluster` too, as the game map shows a trunk without a crown there.
- **Crowns over narrow ways.** They cover pieces of the way in H-11, I-10 and J-9, much as on the game map.
- **Eleven clusters stand behind their bite**, not in it, to keep narrow ways and the south pit clear.
- **Qufim Island.** The brief lists a teleport to it at (717, 1235), set by hand and with no zone line. It has no name on the map, and I raised nothing.
- **The drops.** `finish` lists 895 drops with no line beside walked floor. In r0 I looked at two of the tallest places: both are roots or gully banks inside the drawn walls. I did not check the others one by one. `stops.geojson` has no drop.
- **The pits.** Whether they hold water in the game is still not known.
""")
