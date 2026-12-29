import json
c=[(730,924,763,954),(778,922,805,955),(730,1030,763,1061),(778,1029,805,1063),(858,1048,890,1082),(966,1048,997,1082),(856,1094,891,1124),(921,1158,956,1189),(1092,1158,1127,1189),(1098,1113,1126,1147),(1179,985,1206,1019),(1221,986,1254,1018),(1179,1093,1206,1127),(1221,1092,1254,1125)]
h=[{"id":f"corner-hollow-{i+1}","for":["reviewer","decorator"],"meant":True,"text":"A terrace at about 1.6 yalms in the corner of an arena, between two ledges: people drop in from the ledge walk at 5 to 6 yalms and drop out to the arena floor at -3. Both lines are real drops, so nothing leads in on foot.","applies_to":{"box":list(b)}} for i,b in enumerate(c)]
h+=[
{"id":"footbridges-as-ledge","for":["reviewer","decorator"],"text":"The 28 footbridges (4 to 5 px wide) are not drawn as bridges: the ledge line runs along their inner edge, so the ledge walk reads as one way round each arena. The small end of the hollow behind and under each bridge (about 6 by 4 px) is left out, as two bridge edges and the wall would run into one another there. svgq drops lists these spots as 'a line just off'.","applies_to":{"box":[712,911,1273,1208]}},
{"id":"small-steps-left-out","for":["reviewer"],"text":"Three low humps against the ledges, 6 px deep, have no line of their own: at 797,1008, 973,1180 and 1040,1180. Neither have the rock steps at the backs of the caves at 1190,940, 1242,858 and 1128,998, nor the tree trunk bases in the arenas.","applies_to":{"box":[790,850,1260,1186]}},
{"id":"platform-ramp","for":["reviewer","decorator"],"text":"The wooden platform stands 4.7 yalms up and is reached by its ramp from the ledge south-west of it; people walk under it. It is floor-L1, laid planks. The game map does not draw it. The brief's level 2 piece P60 is the same planks and is not drawn again. The two short faint lines across the ramp are the ledge and the edge of a mound below.","applies_to":{"box":[926,1088,959,1121]}},
{"id":"passages-open","for":["reviewer","decorator"],"text":"The game map closes the ways at 928,898 (to 66/3) and 1281,864 (to 66/4). Both are drawn open, with a short way past them, because the brief lists passages there. In 3D each ends at a wooden gate. The brief lists 66/4 twice (door and stairs), but it is one way.","applies_to":{"box":[916,855,1320,900]}}]
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Cartographer's report, 66/1 Mamool Ja Training Grounds, r0

There was no feedback and there were no findings.

## Drawn

- Outer walls of the three arenas, the caves and the tunnels, on the game map's outline and the data's shapes. All ground is grass, so walls and ledges are natural lines. Only the plank platform is laid floor.
- In each arena, the ledge walk along the walls with its ramp down to the middle, and the terraces in the corners. The game map draws none of these. The arenas are one shape turned, moved and mirrored, so their ledges are one drawing repeated.
- The platform and its ramp in the middle arena, on level 1.
- Two mounds in the middle arena (drops of about 1.7 yalms) and two ledges beside the slopes in the north-west caves.
- Passages to 66/3 (north) and 66/4 (east), open, with a short way past each. All five doors are open.

## Left out on purpose

- The 28 footbridges as shapes of their own: the ledge line runs along their inner edge. The corner of the hollow behind each is left out with them.
- Three humps, 6 px deep, against the ledges, and the rock steps at the backs of three caves.
- Hilltops, tree trunks and the water tank: not floor.

## Checks

- `reach` lists the 14 corner terraces as islands. They are meant: people drop in and drop out.
- The loose ends in `lint` are ledges that run out beside a ramp or a slope.

## Unsure

- Whether the editors want the footbridges shown. At this scale both edges would run into the wall and the ledge.
- Whether the corner terraces make the arenas too busy beside the game map, which draws only the outer wall.
- The passages are open here and closed on the game map.
""")
