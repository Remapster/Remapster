import json,re
s=open('maps/1/drawing.svg').read()
P={i:re.search(rf'id="wall-{i}"[^>]* d="([^"]*)"',s).group(1) for i in range(105,112)}
own={105:'wall-54',106:'wall-55',107:'wall-56',108:'wall-57',110:'wall-59',111:'wall-60'}
coast=" ".join(f"{n}: {P[i]}." for i,n in [(105,'north-west shore'),(106,'south-west shore'),(107,'island, north-west'),(108,'island, north-east'),(109,'east side, both shores'),(110,'south-west strait'),(111,'south-east strait')])
new=[
{"map":"44/2","role":"cartographer","cell":"I-6","box":[640,720,1370,1402],"ids":["wall-54","wall-55","wall-56","wall-57","wall-58","wall-59","wall-60","wall-69","wall-70"],"severity":"medium","category":"correctness",
"title":"The coast runs behind the cliffs, not along the shore as on 44/1",
"text":"44/1 and 44/2 are the same island: the game map is the same file, and mg view --of zone shows the same land at the same px. Yet the coast here lies about 10 to 20 px farther inland than on 44/1 and the game map, so the bay is too wide, the headland at 775-840, 1000-1050 is mostly gone and the two southern straits are boxes. The cause: the island trim has the grassy tops of the cliffs cut away, and the line follows the back of what is left. Right is the edge of the land as seen from above, as on the game map. Check with ./mg view 44 2 --at 1180,830 --yaw 0 --pitch -90 --height 90 --of zone. On 44/1 the coast has these points, and px are the same on both maps: "+coast+" The islets wall-69 and wall-70 touch the land there and are part of these lines on 44/1; keep the other islets as they are. Also in: F-6 to K-11."},
{"map":"44/2","role":"decorator","cell":"I-6","box":[584,646,1370,1402],"ids":["water.sea","water.south-strait","coast.west-channel","coast.north-mouth"],"severity":"medium","category":"correctness",
"title":"The water lies over land, up to the wrong coast",
"text":"water.sea and water.south-strait are filled up to the coast of this drawing, which runs 10 to 20 px too far inland (see the cartographer's finding on the coast). On 44/1 and the game map that strip is land. Once the coast is moved, bring both water shapes to the new line, and let coast.north-mouth and coast.west-channel start at its new ends, about 960,745 and 1087,745 in the north and 648,1154 and 647,1207 in the west. How far the water fades out past the two mouths is good as it is."},
{"map":"44/2","role":"decorator","cell":"F-8","box":[780,940,1250,1370],"ids":["palm.1","palm.3","palm.8","palm.10","palm.11","mountain.north"],"severity":"low","category":"correctness",
"title":"Palms and the main mountain stand otherwise than on 44/1",
"text":"Both maps have the same game map, but the decorations differ. The game map has palms on the north-west headland (about 790-830, 985-1030), on the west spit (about 815, 1225-1290) and beside the southern straits (about 880, 1320 and 1185, 1330); 44/1 has palms near these places and this map has none. palm.8 and palm.11 stand across the shore line. The highest peak of mountain.north is at x 991; on the game map and on 44/1 it is at about 1012. Place them by the game map once the coast has moved, so that both maps show the same groups."},
{"map":"44/1","role":"cartographer","cell":"I-6","box":[763,743,1159,1060],"ids":["wall-112","wall-113","wall-114","wall-115","wall-116","wall-117","wall-118","wall-119"],"severity":"low","category":"design",
"title":"The islets have full-strength lines, on 44/2 half",
"text":"The same islets are drawn in two ways. Nobody can reach them, so their lines have half their opacity (S-02, F-03), as on 44/2. Put data-unreached=\"1\" on these eight outlines. Also in: G-6, H-5, F-7."},
{"map":"44/1","role":"cartographer","cell":"G-9","box":[859,1208,885,1251],"ids":["wall-88","wall-t291ac","wall-t3097f","wall-t4c568","wall-89","wall-tb7cc7","wall-97","wall-t511f2","wall-tbec1a","wall-t17fe1","wall-t89bcf","wall-tc88df","wall-99","wall-90","wall-te3d3a","wall-t90fc1"],"severity":"low","category":"correctness",
"title":"Sixteen rocks are holes in the floor here, none on 44/2",
"text":"The clearings and beaches have closed wall lines round boulders with the floor cut out. The same boulders stand on 44/2, where none is drawn. walkable.geojson has no hole at any of the seven I checked, on either map, and the game map shows none, so by the data the floor goes on there. Take out these sixteen outlines and close the floor under them, as on 44/2. If you find that they do stop a player, refuse this and say how you can tell; then 44/2 needs them. Also in: G-8, H-8, I-8, F-9, J-9, H-9, I-10, H-11."},
{"map":"44/1","role":"decorator","cell":"H-5","box":[948,722,1098,800],"ids":["water.bay"],"severity":"low","category":"design",
"title":"The sea stops short at its two mouths, on 44/2 it goes on",
"text":"water.bay ends at y 722 in the north and x 622 in the west. So it fades from about y 790, inside the mouth, with straight sides at x 960 and 1088, and the islet at 1052,751 stands on almost bare paper. The data has water on past both mouths, and 44/2 keeps the full colour through them and fades out beyond (S-05). Draw the water farther out past both mouths, widening as on 44/2, there to about y 646 and x 584. Also in: E-9."},
{"map":"44/2","role":"data","cell":"H-2","box":[960,190,1090,235],"ids":[],"severity":"medium","category":"wrong",
"title":"Both maps are titled Map #1",
"text":"The line under the title reads \"Map #1\" on 44/2 as on 44/1, so a player cannot tell the two apart. frame.json has \"remapster_map\": 1 for both, though map_id is 1 and 2, and exits.json of 44/2 says \"map\": 1 as well. If Remapster has two maps here, 44/2 needs its own number. If it has one for both on purpose, as they share one game map, the editors should say so."},
]
json.dump({"format":"remapster-review-delta/1","summary":"44/1 and 44/2 are two copies of one island, apart in the zone, with the same game map and no passage between them. The ways and the walked floor agree, except for the rocks. The coast of 44/2 is drawn behind the cliffs and differs from 44/1 and the game map; islets, rocks, palms and the fading sea are drawn in two ways, and both titles say Map #1.","new":new,"changes":[]},open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 44

44/1 and 44/2 show the same island twice, at two places in the zone. The game map is the same file, and the 3D views I compared look the same. There is no passage between them in the data and none is drawn, so there was none to follow. Neither map has labels or exits.

Seven findings: three medium, four low. The main one is the coast of 44/2, which runs behind the cliffs because the trim has their tops cut away. The water follows it, so that is a second finding.

## Unsure

- **Rocks**: 44/1 cuts sixteen boulders out of the floor, 44/2 draws none. In 3D they look solid. `walkable.geojson` has no hole at the seven I checked, on either map, so I asked 44/1 to drop them. I did not test whether they stop a player in the game. If they do, 44/2 should have them instead.
- **Map #1 on both titles**: perhaps meant, as both maps have number 1 in Remapster in `frame.json`. For the editors.
- **Coast points**: the finding quotes the points of 44/1. They fit the game map by eye; I did not measure them all.
- **Trim of 44/2**: I gave the coast to the cartographer, who can see the whole land with `mg view --of zone`. If that is not enough, the surveyor has to bring the cliff tops back into the trim.
- **Not raised**: the covered ways are a little longer on 44/1 than on 44/2, and 44/2 has one small extra hill at 1084, 1134, where the 3D view has a small peak.
""")
