import json,re
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='stairs-top':
        e['text']="The top turn of the spiral stairs (floor-2, -7.75 to -4) lies over the way in from the corridor. A ledge closes its end at y 1024, x 1043 to 1077: the floor below is about 15 yalms lower. The stairs look like the way up to 184/1, but the brief lists no passage there and no floor joins the last step in the data. Below, people come in from the corridor at y 1024 to 1037 and climb clockwise from the south-east. The dashed line is the wall below the top turn."
json.dump(h,open('out/handoff.json','w'),indent=1)
i=re.search(r'id="(ledge-[^"]+)"',open('out/drawing.svg').read()).group(1)
json.dump([{"id":"F001","reply":"fixed","text":f"Agreed: floor of this map lies about 15 yalms below that edge, so it is a drop and not only the end of the data. {i} now runs along the end of floor-2 from (1043, 1024) to (1077, 1024) and joins wall-tb78a3 and wall-16. The way in below it, y 1024 to 1037, is open. The handoff stairs-top says so now.","changed":[i]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("cartographer, r0\n\nThere were no remarks and no findings.","cartographer, r1\n\n**This round:** F001 is fixed. A ledge now closes the end of the top turn of the spiral stairs, above the way in. Nothing else changed.")
r=r.replace("- The open top edge of the spiral stairs lies 15 yalms over the floor below. It is left open as a way up; no floor of 184/1 joins it in the data.","- The spiral stairs look like the way up to 184/1, but the brief lists no passage there and no floor joins the last step in the data. The map shows the end as a ledge.")
open('out/report.md','w').write(r)
