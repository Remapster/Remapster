import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is close to done: cliffs, gates, ponds, bridges and landmarks stand where the data and the game map have them, and all six exits can be reached. No fault misleads a player. What is left is small: seven low field walls are not drawn though their like beside them are, one tree stands on the edge of the road, and one region name has a leader it does not need."
d['new']=[
{"role":"cartographer","cell":"G-8/a4","box":[836,810,1060,1564],"ids":[],"severity":"low","category":"missing",
 "title":"Seven field walls are left out though their like beside them are drawn",
 "text":"The texture map shows seven low stone field walls, each about as long as the drawn ones, with no line on the map: (839, 1062) to (846, 1077); (982, 825) to (995, 814), traced as wall-tbad69; (969, 1228) to (979, 1239); (964, 1469) to (981, 1468); (1002, 1478) to (1011, 1493); (1041, 1552) to (1056, 1561); (859, 1352) to (868, 1360), traced as wall-t5ce36. Also in: H-6, H-10, G-11, H-11, H-12. measure.py drops lists all seven as undrawn. Along the road the walls form rows, so these gaps read as openings that are not there. Right looks like seven short lines in the same class as wall-t82e2c and wall-tb84c0, the drawn ones left as they are. The last two pass under tree.25 and at the foot of tree.32: draw them and tell the decorator, who can move those trees a few px."},
{"role":"decorator","cell":"G-8/b4","box":[863,1040,903,1090],"ids":["tree.16"],"severity":"low","category":"correctness",
 "title":"tree.16 stands on the edge of the road",
 "text":"The foot of the trunk is at about x 880 to 885, y 1085. The texture map has the road at x 878 to 882 there, and the drawn band runs under the left side of the trunk. The handoff road and trees says no trunk stands on it. Right looks like the tree about 8 px further east, with a little ground between trunk and road; that keeps it clear of the cliff and of wall-tef3f7."},
{"role":"decorator","cell":"J-11/c1","box":[1204,1296,1378,1438],"ids":["field.brutus"],"severity":"low","category":"design",
 "title":"The region name Brutus's Field has a leader",
 "text":"The style guide names regions inside or beside their area without a leader (N-08). The label stands on bare land about 13 px below the cliff of its own field, with nothing else near it to belong to, and the leader only adds a line across the cliff. Dietmund's Field stands beside its field in the same way and has none. Right looks like the label where it is, without the leader. I tried the field itself for a clear spot and found none: the only free boxes lie over the pond, so the label's place is fine."}]
d['new'][1]['text']=d['new'][1]['text'].replace("The handoff road and trees says no trunk stands on it.","The handoff trees-fewer says no trunk leans over the road.")
c=d['coverage']
c['G-8']="the foot of tree.16 stands on the road's edge and one field wall at (839, 1062) is not drawn; the rest is clean"
c['H-6']="gate _2j5 open between its towers with the road through it; one field wall at (982, 825) is not drawn"
c['H-10']="road, trees and ledge-7 clear of each other; one field wall at (969, 1228) is not drawn"
c['G-11']="field walls along the road, two platforms and two ledges are clean; one field wall lies undrawn under tree.25"
c['H-11']="ledge-16 with two platforms behind it is clean; one field wall at (964, 1469) is not drawn"
c['H-12']="road, platforms and trees clear of each other; field walls at (1002, 1478) and (1041, 1552) are not drawn"
c['J-11']="the cliff is clean; Brutus's Field stands beside its field and has a leader it does not need"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Report of the reviewer, map 91/0, r0

All 94 cells were looked at. There are three findings, all low: seven field walls left out, tree.16 on the edge of the road, and a leader on Brutus's Field.

What I am unsure of:

- **Field walls.** The style guide leaves small free-standing walls out unless there are many. The map draws most of them, so I ask for the missing seven; an editor could also want fewer.
- **Leaders of the two fountains.** N-08 says waters have no leader. The game map draws these two, so I raised nothing.
- **Trees.** The game map draws 36 narrow trees; the map has 21 broad ones. I accept the decorator's reason, that the stencil is too wide for the other spots. The conifer stencil is closer in shape.
- **Gate _2j6 (I-7).** Its posts are only about 5 px wide in the data, so I accept two plain wall ends where the other gates have towers.

What the tools print and I do not raise:

- doors: nine doors have no line across them; their openings are open and a little wider than the door.
- lint: the loose ends I looked at are field walls, ledges and platforms that end in the open.
- labels: Batallia Downs [S] and Sauromugue Champaign [S] lie on the sea, as on the game map.
- leaders: the two fountains' leaders end on their ponds, which are water and not floor.
- drops: I read the list of the field trim down to the long low ones, not all 509. The tall ones in the rampart trim outside the fort wall are strays, by the surveyor's handoff.
""")
