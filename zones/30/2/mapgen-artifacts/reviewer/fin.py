import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The central land is drawn as the remark asks: outlines only, all pale, with no floor and no pit fill, and it steps back behind the 16 islands. The islands are dark, closed and filled to their lines. Only the small dark dots where pale lines meet are open, for compose; they show at more joins now, as more lines are pale."
d['remarks']={"cartographer:central-land-unreached":"followed"}
d['new']=[]
d['changes']=[
 {"id":"F007","status":"fixed","why":"floor-1 to floor-5 are gone from the drawing and the finished map, wall-1 to wall-6, wall-17 and wall-18 are at half opacity, and wall-6 has no pit fill. No floor is left on the central land, and its outlines fit the traced edges and the game map."},
 {"id":"F005","status":"open","why":"compose has not changed: the dots still show at (1497, 974), (1521, 951) and (1523, 943). As wall-1 to wall-6, wall-17 and wall-18 are pale now, they show at more joins: also in G-7, G-9 (both ends of wall-18), H-9, I-9, K-10 and L-8 (wall-5 on wall-23). Still a blemish for the editors to decide on."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the remark on the central land, Riverne - Site #A01 (30/2)

All 44 cells looked at. Nothing is left for a role to fix.

- **central-land-unreached, followed; F007, fixed**: the five floors are out, the eight walls are pale, the pit fill of wall-6 is gone.
- **F005, open, low, for compose**: dark dots where see-through pale lines meet. More joins show them now, as more lines are pale.
- **New findings**: none.

## Unsure

- **F-10, a sliver of floor**: between the mound (wall-25) and the island's edge (wall-24), near (716, 1298), a strip of floor about 2 px wide is left. The heights show a rock face there, so the two lines could meet. It looks like a very narrow way, but the island is open round the other side of the mound. Not raised, as the remark says to leave the shapes of the islands as they are. An editor may decide otherwise.
- **Outlines of the central land**: this sandbox has no older drawing to compare with. That they did not move rests on the traced edges, the game map and the positions named in older findings.
- **Drops**: the tool lists 817 beside walked floor with no line. I measured 12 of the tallest: gaps and rocks in the rims of the islands, which the outlines pass over in a simple line. I did not go through the rest one by one.
- **zone-markers-without-exit**, as before: two markers name the zones 31 and 25, but the brief lists no exit.
""")
