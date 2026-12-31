import json
p="out/handoff.json"; h=json.load(open(p))
h[0]["meant"]=True
json.dump(h,open(p,"w"),indent=1)
open("out/report.md","w").write("""# Report, 292/103, round r0

No remarks and no findings were open. There is no game map to compare with.

- **Rim** (`wall-1`): one closed natural line, drawn by hand, as nothing could be traced: the clearing ends at an unseen wall on a gentle grass slope. It follows the surveyor's corners and, between them, the edge of the reached floor. The data has no exit, so there is no opening.
- **Notches left out**: walkable.geojson has notches along the edges. In the heights I measured across several of them the ground runs on, with only leaves over it, so the rim passes outside them.
- **Floor** (`floor-1`): natural ground, exactly inside the rim.
- **Rock** (`ledge-1`, 562-610, 559-609): a ledge along its south and east faces, open on the north and west, where the top meets the ground.
- **Ground outside the rim**: left out, though the brief lists parts of it as floor nobody walks. It is the same slope going on behind the unseen wall, and an arena shows nothing beyond its rim (T-06).
- **Drops with no line**: the ones the check still lists lie in patches of leaves in the pictures. I drew none of them.

Unsure of:
- The rim is good to about 8 px at the surveyor's corners; between them it is my reading.
- Whether people really get onto the rock. The data says so.
- Whether another arena of this zone has the same shape (T-07). This folder does not show the others.
""")
