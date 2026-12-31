import json
D,R,E="decorator","reviewer","editor"
H=json.load(open('out/handoff.json')); B={h['id']:h for h in H}
ask=" For the editor: can people wade through? Nothing proves it. The reachable floor has the ground on both sides, and stops.geojson has no unseen wall along the banks, which speaks for it."
B['bridge'].update({"for":[D,R,E],"text":"A stone bridge the game map does not draw. Its ramps are open: south at the west end, north at the east end. The sunken channel under it holds deep water by the floor data (F006, W-12), so its floor is cut out, under the bridge too. Decorator: fill it with rm-f-pond (S-03) from wall to wall, between wall-13 and wall-16 north of the bridge and between wall-15 and wall-18 south of it; compose keeps the bridge floor on top. Its shores are there and light on purpose (data-landing, S-04): draw no second edge. This takes back the older notes that it is plain floor."+ask})
i=H.index(B['plain-channels'])
H[i]={"id":"north-channels","for":[D,R,E],"text":"Three channels in the north camps hold water (F006, W-12): between wall-24 and wall-25 near (820,575), between wall-26 and wall-27 near (820,830), and between wall-28 and wall-29 near (1012,830). Their floor is cut out from cave wall to cave wall. Decorator: fill each with rm-f-pond (S-03) up to these lines and the cave wall. The shores are light on purpose (data-landing, S-04): draw no second edge. This takes back the older note plain-channels. The small puddles in the camps stay plain floor, as on the game map."+ask,"applies_to":{"box":[796,538,1020,868]}}
for n,b,t in(("strip-west",[796,797,817,850],"wall-26"),("strip-east",[988,815,1010,868],"wall-28")):
    H.append({"id":n,"for":[D,R],"meant":True,"text":f"Floor behind the water, cut off on the map only by the light shore {t} and the channel (see north-channels). The reachable floor has it, so it keeps its full colour and lines.","applies_to":{"box":b}})
json.dump(H,open('out/handoff.json','w'),indent=1)
ids=["floor-1","floor-4","wall-13","wall-15","wall-16","wall-18"]+["wall-%d"%n for n in range(24,30)]+["wall-4","wall-t075f6","wall-ta3b55","wall-t3f29b"]
s=open('out/drawing.svg').read()
assert all('id="%s"'%i in s for i in ids)
json.dump([{"id":"F006","reply":"fixed","text":"All four channels have no floor now, and light shores with data-landing on both long sides. Under the bridge: floor-4 is cut between wall-13/16 and wall-15/18, also below the bridge, whose own floor stays on top. North camps: floor-1 is cut from cave wall to cave wall, with the shores wall-24 to wall-29. The four cave walls only got a corner point where a shore ends; their course is the same. The handoff gives the water to the decorator as rm-f-pond and asks the editor about wading. Until the decorator has filled them, the channels look like bare paper. Two strips of floor behind the water are now islands for the reach check; they are in the handoff as meant, as the reachable floor has them.","changed":ids}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
a=r.index('- The channel under the stone bridge'); e=r.index('- The hollow at (810,1624)')
r=r[:a]+"- Whether people can wade the four channels. The reachable floor has the ground on both sides, and there is no unseen wall along the banks, but nobody has tried it in the game. The question is in the handoff for the editor. If they cannot, the shores should become full wall lines.\n"+r[e:]
r=r.replace("round r0","rounds r0 and r1").replace("There were no open findings. All else is as in the last run, but for the edges of two ponds.","r0 had no open findings; r1 had one, F006. All else is as in the last run, but for the edges of two ponds.")
r=r.replace("## Changed without a remark","""## The finding of r1

- **F006**: fixed. The channel under the stone bridge and the three channels in the north camps are water now: no floor, and a light shore on each long side (wall-13, wall-15, wall-16, wall-18, wall-24 to wall-29). The decorator fills them. The game map shows plain ground there; W-12 goes by the floor data. The small puddles stay plain floor.

## Changed without a remark""")
r=r.replace("The only islands are the five huts and the block, closed on purpose.","The islands are the five huts and the block, closed on purpose, and two strips of floor behind the water in the north camps, at (806,825) and (999,842), which the handoff names as meant.")
open(p,'w').write(r)
