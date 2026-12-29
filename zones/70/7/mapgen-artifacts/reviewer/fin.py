import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
h="the hole mark fits, as walkable.geojson has floor at the bottom (W-11)"
c['L-9']="wall-12 closes the north pit; "+h
c['M-9']="outer edge clean, north edge of the south pit joins it; "+h
c['K-9']="west side of the north pit closed and joined to wall-7; its niche under the rock at 1436,1118 is a dead end; "+h
c['L-10']="both pit edges run clear of the track; "+h
c['M-10']="outer edge of the south pit closed; "+h
d['summary']="The circuit reads at once and matches the game map and the data: track, tunnel, bridge, grandstand, gold building, lake and pits are all there, and no wall crosses a way. Only three small blemishes in the wall lines are left."
def f(cell,box,ids,cat,title,text): return dict(role='cartographer',cell=cell,box=box,ids=ids,severity='low',category=cat,title=title,text=text)
d['new']=[
 f('J-7/b2',[1243,876,1265,892],['wall-4','wall-1'],'correctness','wall-4 runs on past the west tunnel mouth',
   "On the north side the solid wall-4 goes on from the mouth at 1245,886 to 1261,880, along the covered way and over the start of the dashed wall-1. On the south side wall-3 stops right at the mouth, at 1249,911. The sides of a covered way are dashed from the mouth on (E-08). Right: wall-4 ends at the mouth, at 1245,886, and wall-1 starts there."),
 f('H-10/c1',[1030,1230,1044,1242],['wall-7'],'design','Small jog in wall-7 beside the gold building',
   "The west end of wall-7 goes 1055,1232 - 1038,1236 - 1037,1235 - 1037,1238 - 1025,1238. The 3 px step at 1037 shows as a kink in the line. Jogs this small are left out (W-07). Right: one plain run from 1055,1232 to the corner of the gold building at 1025,1238."),
 f('B-8/d1',[306,960,320,984],['wall-61'],'readability','wall-61 shows as a stray faint tail',
   "wall-61 is the shore south of the headland, from 318,961 to 287,1021. The water fades out there, so only a pale smear of about 20 px is left hanging under the corner at 318,961, with neither water nor land beside it. Right: take out wall-61; the headland is closed by wall-4 without it."),
]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 70/7 (Chocobo Circuit)

All 53 cells looked at. Three findings, all low, all for the cartographer. No label, leader or door is flagged.

## Unsure

- **Pits.** Marked as holes (W-11) because the data has walkable floor at the bottom, joined under the track. The pictures show no way out from the spots I looked at. If the editors want them to read as "no way on", the pit mark (W-12) is the other choice. The game map paints both green; the data has no water in them.
- **Track edges.** L-05 gives a road no outline. The decorator drew the two brown edges and the finish line because the game map does (L-01). I left them, as the track is what this map is about.
- **South-west field.** The game map leaves it open to the south; rock closes it in 3D and there is no exit, so the closed wall is right by the data.
- **Bank strips and drops.** The drops tool lists 1130 places. I followed up the tall ones by the lists and pictures, not one by one: they lie on rock faces, in the pits or on the western land that is left out.
- **lint** lists two loose ends, wall-60 at 482,595 and wall-61 at 287,1021. The first is meant, as the lake fades out there; the second is a finding.
""")
