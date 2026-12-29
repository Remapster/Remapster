import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
def mir(ps): return [(2048-x,y) for x,y in ps]
# the west half; the east half is its mirror about x=1024, as in the data
W={
 'north-hall':['956,893 931,893 931,868','931,860 931,835 989,835 989,893 964,893'],
 'north-corner':['884,899 884,852 931,852','931,876 908,876 908,899'],
 'fountain-hall':['861,924 861,899 803,899 803,957 861,957 861,932'],
 'inner-hall':['892,899 867,899 867,924','867,932 867,957 925,957 925,899 900,899'],
 'neck':['861,924 867,924','861,932 867,932'],
 'north-ramp':['948,893 948,963','972,893 972,963'],
 'upper-hall':['956,963 931,963 931,988','931,996 931,1021 989,1021 989,963 964,963'],
 'long-hall':['931,980 884,980 884,1059 835,1059 835,1117 884,1117 884,1172 861,1172',
   '931,1004 908,1004 908,1059 957,1059 957,1117 908,1117 908,1196 861,1196',
   '884,1024 892,1024','900,1024 908,1024','884,1152 892,1152','900,1152 908,1152'],
 'corner-hall':['861,1180 861,1155 803,1155 803,1213 828,1213','836,1213 861,1213 861,1188'],
 'south-ramp':['820,1213 820,1260 931,1260','844,1213 844,1236 931,1236','864,1236 864,1244','864,1252 864,1260'],
 'south-hall':['956,1219 931,1219 931,1244','931,1252 931,1277 989,1277 989,1219 964,1219'],
 'south-corner':['995,1172 948,1172 948,1219','995,1196 972,1196 972,1219'],
}
C=['1020,1085 995,1085 995,1027 1024,1027','1024,1027 1053,1027 1053,1085 1028,1085','1012,1085 1012,1155','1036,1085 1036,1155',
 '1020,1155 995,1155 995,1180','995,1188 995,1213 1053,1213 1053,1188','1053,1180 1053,1155 1028,1155']
FW=['931,835 989,835 989,893 972,893 972,963 989,963 989,1021 931,1021 931,1004 908,1004 908,1059 957,1059 957,1117 908,1117 908,1196 861,1196 861,1213 844,1213 844,1236 931,1236 931,1219 948,1219 948,1172 995,1172 995,1196 972,1196 972,1219 989,1219 989,1277 931,1277 931,1260 820,1260 820,1213 803,1213 803,1155 861,1155 861,1172 884,1172 884,1117 835,1117 835,1059 884,1059 884,980 931,980 931,963 948,963 948,893 931,893 931,876 908,876 908,899 925,899 925,957 867,957 867,932 861,932 861,957 803,957 803,899 861,899 861,924 867,924 867,899 884,899 884,852 931,852']
FC='995,1027 1053,1027 1053,1085 1036,1085 1036,1155 1053,1155 1053,1213 995,1213 995,1155 1012,1155 1012,1085 995,1085'
tr=[]
for i,d in re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    tr.append((i,[tuple(map(int,p)) for p in re.findall(r'(\d+),(\d+)',d)]))
def dist(p,ps):
    b=1e9
    for (x,y),(u,v) in zip(ps,ps[1:]):
        cx=min(max(p[0],min(x,u)),max(x,u)); cy=min(max(p[1],min(y,v)),max(y,v))
        b=min(b,abs(p[0]-cx)+abs(p[1]-cy))
    return b
groups=[('west-halls','West Halls',[(P(s)) for v in W.values() for s in v],P(FW[0])),
 ('centre-halls','Centre Halls',[P(s) for s in C],P(FC)),
 ('east-halls','East Halls',[mir(P(s)) for v in W.values() for s in v],mir(P(FW[0])))]
walls=[(g[0],w) for g in groups for w in g[2]]
score=[]
for k,(g,w) in enumerate(walls):
    for i,ps in tr:
        n=sum(dist(p,w)<=5 for p in ps)
        if n>=2 and n>=.6*len(ps): score.append((n,k,i))
ids={};used=set()
for n,k,i in sorted(score,reverse=True):
    if k not in ids and i not in used: ids[k]=i;used.add(i)
out='';k=0;auto=0
d=lambda ps,z='':'M'+' L'.join('%d,%d'%p for p in ps)+z
for g,name,ws,fl in groups:
    out+=f'<g id="{g}" data-name="{name}">\n<path id="floor-{1+[x[0] for x in groups].index(g)}" data-layer="floor-L0" class="rm-f-floor_built" d="{d(fl," Z")}"/>\n'
    for w in ws:
        i=ids.get(k)
        if not i: auto+=1;i=f'wall-{auto}'
        out+=f'<path id="{i}" data-layer="walls" class="rm-s-wall_built" d="{d(w)}"/>\n';k+=1
    out+='</g>\n'
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',out+'</svg>'))
print(len(walls),'walls',auto,'without a traced id')
