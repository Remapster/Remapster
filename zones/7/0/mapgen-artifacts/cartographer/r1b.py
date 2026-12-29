import json
n=json.load(open('scratch/new.json'))
R=[("F001","fixed","Drew 50 more rocks as small closed natural outlines, each with its floor left out: all 30 you list, and the 20 of about 4 by 4 px. The 19 smallest holes, under about 15 square yalm, stay out as they would close up. ledge-tc0a6e stood on the rock at (1221,1260), so the rock's outline wall-tc0a6e replaces it. Arches that ran into a rock are shortened.",n['rocks']+n['clipped']+['ledge-52','floor-16','floor-17']),
("F002","fixed","ledge-te2216 goes on west to (1308,1170). I led it along the upper strip that cannot be walked, y 1165 to 1171, as that one runs through without a break; the lower one at y 1175 ends at x 1317. ledge-t04201 follows the rock face to (1340,1040), and its loose hook in the north is gone. The gaps beside both stay open.",["ledge-te2216","ledge-t04201"]),
("F003","fixed","Seven arches in K-10: one north of the west-east ridge, three on the ridge near x 1359, one near x 1424 and two near x 1456. Each mound is 8 to 10 yalm over the ground. The north end of the ridge at x 1424 has none of its own, as ledge-63 already bends round it.",n['arch']),
("F004","fixed","ledge-66 is gone. I measured the other arches too: all have ground at least 4 yalm lower to the north.",["ledge-66"])]
json.dump([dict(id=i,reply=r,text=t,changed=c) for i,r,t,c in R],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
h.append({"id":"standing-rocks","text":"The small closed outlines in the two plains are tall standing rocks that people walk round, not holes. The smallest, under about 15 square yalm, are left out.","applies_to":{"box":[560,780,1520,1325]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
p='out/report.md';t=open(p).read()
t=t.replace("First drawing. There was no feedback and there were no findings.","First drawing. There was no feedback and there were no findings. Round r1 is at the end.").replace("their four large standing rocks","their standing rocks").replace("Small rocks under about 40 square yalm","Small rocks under about 15 square yalm")
t+="\n## Round r1\n"+"".join(f"- {i}: {r}. {x}\n" for i,r,x,_ in R)
open(p,'w').write(t)
