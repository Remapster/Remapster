s=open('scratch/build.py').read()
s=s.replace('data-covered="no"','data-covered="yes"')
hook="seams=[]\nfor a,ls in SEAMS"
assert s.count(hook)==1
s=s.replace(hook,'''# log bridges over the gullies (scratch/logs.py): the ledge line opens at the gully, its sides run under the log to the wall
logs=[]; hidden=[]
for L in json.load(open('scratch/logs.json')):
    x0,y0,x1,y1=map(round,L['box']); hor=L['hor']
    pocket_lo=L['lo'][2]<L['hi'][2]                      # the shorter run is the pocket at the wall
    g0,g1=map(round,(L['lo'] if pocket_lo else L['hi'])[:2])
    s0,s1=(y0,y1) if hor else (x0,x1)
    inn,out=(s1,s0) if pocket_lo else (s0,s1); away=-1 if pocket_lo else 1
    pt=lambda along,across:(along,across) if hor else (across,along)
    cutb=box(*pt(g0,min(inn,out)-1),*pt(g1,max(inn,out)+1)) if hor else box(min(inn,out)-1,g0,max(inn,out)+1,g1)
    cutb=cutb.union(box(*(pt(g0,inn-3)+pt(g1,inn+3))) if hor else box(inn-3,g0,inn+3,g1))
    a=min(HB,key=lambda n:box(*HB[n]).distance(Point(L['ref'])))
    ln=[l for l in ledges[a] if LineString(l).intersection(cutb).length>3]
    if len(ln)!=1: print('LOG',L['ref'],'lines',len(ln)); continue
    ln=ln[0]; rest=LineString(ln).difference(cutb); parts=list(getattr(rest,'geoms',[rest]))
    if len(parts)!=2: print('LOG',L['ref'],'parts',[p.length for p in parts])
    k=ledges[a].index(ln); new=[]
    for p in parts:
        c=[(round(x),round(y)) for x,y in p.coords]
        for e in (0,-1):
            q=c[e]
            if q in (ln[0],ln[-1]) : continue
            al=q[0] if hor else q[1]; ac=q[1] if hor else q[0]
            g=min((g0,g1),key=lambda v:abs(v-al))
            if abs(al-g)>1 or abs(ac-inn)>4: continue
            t=pt(g,inn)
            if len(c)>2 and Point(q).distance(Point(t))<=3: c[e]=t
            elif q!=t: c=[t]+c if e==0 else c+[t]
        c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
        new.append(c)
    ledges[a][k:k+1]=new
    for g in (g0,g1):
        hidden.append((a,[pt(g,inn),pt(g,out)]))
        w=insert(pt(g,out+4*away)); 
        ledges[a].append([pt(g,out),w])
    logs.append((a,[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]))
print('logs',len(logs))
'''+hook)
s=s.replace("    body.append('</g>')",'''    for h,l in hidden:
        if h==a:
            num+=1; body.append(f'<path id="wall-{num}" data-layer="walls-hidden" class="rm-s-wall" d="{d(l)}"/>')
    for h,l in logs:
        if h==a:
            num+=1; body.append(f'<path id="floor-{num}" data-layer="floor-L1" class="rm-f-floor_built" d="{d(l)}"/>')
    body.append('</g>')''')
open('scratch/build.py','w').write(s)
