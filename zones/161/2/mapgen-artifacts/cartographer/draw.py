import re,sys
F='out/drawing.svg'
s=open(F,encoding='utf-8').read()
head=s[:s.index('</defs>')+7]
W=H=L=C=0
def d(p,close=False):
    if isinstance(p,str): return p
    return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
def mir(p): return [(x,1984-y) for x,y in p]
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
n={'floor':0,'wall':0,'ledge':0}
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
def floor(ps,layer): return f'<path id="{nid("floor")}" class="rm-f-floor_built" data-layer="{layer}" fill-rule="evenodd" d="{" ".join(d(p,1) for p in ps)}"/>'
def line(p,k='wall',layer='walls',extra='',close=False): return f'<path id="{nid(k)}" class="rm-s-wall_built" data-layer="{layer}"{extra} d="{d(p,close)}"/>'
circ=lambda cx,cy:f'M{cx-24},{cy} A24,24 0 1 1 {cx+24},{cy} A24,24 0 1 1 {cx-24},{cy} Z'
towers=[(896,832),(1088,832),(896,1152),(1088,1152)]
g={}
# floor
outer=[(842,778),(950,778),(950,842),(986,842),(986,749),(998,749),(998,842),(1034,842),(1034,778),(1142,778),(1142,966),(1152,966),(1152,979),(1142,979),(1142,986),(1174,986),(1174,998),(1142,998),(1142,1005),(1152,1005),(1152,1018),(1142,1018),(1142,1206),(1034,1206),(1034,1142),(998,1142),(998,1235),(986,1235),(986,1142),(950,1142),(950,1206),(842,1206),(842,998),(792,998),(792,986),(842,986)]
cw=rect(886,886,935,986)
ce=[(947,886),(947,935),(985,935),(985,986),(1098,986),(1098,886),(1069,886),(1069,915),(1043,915),(1043,886)]
g['ring']=[floor([outer,cw,mir(cw),ce,mir(ce)]+[circ(*t) for t in towers],'floor-L0')]
R=g['ring']
for b in (rect(986,860,998,868),rect(1116,922,1124,934)):
    R+= [floor([b],'floor-L1'),floor([mir(b)],'floor-L1')]
g['west-hall']=[floor([rect(842,986,886,998)],'floor-L1'),floor([rect(861,986,868,998)],'floor-L2')]
g['middle-room']=[floor([rect(935,986,947,998)],'floor-L1'),floor([rect(973,986,985,998)],'floor-L1')]
# outer walls
nw=[(986,749),(986,842),(950,842),(950,778),(842,778),(842,1206),(950,1206),(950,1142),(986,1142),(986,1235)]
ne=[(998,749),(998,842),(1034,842),(1034,778),(1142,778),(1142,966),(1152,966)]
R+=[line(nw),line(ne),line(mir(ne))]
for t in towers: R.append(line(circ(*t),extra=' data-hole="1"',close=True))
R.append(line([(935,886),(886,886),(886,1098),(935,1098)]))
no=[(938,790),(938,854),(986,854),(988,860),(996,860),(998,854),(1046,854),(1046,790)]
cap=[(867,802),(867,790),(925,790),(925,802)]
ea=[(1130,790),(1130,922),(1124,924),(1124,932),(1130,934),(1130,982),(1142,982)]
inner=[(1098,982),(1110,982),(1110,934),(1116,932),(1116,924),(1110,922),(1110,874),(998,874),(996,868),(988,868),(986,874),(874,874),(874,986),(868,988)]
inner=inner+mir(inner)[::-1]
we=[(854,790),(854,986),(861,988)]; we=we+mir(we)[::-1]
for p in (no,cap,[(x+192,y) for x,y in cap],ea): R+=[line(p,'ledge'),line(mir(p),'ledge')]
R+=[line(inner,'ledge'),line(we,'ledge')]
hid=[[(986,860),(986,868)],[(998,860),(998,868)],[(1116,922),(1124,922)],[(1116,934),(1124,934)]]
for p in hid: R+=[line(p,layer='walls-hidden'),line(mir(p),layer='walls-hidden')]
for a,b in ((842,854),(861,868),(874,886)):
    p=[(a,986),(b,986)]; g['west-hall']+=[line(p,layer='walls-hidden'),line(mir(p),layer='walls-hidden')]
kw=[(792,986),(842,986)]
g['keep-way']=[line(kw),line(mir(kw))]
# middle room, corridors, court walls
m=[(886,986),(935,986),(935,886)]
e=[(1052,886),(947,886),(947,935),(985,935),(985,986),(1098,986),(1098,886),(1060,886)]
sr=[(1043,886),(1043,915),(1069,915),(1069,886)]
M=g['middle-room']
M+=[line(m),line(mir(m))]
bl=[(935,986),(947,986),(947,947),(961,947),(961,958)]
br=[(973,947),(973,986),(985,986)]
for p in (bl,br): M+=[line(p,'ledge'),line(mir(p),'ledge')]
for x in (935,947,973,985): M.append(line([(x,986),(x,998)],layer='walls-hidden'))
g['east-court']=[line(e),line(mir(e)),line(sr),line(mir(sr))]
ew=[(1152,979),(1142,979),(1142,986),(1174,986)]
g['east-ways']=[line(ew),line(mir(ew))]
g['ways-past']=[floor([r],'context') for r in (rect(686,986,792,998),rect(986,717,998,749),rect(986,1235,998,1267),rect(1174,986,1206,998))]
g['ways-past']+=[floor([x],'context').replace(' d=',' data-covered="no" d=') for x in (rect(1152,966,1206,979),rect(1152,1005,1206,1018))]
names={'ring':'Ring of halls','west-hall':'West hall','middle-room':'Middle room','keep-way':'Way to the Keep','east-court':'East court walls and side rooms','east-ways':'East ways','ways-past':'Ways past the exits'}
out=head+'\n'+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in g.items())+'\n</svg>\n'
open(F,'w',encoding='utf-8').write(out)
