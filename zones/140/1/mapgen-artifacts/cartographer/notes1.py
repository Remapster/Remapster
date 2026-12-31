import json
p='out/handoff.json';H=json.load(open(p));D={h['id']:h for h in H}
D['spurs']['text']="The rock spur at (742,930) rises steeply from 10 to about 20 yalms, and nobody gets onto it. It has a line all round and bare paper inside (F-05), like the mounds at (920,1238) and (1112,1302). The game map bends its wall round it."
D['spur-by-the-hut']['text']="The same kind of spur at (806,1190), north of the round hut: a line all round and bare paper inside."
for k in('spurs','spur-by-the-hut'): D[k].pop('meant',None)
D['huts']['text']+=" Beside the hut at (813,1223), palisades close the ground to its north and south, drawn as two short built lines, wall-27 and wall-28. So nobody reaches the hut's west side or its inside from the camp, and what reach reports there is meant. The lines keep their full strength (hut-door-shut)."
D['huts']['meant']=True
D['huts']['applies_to']={"box":[784,1196,832,1248]}
H.append({"id":"ramp-ledge-under-bridge","for":["decorator","reviewer"],"text":"The ledge of the ramp from the tunnel's east mouth, about 7 yalms high, runs on dashed under the hanging bridge to the hill's wall at (1127,879). It is drawn 2 to 3 px inside the bridge's south-east edge, so that it shows beside that line.","applies_to":{"box":[1126,834,1150,880]}})
json.dump(H,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F009","reply":"fixed","text":"Both gaps have a short built line now: wall-27 from the spur's edge at (816,1197) to the hut's wall at (820,1210), and wall-28 from the bowl's palisade at (809,1247) to the hut's wall at (813,1238). The 3D view shows the palisades there. The hut itself is unchanged. The ground west of it and its inside are now cut off, which the handoff huts names as meant.","changed":["wall-27","wall-28"]},
{"id":"F010","reply":"fixed","text":"The floor inside both spurs is gone: floor-2 and floor-4 now follow the spurs' lines, which stay as they are. The handoffs spurs and spur-by-the-hut say so.","changed":["floor-2","floor-4"]},
{"id":"F011","reply":"fixed","text":"The dashed ledge runs on under the hanging bridge by (1141,856), (1136,863) and (1131,870) and ends on the hill's wall at (1127,879), the end point of wall-t20b7d. It lies 2 to 3 px further in than the drop itself, as the drop runs along the bridge's own edge there and the dashes would hide under that line.","changed":["wall-te3d93.2"]}
],open('out/replies.json','w'),indent=1)
p='out/report.md';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
r('regeneration run, r0\n','''regeneration run, r1

## Findings of r1
- F009: two short built lines, wall-27 and wall-28, stand for the palisades north and south of the round hut at (813,1223). Nobody can walk round it to its open west side.
- F010: the two rock spurs have bare paper inside; their lines are unchanged.
- F011: the ramp's ledge runs on dashed under the hanging bridge to the hill's wall. It is drawn 2 to 3 px inside the bridge's edge, so that it shows.
''')
r("## Feedback\n","## Feedback (r0)\n");r("## Found by myself\n","## Found by myself (r0)\n")
r("five islands are meant","four islands are meant")
r("Two mounds nobody walks, at (920,1238) and (1112,1302), are outside the wall.","Two mounds nobody walks, at (920,1238) and (1112,1302), are outside the wall. The two rock spurs at (742,930) and (806,1190) have a line all round and no floor.")
r("The palisade that closes the south bowl has one.","The palisades that close the south bowl and the sides of the round hut at (813,1223) have one.")
i=s.index('- The two rock spurs at (742,930) and (806,1190): this');j=s.index('- Unseen walls along')
s=s[:i]+s[j:]
open(p,'w').write(s)
