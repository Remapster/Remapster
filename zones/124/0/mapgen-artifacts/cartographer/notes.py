import json
h=json.load(open('out/handoff.json'))
new=[("cave-step-east",[1138,1060,1208,1122],"I-8, ledge-239 at y 1078.5, x 1198.6 to 1204"),
("cave-step-south-east",[1312,1350,1336,1408],"J-11, ledge-240 at y 1366.5, x 1326.6 to 1332")]
h=[e for e in h if e['id'] not in [n[0] for n in new]]
for i,b,t in new:
    h.append({"id":i,"for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},"text":f"{t}: the ledge across the mouth of the cave is meant (cave-step-ledges). A step of about 0.8 yalm stands there, so people only come out of the cave, going north. Keep the red one-way arrow across it. That reach calls the cave behind it cut off is no mistake."})
for e in h:
    if e['id']=='caves-trail':
        a="at (1200, 1072) and (1328, 1360)."
        assert a in e['text']
        if 'cave-step-east' not in e['text']: e['text']=e['text'].replace(a,a+" A ledge crosses each mouth (cave-step-east, cave-step-south-east).")
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
ids=["wall-120","wall-135","wall-197","wall-159","wall-176","wall-171"]
json.dump([{"id":"F012","reply":"fixed","text":"The six old end walls are out. Each ran point for point along its pond's closed outline (wall-76 to wall-81), which is now the only edge there, and both dashed sides of each tunnel still end on it. Outlines, floor and dashed sides did not change.","changed":ids}],open('out/replies.json','w'),indent=1)
