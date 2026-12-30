import re
p='out/drawing.svg'; s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def d(i,a,b): rep(f'id="{i}" class="rm-s-wall" data-layer="walls" d="{a}"',f'id="{i}" class="rm-s-wall" data-layer="walls" d="{b}"')
d('ledge-t2b204','M784,910 L793,918','M784,910 L793,918 L795,929 L800,933 L808,935 L812,934')
d('ledge-t9f08e','M1299,819 L1296,828 L1290,840 L1288,850 L1289,886','M1299,819 L1296,828 L1290,840 L1288,850 L1289,886 L1290,888')
d('ledge-t04429','M1305,856 L1303,868 L1297,877','M1305,856 L1303,868 L1297,877 L1290,888')
d('ledge-t322de','M701,1235 L701,1243 L698,1245 L699,1246','M701,1235 L701,1243 L698,1245 L699,1249 L703,1253 L709,1253 L715,1257')
d('ledge-t3a3d2','M421,711 L418,709 L413,709','M421,711 L418,709 L413,709 L404,712')
rep('<path id="ledge-t84c0d"','<path id="ledge-30" class="rm-s-wall" data-layer="walls" d="M457,462 L454,471 L453,480 L454,487 L457,493"/>\n<path id="ledge-t84c0d"')
for i in 'wall-t50541 wall-t7103f wall-t39f89 wall-t4e52c wall-tc851e wall-tdf24a'.split():
    s,n=re.subn(f'<path id="{i}"[^>]*/>\n','',s); assert n==1
rep('data-name="Crag of Holla">\n','data-name="Crag of Holla">\n<path id="chain-wall-1" class="rm-s-wall" data-layer="walls" d="M1440,1040 L1483,1040"/>\n<path id="chain-wall-2" class="rm-s-wall" data-layer="walls" d="M1519,1053 L1572,1096"/>\n')
# floor under the Crag and the two ridges: drop their holes
m=re.search(r'<path id="floor-1"[^>]* d="([^"]*)"',s); subs=re.findall(r'M[^M]*',m[1]); keep=[]
for u in subs:
    P=[(int(x),int(y)) for x,y in re.findall(r'(\d+),(\d+)',u)]
    X=[a for a,_ in P];Y=[b for _,b in P]
    if min(X)>=1290 and max(X)<=1572 and min(Y)>=970 and max(Y)<=1108: print('filled',u)
    else: keep.append(u)
print(len(subs),len(keep)); assert len(subs)-len(keep)==6
s=s.replace(m[1],''.join(keep).strip()); open(p,'w').write(s)
