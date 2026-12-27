s=open('scratch/build.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a)
    s=s.replace(a,b)
# covered lines under the upper floors go to walls-hidden
r("NAMES=[(","""UP=unary_union([q for a,l,c,q,ex in F if l=='floor-L1' and a in('plateau','upper-path','low-ground')])
NL=[]
for l in L:
    if l[3]!=T_ or l[2]!=T or l[1]=='fort-way': NL.append(l);continue
    g=LineString(l[4]+([l[4][0]] if l[5] else []))
    def runs(x):
        gs=[z for z in getattr(x,'geoms',[x]) if z.geom_type=='LineString' and z.length>=2]
        if len(gs)>1:
            from shapely.ops import linemerge
            m=linemerge(gs);gs=list(getattr(m,'geoms',[m]))
        return [[(round(a),round(b)) for a,b in z.coords] for z in gs]
    ins,outs=runs(g.intersection(UP)),runs(g.difference(UP))
    if not ins: NL.append(l);continue
    for k,q in enumerate(outs+ins):
        nm=l[0] if k==0 else f'{l[0]}~{k}'
        NL.append((nm,l[1],l[2],'walls' if k<len(outs) else 'walls-hidden',q,False,l[6]))
L=NL
NAMES=[(""")
s=s.replace("T_","'walls'")
open('scratch/build.py','w').write(s)
