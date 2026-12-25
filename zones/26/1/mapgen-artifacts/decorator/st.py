import math,subprocess,sys
def at(p,t):
    L=[math.dist(a,b) for a,b in zip(p,p[1:])];d=t*sum(L)
    for a,b,l in zip(p,p[1:],L):
        if d<=l+1e-6: return [round(a[i]+(b[i]-a[i])*d/l,1) for i in(0,1)]
        d-=l
F={1:([(1053,988),(1063,1000),(1068,1010)],[(1065,975),(1077,991),(1085,1002)],6),
   2:([(1070,1030),(1065,1046),(1057,1053)],[(1092,1036),(1088,1050),(1077,1062),(1073,1065)],7)}
x='';n=1
for f,(i,o,k) in F.items():
    for j in range(k+1):
        a=at(i,j/k);b=at(o,j/k)
        x+=f'<polyline id="stair-{n}" data-layer="stairs" class="rm-s-stair" points="{a[0]:g},{a[1]:g} {b[0]:g},{b[1]:g}"/>\n';n+=1
s=open('out/decor.svg').read()
def put(area,xml):
    global s
    i=s.index(f'<g id="{area}"');j=s.index('</g>',i);s=s[:j]+xml+s[j:]
put('shaft-stairs',x)
D='data-layer="decorations" class="rm-f-paper rm-s-decoration"'
put('north-hall',f'<polygon id="table-1" {D} points="1274,800 1272,806 1283,810 1285,805"/>\n<polygon id="table-2" {D} points="1297,793 1293,796 1299,806 1304,803"/>\n')
put('south-hall','<polyline id="shrine-floor" data-layer="decorations" class="rm-s-decoration" points="1278,1267 1278,1236 1304,1236 1304,1267"/>\n'
 f'<polygon id="shrine-stone" {D} points="1284,1252 1290,1252 1290,1259 1284,1259"/>\n')
open('out/decor.svg','w').write(s)
