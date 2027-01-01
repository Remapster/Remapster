import json
p='out/report.md'; r=open(p).read()
def sub(a,b):
    global r
    assert a in r; r=r.replace(a,b,1)
sub("the files from master already hold what the remarks ask for.","the files from master already hold what h8-north-drop-arrow and bushes-not-hills ask for; for hills-stay see below.")
i=r.index("**hills-stay:"); j=r.index("**On the map:**")
r=r[:i]+'''**hills-stay: not followed, an editor should confirm.** It gives hill-13 and hill-14 exact places, and bushes-not-hills takes out every hill. Both are of 2026-12-29. hills-stay is by Akaden, an editor; bushes-not-hills is by Bev, whose remarks rank below an editor's, but it quotes Akaden that this zone gets the bushes of Wajaom Woodlands and Bhaflau Thickets. The run of 2026-12-30 followed the bushes, and this run leaves the finished map so. Two clumps stand near the places of the two hills, at about (1201, 1026) and (1167, 1045).

'''+r[j:]
open(p,'w').write(r)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='hills-stay-or-bushes':
        e['for']=['reviewer','editor']
        e['text']="The remark hills-stay (Akaden) gives hill-13 and hill-14 exact places; the remark bushes-not-hills (Bev) takes out all 23 hills, these two with them. An editor's remark ranks above Bev's, but Bev's quotes Akaden, that this zone gets the bushes of Wajaom Woodlands and Bhaflau Thickets. The run of 2026-12-30 followed the bushes, and this run changed nothing there. Two clumps stand in this area in their place. Question for the editor: do the bushes hold here too, or do these two hills come back?"
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
