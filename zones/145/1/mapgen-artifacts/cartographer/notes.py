import json
D,R="decorator","reviewer"
H=json.load(open('out/handoff.json')); B={h['id']:h for h in H}
B['central-pit'].update(id="central-pond",text="Pond, no pit (hollows-with-water, W-12): wall-10 is its closed edge, now without a mark, and there is no floor inside. Decorator: fill it with the pond colour, rm-f-pond (S-03); wall-10 is its edge, so it needs no second one. This takes back what older handoffs (central-pit) say about a dry pit and about drawing no water here. South-west of it, inside wall-t2baf1, stands a rock about 8 yalm high: no floor and no water.")
B['den-pools'].update(text="Pond in the dead end, deep water by the floor data, 2.4 yalm under the floor (W-12). Its edge towards the floor is back, as wall-22; the cave wall closes it on the east side. Decorator: fill it with rm-f-pond (S-03) up to these lines and leave out a thin edge of your own, or there are two. This takes back the older note that the edge is yours. The game map shows no water here.")
B['den-pool-east'].update(text="The pond the game map colours green, 2.3 yalm under the floor. As at den-pools: its edge towards the floor is wall-23, the cave wall closes the rest. Fill it with rm-f-pond, no second edge.")
B['plain-channels'].update({"for":[D,R,"editor"],"text":"The dark channels in the three north camps, near (816,575), (816,830) and (1008,830), and the small puddles in the camps are plain floor, as on the game map. Unsure: the brief's table of hollows lists deep water at spots in the two west channels, such as (817,540) and (820,809), and the floor data leaves the channels out. Older handoffs say people wade them; nothing here proves it. For the editor: can people cross them, and should they show as water?"})
B['bridge'].update({"for":[D,R,"editor"],"text":"A stone bridge the game map does not draw. Its ramps are open: south at the west end, north at the east end. The two thin lines are the sides of the sunken channel. Unsure: the floor data has deep water at its bottom, near (849,1261) and (849,1291), and no floor there; older handoffs say people can wade it, which nothing here proves. It is drawn as floor, as before. For the editor: should it show as water?"})
def new(i,t,b): H.append({"id":i,"for":[D,R],"text":t,"applies_to":{"box":b}})
new("tunnel-ledge-east","ledge-5 is a short ledge on purpose (tunnel-hollow-ledges), about 2.3 yalm high: the north-east side is high, the sunk hollow south-west of it low. Both ends are free and it is no stray: people walk up beside its south-east end, by (1114,930). Do not join it to the wall.",[1090,911,1122,933])
new("tunnel-ledge-west","ledge-6, the same as tunnel-ledge-east: the south-east side is high, the hollow north-west of it low. People walk up beside its north-east end, by (985,985). Both ends are free on purpose.",[962,976,995,1008])
json.dump(H,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Giddeus, map 145/1, round r0

A regeneration run for two new remarks. There were no open findings. All else is as in the last run, but for the edges of two ponds.

## The remarks

- **tunnel-hollow-ledges**: done. Two short ledges along the step in the height map: ledge-5 in the east tunnel, (1096,917) to (1109,928), and ledge-6 in the west tunnel, (967,1003) to (981,992). The ways beside them stay open. ledge-5 starts 1 px inside the place the remark names, as compose left its end blunt so near the wall.
- **hollows-with-water**: done. The pit mark is off wall-10, so nothing fills it brown. The line is unchanged and has no floor inside. The handoff gives it to the decorator as a pond and takes back the older note about a dry pit.

## Changed without a remark

- The two ponds in the dead ends, at (682,1496) and (1450,1560), have their edge towards the floor again, as a wall line (wall-22, wall-23). The brief lists both as hollows with water, and W-12 now gives that edge to the cartographer. The last run had left it to the decorator by S-04. The decorator must leave out its own thin edge there.

## Unsure

- The channel under the stone bridge and the west channels of the north camps are plain floor, as before and as on the game map. The brief now lists deep water in them, and the floor data has no floor there. Older notes say people wade them; I found no proof. I left them, as a change would cut the camps in two on the map. A question for the editor is in the handoff.
- The hollow at (810,1624) is also in the brief's table. It lies in the dead end past exit z412, which is left out on purpose.

## Checks

- lint: 4 loose ends, all of them the free ends of the two new ledges, as the remark asks.
- reach: both exits and all three passages are reached. The only islands are the five huts and the block, closed on purpose.
- doors: nothing shut.
- drops: 27 beside walked floor without a line, the tallest 1.9 yalm and none over 3 yalm long. I looked at the two groups with most of them, near (1035,1250) and (1215,1395): they are the round feet of huts. I did not look at each of the rest. 10 more have a line just off.
""")
