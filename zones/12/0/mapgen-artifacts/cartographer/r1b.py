import json
h=json.load(open('out/handoff.json'))
T="The walkable floor is three parts, joined only by drops that work one way. From the middle part (exits z0c4 and z0cc) people drop north at (1216,959) and (883,1046) into the part with z0c0 and z0c2, and south or east at (1216,1153) and (912,1135) into the part with z0c6, z0c8 and z0ca. No way leads back on this map. So svgq reach reports exits as cut off, and that is right."
for e in h:
  if e['id']=='deck-ledge': e['meant']=True; e['text']+=" It works one way, northwards."
  if e['id']=='south-part-one-way': e['text']=T
h+=[{"id":i,"for":["decorator","reviewer"],"text":t,"applies_to":{"box":b},"meant":True} for i,t,b in [
 ("north-part-one-way","Exits z0c0 and z0c2 lie in the northern of the three parts; see south-part-one-way.",[540,780,660,1050]),
 ("middle-part-west","Exit z0c4 lies in the middle one of the three parts; see south-part-one-way.",[720,1100,800,1140]),
 ("middle-part-east","Exit z0cc lies in the middle one of the three parts; see south-part-one-way.",[1690,1100,1760,1140])]]
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
a="- `reach` names exits z0c6, z0c8, z0ca and z0ce. They lie behind drops that work one way, and the walkable floor is split there too."
assert a in r
r=r.replace(a,"- `reach` names exits as cut off (after r1: z0c0, z0c2, z0c4, z0cc and z0ce). The floor is three parts joined only by drops that work one way, and the walkable floor is split there too. The handoff marks this as meant.")
r=r.replace("Inside the floor there are lines at the drops at (1248,864),","Inside the floor there are lines at the drops at (1248,864), (1216,959, since r1),")
r=r.replace("- **F005:**","- **F005:**").replace("Nothing else in the drawing changed.","Nothing else in the drawing changed. With the new line the floor falls into three parts, which the handoff now explains.")
open('out/report.md','w').write(r)
