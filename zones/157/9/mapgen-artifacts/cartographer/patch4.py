import json
s=open('scratch/build.py').read()
old="M966,966 L1082,966 L1082,1082 L966,1082 Z"
new=("M974,974 C990,968 1007,966 1024,966 C1041,966 1058,968 1074,974 C1080,990 1082,1007 1082,1024 "
"C1082,1041 1080,1058 1074,1074 C1058,1080 1041,1082 1024,1082 C1007,1082 990,1080 974,1074 "
"C968,1058 966,1041 966,1024 C966,1007 968,990 974,974 Z")
assert s.count(old)==2
open('scratch/build.py','w').write(s.replace(old,new))
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='hall-centre-solid': h['text']="The pillar in the middle of the hall is solid, not a hole: no floor on this map and no mark. F004: its four sides bow gently between corners at (974, 974) and (1074, 1074), as on 157/6 and 157/8; the game map draws a plain square."
json.dump(H,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F004","reply":"fixed","text":"The pillar has four gently bowed sides now, with corners at (974, 974), (1074, 974), (1074, 1074) and (974, 1074) and the middles of its sides at 966 and 1082. The floor follows. The outline of 157/8 is not in my sandbox, so I drew it from the floor's edge here, which the finding says is the same; please compare it with wall-t01488.","changed":["wall-5","floor-1"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index("## This round"); j=r.index("## The drawing")
r=r[:i]+"""## This round
- F004: the pillar in the middle of the hall has four gently bowed sides instead of a plain square. I drew it from this map's data, as I cannot see the outline of 157/8.

"""+r[j:]
r=r.replace("round r1","round r2").replace("The square in the hall is solid","The pillar in the middle of the hall is solid").replace("## Unsure\n","## Unsure\n- Whether the pillar matches wall-t01488 of 157/8 to the px.\n")
open('out/report.md','w').write(r)
