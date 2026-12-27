import re,json
p='out/drawing.svg';s=open(p).read()
m=re.search(r'(<path id="wall-4"[^>]*? d="M\d+,\d+)[^"]*',s)
s=s.replace(m[0],m[1]+' L1261,1529 L1266,1523')
s=s.replace('M1265,1517 L1272,1512','M1269,1516 L1276,1510')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='pond-cut-out': e['text']="The floor is cut out round Knightwell along the edge of the dark water in the texture, with soft bends (new in r1, F004). The hole has no edge line: set water-knightwell and edge-knightwell to this new edge."
    if e['id']=='field-wall-unsure': e['text']=e['text'].replace('x 1044 to 1083','x 1040 to 1083');e['applies_to']['box'][0]=1036
    if e['id']=='hill-gaps': e['text']+=" At the end of the data, at (896, 1600) and (1312, 1536), a hill is cut off: its outline is closed there and has no floor inside."
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
R=[("F004","fixed","The hole in floor-1 now follows the edge of the dark water in texture:field, with the corners rounded: the round west end, the north-east bulge to x 954, the south-west bulge, both swellings at x 976 and the round east end. The spikes are gone. The decorator can take the new edge.",["floor-1"]),
("F002","fixed","wall-10 now ends at (947,781) and wall-tb0847 at (978,787), the far ends of their blocked pieces. wall-3 and wall-2 ended 3 px from there, and compose would have closed the gap, so I shortened them to (949,788) and (981,780): about 7 px stay open in the middle of each neck. The same mistake was on the other necks of this shape, so I corrected those too.",["wall-10","wall-tb0847","wall-3","wall-2","wall-1","wall-t11f21","wall-6","wall-9","wall-td2407","wall-11","wall-7","wall-12","wall-13","wall-5","wall-4","wall-8","wall-17"]),
("F005","fixed","The corner is at (1040,1424) and the arm runs down x 1040 to (1040,1454), a point of the cliff line. That point of the cliff and the floor moved 2 px west for it.",["wall-t54704","wall-t7fb5b","floor-1"]),
("F007","fixed","Both hills are closed outlines at the floor's end, with no floor inside. The hill at (896,1600) lies on an inner corner of the data, so its last side runs straight across the bare paper there. wall-t1087f no longer runs into the hill at x 1312: it stops on its own rock, and wall-16 marks the piece beside the hill. wall-15 does the same for the hill at (896,1600). The floor and wall-tf5048 now reach the data's end at x 1312 instead of 1311.",["wall-tee415","wall-t144b1","wall-t1087f","wall-15","wall-16","wall-tf5048","floor-1"])]
json.dump([dict(id=a,reply=b,text=c,changed=d) for a,b,c,d in R],open('out/replies.json','w'),indent=1)
t=open('out/report.md').read().replace('(1044, 1424)','(1040, 1424)').replace('round r0','rounds r0 and r1')
t=t.replace("First drawing. There were no remarks and no findings.","r0 was the first drawing, with no remarks and no findings. r1 answers four findings.\n\n## Changed in r1\n- F004: the hole for Knightwell follows the water in the texture, with soft bends.\n- F002: the short lines on the necks between the small hills lie on the steep rock, on every row of hills, with a gap of about 7 px where people can walk.\n- F005: the west corner of the long field wall is at x 1040.\n- F007: the two hills cut off by the end of the data are closed outlines without floor inside.")
open('out/report.md','w').write(t)
