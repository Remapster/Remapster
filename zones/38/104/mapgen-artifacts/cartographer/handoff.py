import json
A={'north-west':(681,404,920,717),'north-east':(1065,500,1368,781),'west':(701,852,900,1224),'east':(1021,852,1304,1224),'south':(836,1300,1112,1646)}
H=[]
def add(i,f,t,b,**k): H.append(dict(id=i,**{'for':f},text=t,applies_to={'box':list(b)},**k))
add('markers-off-floor',['surveyor','decorator','reviewer','editor'],"The five hand-set markers lie off the floor. They were placed at 2 px per yalm, while this map has 1.6: divided back, each falls within about 4 px of the middle of one of the five pavilions. Memory receptacles: (897,302) belongs at (864,464), (1457,542) at (1312,656), (1373,864) at (1248,912), (1136,1427) at (1056,1360). The chest (816,864) belongs at (800,912). This is worked out from the numbers, not seen in the game. The floor is right as drawn: no floor was added to hold the old points.",(800,302,1457,1427))
for a,b in A.items():
    add('island-'+a,['decorator','reviewer'],"One of five separate areas. No floor joins them and the data has no exit at their tips, so the outline is closed all round (T-06). Its edge is a drop into the open.",b,meant=True)
add('way-out',['decorator','reviewer','editor'],"The one exit in the brief, to Apollyon (38/102), stands in the middle of the western area's pavilion, by the chest. It is no opening in the edge, so the outline stays closed. How people get from one area to the next is not in the data; if players are carried between them, that is for the editor to say.",(792,904,808,920))
add('hole-west',['editor','decorator','reviewer'],"Question for the editor (W-12): what does one see in this opening in the game, sky or dark? The 3D view shows bare platforms far below, with no floor data, and nothing else. Until that is known it has an outline, no fill and no mark.",(753,1005,835,1088))
add('pavilions',['decorator','reviewer'],"The same small stone ruin stands once in each area, at (864,464), (1312,656), (800,912), (1248,912) and (1056,1360): laid floor 16 px wide with four short diagonal walls, open on all four sides. Drawn alike on purpose; no rooms. The step is too low for a line.",(792,456,1320,1368))
add('ruin-south',['decorator','reviewer'],"Thin walls of a ruin, taken from the height map as the tracer missed them. Their free ends are meant: people walk between them. The gap between the two northern corners (x 954 to 973) is open, and the small square pillars are left as floor. The arch the surveyor names at about (982,1443) is a closed double door in the wall, seen from both sides in the 3D view; the brief lists no door there, so the wall runs on across it. The traced lines here follow the paving and were cut.",(925,1415,1004,1555))
add('snow-and-rocks',['decorator','reviewer'],"The small closed outlines are tall rocks people walk round. Snowy firs, bare trunks and snow mounds have no line: the drops that finish lists on the snow are fir branches and these mounds. The traced rims of the snow patches were cut, as the ground steps under half a yalm there. Trees may stand at the firs, such as (795,563), (788,571), (804,577), (1197,597), (1201,630), (1224,633).",(704,520,1264,1162))
add('west-stubs',['decorator','reviewer'],"Scattered stubs of ruin walls, each about 5 to 14 px long, stand round the hole. They are small and far apart, so they have no line (W-08).",(720,935,880,1125))
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w')) if 0 else None
open('out/report.md','w').write("""# Report, map 38/104, r0

There were no remarks and no findings.

## Drawn
- Five separate areas of natural ground, each with a closed outline from the traced lines, simplified.
- The hole in the western area, with an outline and no fill.
- Sixteen outlines round tall rocks.
- Five small pavilions, all alike, and the ruin's walls in the southern area. The surveyor's places were used for the ruin. Its long eastern wall runs on to y 1523, as in the height map.

## Left out on purpose
- 26 traced lines: the rims of snow patches and paving, and two short ones that my own ruin walls replace.
- Firs, bare trunks, snow mounds, pillars and the small wall stubs in the western area.
- Upper floor: the pieces of level 1 are tops of walls and rocks.

## Checks
- `finish` still names 8 loose ends (the ruin's free wall ends), 5 islands (the five areas) and drops with no line. The tallest drops are at firs; I did not look at each of the lower ones by itself.
- The five areas were compared with the texture and height maps. There is no game map to compare with.

## Unsure
- **Markers.** The five hand-set markers lie off the floor. They fit the pavilions if they were placed at 2 px per yalm instead of 1.6. The right places are in the handoff; somebody has to correct them.
- **The hole.** Whether one sees sky or dark in it. The editor is asked.
- **The door in the ruin**, about (982,1443). It is shut in the 3D view and the data has no door there, so the wall is drawn across it. The surveyor called it an arch.
- **Ways between the areas.** The data has none.
""")
