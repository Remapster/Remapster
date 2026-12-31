import json,re
P='out/drawing.svg'; s=open(P).read(); assert 'ledge-300' not in s
new=json.load(open('scratch/new.json')); out=[]
def d(r): return 'M'+' L'.join('%d,%d'%tuple(p) for p in r)
n=0
for k,r in new:
    r=[tuple(p) for p in r]; rs=[r]
    if r[-1]==(911,880): r[-1]=(909,885)
    r[:]=[(975,977) if p==(975,978) else p for p in r]
    if r[0]==(1104,1168): r[0]=(1104,1166)
    if r==[(1102,1166),(1128,1165)]: rs=[[r[0],(1112,1166)],[(1112,1166),r[1]]]
    if r[0]==(1123,1232): rs=[[r[0],(1138,1230),(1143,1230)],[(1143,1230)]+r[2:]]
    for q in rs:
        out.append((k,n+300,q)); n+=1
i=s.index('</g>',s.index('<g id="terraces"'))
ch=[[(854,834),(915,891),(940,925)],[(962,955),(975,977)],[(1101,1132),(1108,1153),(1124,1202),(1142,1227),(1153,1265),(1155,1291)]]
t=''.join('<path id="ledge-%d" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(j,d(q)) for k,j,q in out)
c='</g>\n<g id="crystal-ridges" data-name="Crystal ridges">\n'+''.join('<path id="chain-wall-%d" class="rm-s-wall" data-layer="walls" d="%s"/>\n'%(j+1,d(q)) for j,q in enumerate(ch))
s=s[:i]+t+c+s[i:]; open(P,'w').write(s)
by={}
for k,j,q in out: by.setdefault(k,[]).append(j)
print(n,by)
