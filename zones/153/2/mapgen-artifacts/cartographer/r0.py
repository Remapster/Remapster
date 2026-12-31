import json
p='out/handoff.json'; h=json.load(open(p))
i=next(k for k,e in enumerate(h) if e['id']=='steep-passages')
h[i]={"applies_to":{"box":[704,704,1344,1042]},"for":["decorator","reviewer"],"id":"steep-passages",
"text":"In the north, west and east passages the ground falls from about 16.5 to 6 yalms just past the lip. Each fall has a ledge line across the way now (ledge-1, ledge-2, ledge-3; F004), as falls-one-way says that people can only go down there. The floor goes on under the lines and the ways stay open at their ends. The red arrows one-way.north, one-way.west and one-way.east stand across these lines and stay as they are."}
for n,(k,l,b) in enumerate([("north","ledge-1",[1006,738,1036,754]),("west","ledge-2",[738,1012,754,1043]),("east","ledge-3",[1296,1012,1309,1044])],1):
    h.insert(i+n,{"applies_to":{"box":b},"for":["reviewer","decorator"],"id":"fall-top-"+k,"meant":True,
    "text":f"The short strip of floor between the stream and {l} is the top of the {k} fall. People wade to it and drop down, so it is no island by mistake."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"fixed","text":"Each of the three falls has one natural ledge line at the top of its steep part, from wall to wall: north at about y 742, west at about x 742, east at about x 1305. The height maps end at the same places. The floor and the walls are unchanged, the ways stay open at their ends, and the level passages at F-6 and G-10 have no line. The west line ends on the south wall at y 1040, where that wall runs, not at 1039.","changed":["ledge-1","ledge-2","ledge-3"]}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write('''# Cartographer's report, map 153/2, r0 of the regeneration run

## This round
- F004, fixed: the falls in the north, west and east passages have a ledge line across the way, at the top of the steep part (ledge-1, ledge-2, ledge-3). The arrows are the decorator's and were not touched.
- Nothing else in the drawing changed. There were no remarks for me, and the changes on master are in the decorator's file, so none of them is taken back here.
- The handoff now says that the falls are one-way. Its old entry said that no arrow was asked for.

## Drawn
- The great cavern with natural walls and natural ground, in four parts round the pond, and the island with the great tree's trunk (F002).
- The five passages, open, each with a short way past the map's edge.
- The southeast tunnel, which the game map leaves out, up to the exit to Cloister of Storms.

## Moved or left out on purpose
- The traced lines were joined into long walls and simplified. Doubled lines at the niches are one wall now, the outer one.
- Left out: the rock ledges on the cavern wall (levels L1 in the brief), and loose rock in the niches.
- The south basin's wall follows the foot of the rock, not the game map's outline farther south.
- The banks of the pond have no line from me; the shore is the decorator's. stops.geojson has one drop of 2.2 yalms there, on the island's east bank at about 1070,1008; it is left to the shore line.
- The tunnel and chamber beyond the exit are cut short at y 1616.

## Unsure
- Whether the tunnel and chamber behind the exit can be reached. I took it that they cannot, because the zone line fills the tunnel.
- That the water can be waded. The northeast part, the island and the three falls have no other way to them.
- The preview here has no arrows, so I did not see them together with the new lines. By F004 their tails start about 4 px before the lines.
''')
