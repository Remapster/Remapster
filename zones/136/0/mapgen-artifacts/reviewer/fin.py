import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The north-east terrace is bare paper now, as the remark asks, and every line round it stayed. All ways, ramps, towers and exits are open and at their places. One small ledge in the south-west still has floor colour although nobody gets there, and one dark knot is left in the north coast."
d['remarks']={"cartographer:north-east-terrace-no-floor":"followed: floor-6 is gone and the land is bare paper; wall-26 has its full strength, wall-50, wall-51, wall-55 and wall-56 are pale, the coast stands, and the floor round the pit and west and south of the terrace stayed"}
d['coverage']['G-10']="pit wall-2 filled, its field and the way to it closed at the sides and open along their length; the ledge north of wall-15 still has floor (new finding on floor-5)"
d['new']=[{"role":"cartographer","cell":"G-10/c2","box":[886,1252,951,1276],"ids":["floor-5"],"severity":"medium","category":"wrong",
"title":"floor-5 gives floor to a ledge nobody can reach",
"text":"The ledge between wall-38 and wall-15 has the same floor colour as the walked snow south of it, so it reads as ground people can visit. The walkable data has no floor there at all (F-04): it ends along wall-15. The brief lists the ledge at 36 to 44 yalms, about 20 above that snow, among the floor no path reaches. It is raised ground beside the walked floor that nobody gets onto, which is bare paper by F-05, and all such ground on one map looks the same; since floor-6 went it is the only one here with floor. This also answers the question in the handoff ledge-south-west-2: the remark north-east-terrace-no-floor does not name this ledge, but the rule covers it. Right is no floor-5. wall-15 keeps its full strength, wall-38 stays pale, and floor-1 south of wall-15 stays as it is."}]
d['changes']=[
{"id":"F001","status":"open","why":"the dark knot at (1465, 565) is still there, and the coast is pale on both sides of it"},
{"id":"F003","status":"fixed","why":"on plain close crops (1352, 796), (1352, 804), (1372, 855) and (1143, 764) now have one even tone through the junction"},
{"id":"F007","status":"fixed","why":"on a plain crop at zoom 16 the ring of wall-87 stands free, with a thin strip of floor to the cliff line on both sides, and its fill still shows"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Beaucedine Glacier [S] (136/0), regeneration ticket #221

The remark north-east-terrace-no-floor is followed: floor-6 is gone, and all lines round the terrace stayed. F003 and F007 are fixed. F001, the dark knot in the north coast, is still there; it is low and for compose. One new medium finding for the cartographer: `floor-5`, a small ledge in G-10 that nobody reaches, still has floor colour.

## Routes

- Xarcabard [S] to the west field: F-6, G-6, G-7, through the north gate. Clear.
- West field to the middle terraces: ramp-1 (G-7, H-7), then the way between the cliffs in H-8. Clear.
- Middle terraces to the high west field and tower 1: ramp-3 (G-9, G-8), then F-8, F-7. Clear.
- Middle terraces to the south-west field: tower 5 (G-9), F-9, F-10. It ends at a closed line at (814, 1331); the pale lines show the land going on.
- Middle terraces down to the east: ramp-4 (H-9), ramp-2 (H-8, I-8) and ramp-5 (H-9, I-9). Clear.
- East snow to the north-east pit: J-8, I-7, J-7. The bare terrace beside it no longer reads as a place to visit.
- East snow to the black fort: J-9, J-10. A front with a closed door, no way on.
- East snow to tower 6, the south-west pit and Batallia Downs [S]: I-9, I-10, H-10, G-10, then the south gate (I-11) and the tunnel (H-11, H-12). Raised floor-5 beside this route.

## What I am unsure of

- **floor-5.** The editor's remark names only floor-6. I raised floor-5 by the rule for raised ground (F-05). It is small; an editor who wants it kept can say so.
- **The cliff drops.** The decorator takes the drops in `stops.geojson` for slips of the simulated walker and draws no red arrow. I did not check the nine deep spots myself, and nobody has tried them in the game. If people can jump down there, each needs an arrow.
- **The three holes.** That people fall through is likely, not proved.
- **The campaign fort.** The markers have one at (1089, 1075), without a name in the brief. The map shows no name there, and I raised nothing.
- **The cliffs north and west of the data.** The game map draws more of them, among them a large plateau round (1250, 600). They stay out, as the data has no ground there.
""")
