import re,json
p='out/decor.svg';D=open(p).read()
B={'north-gate':(652,568,0),'northeast-gate':(1036,696,0),'west-gate':(652,1080,1),'southwest-gate':(652,1592,0),'southeast-gate':(1036,1464,0)}
ids=[]
for g,(x,y,v) in B.items():
    for n,o in ((1,-48),(2,9)):
        i=f'gate-{g}-{n}';ids.append(i)
        a=(x-4,y+o,8,39) if v else (x+o,y-4,39,8)
        D,c=re.subn(rf'<rect id="{i}"[^>]*/>','<rect id="%s" class="rm-f-paper rm-s-building" data-layer="landmarks" x="%d" y="%d" width="%d" height="%d"/>'%((i,)+a),D)
        assert c==1,i
open(p,'w').write(D)
json.dump([{"id":"F002","reply":"fixed","text":"All ten bars are now rm-f-paper rm-s-building on landmarks, 39 px long and 8 px thick, one on each side of the way, centred on the end wall, with the way open between them.","changed":ids}],open('out/replies.json','w'),indent=1)
H=json.load(open('out/handoff.json'))
for h in H:
    if h['id']=='gate-bars': h['text']="The five great gates are drawn as on the zone's other maps (F002): a paper bar with an outline, 39 by 8 px, on each side of the way, which stays open (E-01). The bars lie on the end walls on purpose, so svgq.py decor-check may name them. They stand where the data has the gates; the game map prints the west one about 12 px further east."
json.dump(H,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("There were no remarks and no findings.","r0 had no remarks and no findings. In r1, F002 is fixed: the ten gate bars have the look of the zone's other maps.").replace("round r0","rounds r0 and r1").replace("are thick bars, with","are outlined paper bars, 39 by 8 px on each side, with")
open('out/report.md','w').write(r)
