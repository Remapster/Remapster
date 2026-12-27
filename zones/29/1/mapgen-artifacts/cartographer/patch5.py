import json
R='./'
p=R+'scratch/build.py'; s=open(p).read()
for g in ('isl','gone'):
    a=f"[e for v in {g}.values() for e in (floor([P(v)]),wall(P(v),True))]"
    assert s.count(a)==1; s=s.replace(a,f"[wall(P(v),True,True) for v in {g}.values()]")
open(p,'w').write(s)
h=json.load(open(R+'out/handoff.json')); by={e['id']:e for e in h}
by['islands-in-the-air']['text']="The main island and the central plateau stand alone in the air and the zone data lists no exits, so the pieces that svgq.py reach reports are meant."
by['islands-in-the-air']['applies_to']={'box':[870,930,1620,1420]}
w=by['west-islands-from-game-map']
w['text']="The four western islands at about (528,785), (496,1003), (408,1168) and (444,1310) have no geometry in this folder. Their outlines are taken from the game map alone, good to a few px. Trace them again when the data is mended, or let an editor decide."
i=by['islands-without-floor-data']; i['id']='small-islands-outlines-only'; i['for']=['decorator','reviewer']
i['applies_to']={'box':[360,700,1700,1340]}
i['text']="The sixteen small islands are pale outlines without floor on purpose (F004): this map's data has no floor on them, and the zone review says people walk on them on map 29/2. An island at about (1040,750) and the high rocks at about (560-740,1090-1450) are in the data but not on the game map, and are left out."
z=by['zone-markers-in-the-air']; z['id']='markers-off-the-floor'; z['applies_to']={'box':[420,1020,1780,1340]}
z['text']="No marker of this map lies on drawn floor. The home point (672,1036) and the geomagnetic fount (428,1328) lie inside the pale outlines of two small islands, which have no floor since F004, though the brief asks for floor under both. The two markers named zone, at (655,1097) and (1764,1105), lie over empty air. Please check whether these markers belong to map 29/2 before icons are placed here."
json.dump(h,open(R+'out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"floor-5 to floor-20 are out, and wall-24 to wall-39 carry data-unreached=\"1\". The outlines keep their points; the main island, the plateau and the caves are unchanged. This map's data confirms that the islands have no floor here; the drawing of 29/2 is not in my folder, so I took that part from the finding. One thing to check: the brief lists the home point (672,1036) and the geomagnetic fount (428,1328) as points the drawn floor must hold, and both lie on these islands, so they now stand on land without floor. If players use them there, they probably belong to 29/2; if they belong here, those two islands need their floor back.","changed":[f"floor-{n}" for n in range(5,21)]+[f"wall-{n}" for n in range(24,40)]}],open(R+'out/replies.json','w'),indent=1)
r=open(R+'out/report.md').read()
def q(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
i0=r.index('# Cart'); i1=r.index('## What is drawn')
r="""# Cartographer's report, map 29/1, round r2

## This round
- F004, fixed: the sixteen small islands are now pale outlines without floor, because this map's data has none on them and the zone review places that floor on map 29/2. Nothing else in the drawing changed.

## Earlier rounds
- F001: the open cleft round the central plateau has its outer line and is marked as a pit (W-12).
- F002: the shelf in the north-east bay has one closed pale outline.

"""+r[i1:]
q("and four western islands from the game map.","and four western islands from the game map, all as pale outlines without floor.")
q("- The two markers named zone, at (655,1097) and (1764,1105), lie over empty air in the data and on the game map. No floor is drawn for them.","- The home point (672,1036) and the geomagnetic fount (428,1328) lie on two of the small islands, which now have no floor, though the brief asks for floor under both. The two markers named zone, at (655,1097) and (1764,1105), lie over empty air. Somebody should check whether all four belong to map 29/2.")
q("the separate islands are marked as meant","the main island and the plateau, which stand alone, are marked as meant")
open(R+'out/report.md','w').write(r)
