import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The map has the game map's shape with true walls: all eight passages and door _2em are open, the three flights into the low hall lie where the treads are, and the pond fills its hollow. One low finding: the steep side of the mound in the low hall has no ledge."
d["new"]=[{"role":"cartographer","cell":"H-8/d3","box":[1074,1026,1093,1042],"ids":["floor-1"],"severity":"low","category":"missing",
"title":"The mound in the low hall has no ledge on its steep side",
"text":"The mound at (1085, 1034) can be walked up from the north, but ends in a rock face on its south and east side: at u 1086 the ground falls from -6.7 to -10.9 yalm between v 1037 and 1042, at v 1034 from -6.5 to -10.0 between u 1088 and 1090. On the west side it is about 1.7 yalm. The handoff low-drops gives up to 2 yalm for such drops and leaves this one out because the game map has none and people walk round it; the full face is about 4 yalm, and W-05 asks for a line at every drop people cannot walk up. Right would be one simple open ledge along the rock face, about (1090, 1029), (1090, 1036), (1088, 1039), (1084, 1039), (1078, 1036), (1076, 1032), open to the north. The other short drops on boulders and along the walls need no line."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 86/9

The map is good: walls, ways, passages, stairs and pond agree with the data and the game map. One finding, low.

What I am unsure of:

- **The mound in the low hall** (1085, 1034). Its south and east face is about 4 yalm high and has no line. The game map draws nothing there and people walk round it, so I raised it as low only.
- **The tone of the low hall.** It lies about 10 yalm under the other halls but has practically the same tone; only the stairs show the climb. That is what the tone's usual heights give (one step is 15 yalm), so I raised nothing. An editor may want it darker; `mg tone` can set that.
- **Short drops.** The drops check still lists 86, up to 2 yalm each. I looked at the mound in full and at the others mainly in the height and texture pictures: they are boulders, scree along the walls and the edges of the stairs.
- **Rock holes and dry dips.** I agree with leaving out the small holes and the water in the dips, as on the game map. I judged them from the pictures and did not look into each hole in 3D.
""")
