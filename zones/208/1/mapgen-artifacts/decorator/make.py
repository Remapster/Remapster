import json
p='out/labels.json'; d=json.load(open(p))
L={l['id'].split(':')[1]:l for l in d['labels']}
def s(k,gap,align,off,text,note):
    l=L[k]; l['arrow']['gap']=gap; l['label'].update(align=align,offset=off,valign='middle',text=text); l['note']=note
s('z5s8',60,'left',[-298,-128],'Eastern\nAltepa Desert','gamemap: printed at (365, 515)')
s('z5s0',47,'left',[-55,189],'Eastern\nAltepa Desert','gamemap: printed at (1648, 771)')
s('z5sq',53,'center',[0,-230],'Cloister of\nTremors','exits: exits.json, the game map does not print this exit')
json.dump(d,open(p,'w'),indent=1)
r=[[(1271+7*i,1508) for i in range(4)],[(1270+7*i,1521) for i in range(4)]]
r+=[[(x,y+7*i) for i in range(4)] for x,y in((1261,1536),(1274,1538),(1287,1536),(1300,1534))]
o=[]
for n,row in enumerate(r,1):
    (a,b),(c,e)=row[0],row[-1]; h=b==e
    a,c=(a-4,c+4) if h else (a,c); b,e=(b,e) if h else (b-4,e+4)
    o.append(f'<path id="egg-rack-{n}" class="rm-s-decoration" data-layer="decorations" d="M{a},{b} L{c},{e}"/>')
    o+= [f'<circle id="egg-{n}-{i}" class="rm-f-paper rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="2.5"/>' for i,(x,y) in enumerate(row,1)]
p='out/decor.svg'; t=open(p).read()
k='<g id="south-hall" data-name="South hall">\n'; assert k in t and 'egg-rack' not in t
open(p,'w').write(t.replace(k,k+'\n'.join(o)+'\n'))
