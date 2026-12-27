import subprocess,json
H=[("east",1190,992),("south-west",928,1190),("south",1056,1190)]
ids=[];x=''
for n,cx,cy in H:
    for i,(dx,dy) in enumerate(((-8,-8),(8,-8),(-8,8),(8,8)),1):
        k=f"pillar-{n}-hall-{i}";ids.append(k)
        x+=f'<rect id="{k}" class="rm-f-ink_deco" data-layer="decorations" x="{cx+dx-2}" y="{cy+dy-2}" width="4" height="4"/>'
r=subprocess.run(["./mgpy","svgq.py","add","halls",x],capture_output=True,text=True);print(r.returncode,r.stdout[-300:],r.stderr)
json.dump([{"id":"F002","reply":"fixed","text":"Four pillars in each of the three halls, 4 px squares, rm-f-ink_deco. The texture puts their centres at 1182 and 1198 where the finding says about 1183 and 1199, so they stand there: (1182, 984), (1198, 984), (1182, 1000), (1198, 1000); (920, 1182), (936, 1182), (920, 1198), (936, 1198); (1048, 1182), (1064, 1182), (1048, 1198), (1064, 1198). That is even to all four walls of each hall.","changed":ids}],open("out/replies.json","w"),indent=1)
p='out/report.md';s=open(p).read()
a="The store rooms and halls stay empty: their crates"
assert a in s
s=s.replace(a,"The store rooms stay empty, and the halls have only their pillars: the crates").replace("round r0","rounds r0 and r1").replace("There were no remarks and no findings.","r0 had no remarks and no findings. r1 had one finding:\n\n- **F002**, fixed: each of the three halls has its four pillars, 4 px squares as on 164/2. Their centres are those of the texture, 1 px beside the finding's.\n\nThe new floorplan (the passages to 164/2 at doors _4kx and _4k0) touches nothing of the decor.")
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
h[0]['text']=h[0]['text'].replace("the decor is stairs only","the decor is stairs and the pillars of the halls only")
json.dump(h,open('out/handoff.json','w'),indent=1)
