import re,subprocess
src=open('scratch/draw.py').read()
pre=src.split('# the west half')[0]; exec(pre)
W=['956,893 931,893 931,868','931,860 931,835 989,835 989,893 964,893',   # north hall
 '925,860 925,852 884,852 884,893 892,893','925,868 925,876 908,876 908,893 900,893',
 '861,924 861,899 803,899 803,957 861,957 861,932','892,899 867,899 867,924','867,932 867,957 925,957 925,899 900,899',
 '956,899 948,899 948,957 956,957','964,899 972,899 972,957 964,957',
 '956,963 931,963 931,988','931,996 931,1021 989,1021 989,963 964,963',
 '925,988 925,980 884,980 884,1021 892,1021','925,996 925,1004 908,1004 908,1021 900,1021',
 '892,1027 884,1027 884,1059 835,1059 835,1117 884,1117 884,1149 892,1149',
 '900,1027 908,1027 908,1059 957,1059 957,1117 908,1117 908,1149 900,1149',
 '892,1155 884,1155 884,1172 867,1172 867,1180','900,1155 908,1155 908,1196 867,1196 867,1188',
 '861,1180 861,1155 803,1155 803,1213 828,1213','836,1213 861,1213 861,1188',
 '828,1219 820,1219 820,1260 861,1260 861,1252','836,1219 844,1219 844,1236 861,1236 861,1244',
 '867,1244 867,1236 925,1236 925,1244','867,1252 867,1260 925,1260 925,1252',
 '956,1219 931,1219 931,1244','931,1252 931,1277 989,1277 989,1219 964,1219',
 '989,1180 989,1172 948,1172 948,1213 956,1213','989,1188 989,1196 972,1196 972,1213 964,1213']
C=['1020,1085 995,1085 995,1027 1053,1027 1053,1085 1028,1085',
 '1020,1091 1012,1091 1012,1149 1020,1149','1028,1091 1036,1091 1036,1149 1028,1149',
 '1020,1155 995,1155 995,1180','995,1188 995,1213 1053,1213 1053,1188','1053,1180 1053,1155 1028,1155']
NW=[ # sides of the doorways
 *(f'{x},{a} {x},{b}' for x0,x1,a,b in [(956,964,893,899),(892,900,893,899),(956,964,957,963),(892,900,1021,1027),(892,900,1149,1155),(828,836,1213,1219),(956,964,1213,1219)] for x in (x0,x1)),
 *(f'{a},{y} {b},{y}' for y0,y1,a,b in [(860,868,925,931),(924,932,861,867),(988,996,925,931),(1180,1188,861,867),(1244,1252,861,867),(1244,1252,925,931),(1180,1188,989,995)] for y in (y0,y1))]
NC=['1020,1085 1020,1091','1028,1085 1028,1091','1020,1149 1020,1155','1028,1149 1028,1155']
def loop(segs):
    from collections import defaultdict
    g=defaultdict(list)
    for s in segs:
        g[s[0]].append(s); g[s[-1]].append(s[::-1])
    bad=[p for p in g if len(g[p])>2]; assert not bad,bad
    ends=[p for p in g if len(g[p])==1]
    start=ends[0] if ends else next(iter(g))
    path=[start];used=set();cur=start
    while True:
        nx=[s for s in g[cur] if min(s,s[::-1]).__repr__() not in used]
        if not nx: break
        s=nx[0]; used.add(repr(min(s,s[::-1]))); path+=s[1:]; cur=s[-1]
    assert len(used)==len(segs),(len(used),len(segs))
    if path[0]==path[-1]: path.pop()
    return [p for k,p in enumerate(path) if not ((path[k-1][0]==p[0]==path[(k+1)%len(path)][0]) or (path[k-1][1]==p[1]==path[(k+1)%len(path)][1]))]
w=[P(s) for s in W+NW]; c=[P(s) for s in C+NC]
gaps=[P('995,1180 995,1188'),P('1053,1180 1053,1188')]
groups=[('west-halls','West Halls',w,loop(w)),('centre-halls','Centre Halls',c,loop(c+gaps)),
 ('east-halls','East Halls',[mir(s) for s in w],mir(loop(w)))]
def lines(t): return [(i,[tuple(map(int,p)) for p in re.findall(r'(\d+),(\d+)',d)]) for i,d in re.findall(r'id="(wall-\w+)".*? d="([^"]+)"',t)]
walls=[x for g in groups for x in g[2]]
ids={};used=set()
def near(p,ps): return min(abs(p[0]-min(max(p[0],min(x,u)),max(x,u)))+abs(p[1]-min(max(p[1],min(y,v)),max(y,v))) for (x,y),(u,v) in zip(ps,ps[1:]))
def L(ps): return sum(abs(a-u)+abs(b-v) for (a,b),(u,v) in zip(ps,ps[1:]))
T=dict(lines(open('walls.svg').read()))
old=[o for o in lines(open('drawing.svg').read()) if o[0]!='wall-tae9c4']
for tol,src_ in ((0,old),(8,old),(5,[o for o in T.items() if o[0]!='wall-tae9c4'])):
    sc=[]
    for k,x in enumerate(walls):
        for i,ps in src_:
            a=sum(near(p,x)<=tol for p in ps)/len(ps); b=sum(near(p,ps)<=tol for p in x)/len(x)
            if L(x)<8 and L(ps)>8: continue
            t=T.get(i)
            if tol and t and sum(near(p,x)<=5 for p in t)<.6*len(t): continue
            if tol==0 and (a<1 or b<1): continue
            if max(a,b)>=.75: sc.append((a+b,min(L(x),L(ps)),k,i))
    for *_,k,i in sorted(sc,reverse=True):
        if k not in ids and i not in used: ids[k]=i;used.add(i)
n=max(int(i[5:]) for i,_ in old if i[5:].isdigit())
d=lambda ps,z='':'M'+' L'.join('%d,%d'%p for p in ps)+z
out='';k=0
for q,(g,name,ws,fl) in enumerate(groups,1):
    out+=f'<g id="{g}" data-name="{name}">\n<path id="floor-{q}" data-layer="floor-L0" class="rm-f-floor_built" d="{d(fl," Z")}"/>\n'
    for x in ws:
        i=ids.get(k)
        if not i: n+=1;i=f'wall-{n}'
        out+=f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{d(x)}"/>\n';k+=1
    out+='</g>\n'
s=open('drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'
open('out/drawing.svg','w').write(s+out+'</svg>\n')
print(len(walls),'walls; new numbers to',n)
