import json
json.dump([
{"id":"F001","reply":"fixed","text":"Added a third one-way arrow at (1024, 918), pointing north, in the same size as the other two. Its head lies on the arena.","changed":["drop-south-arm"]},
{"id":"F003","reply":"fixed","text":"Added the missing tread at x 586, from y 1305 to 1340. The flight is even now.","changed":["stair-west-foot-13"]}],open('out/replies.json','w'),indent=1)
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='drop-arrows': h['text']="One red arrow each at the ends of the west, east and south arm (+8), down to the arena (-8). Half size, so that they fit in the gap. The data knows no way up onto the south arm (stops.geojson: top not reached); its arrow follows finding F001. If an editor decides that nobody gets there, that arrow goes and the lines of the part become paler (F-03)."
    if h['id']=='stairs-under-floor': h['text']=h['text'].replace('x 517 to 580','x 517 to 586')
json.dump(H,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("decorator, 10/101 The Shrouded Maw, r0\n\nNo remarks and no findings were open.","decorator, 10/101 The Shrouded Maw, r1\n\nNo remarks. Two findings, both fixed: F001 (arrow at the south arm) and F003 (missing tread in the west ramp's lower flight).")
r=r.replace("a small red one-way arrow at the end of the west and the east arm","a small red one-way arrow at the end of the west, east and south arm")
r=r.replace("If they do, it needs an arrow too.","The data knows no way up. If they never do, its arrow goes and its lines become paler.")
open('out/report.md','w').write(r)
