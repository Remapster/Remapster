import re,json
p='out/drawing.svg'; s=open(p).read()
W='rm-s-wall_built'
mir=lambda q:[(1792-x,y) for x,y in q]
d=lambda q,k,z='':'M'+' L'.join(f'{x+k},{y}' for x,y in q)+z
L=[(886,1168),(866,1168),(866,1263),(854,1263),(842,1284),(861,1295)]
w=[(855,1304),(837,1293),(824,1315),(842,1347),(861,1336)]
sw=[(865,1345),(847,1356),(865,1387),(891,1387),(891,1366)]
main=L[1:]+[(867,1284),(882,1272)]
main=main+mir(main)[::-1]
fw=w+[(849,1315)]; fs=sw+[(877,1366)]
ids={}
nw=110; nf=50
for area,k,fl,tr,pit in (('teleporter-west',0,'floor-42','wall-tbb809','wall-46'),('teleporter-east',256,'floor-43','wall-tf48f5','wall-47')):
    def setd(i,dd):
        global s
        s,n=re.subn(r'(<path id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+dd,s); assert n==1,i
    setd(fl,d(main,k,' Z')); s=re.sub(r'(<path id="%s"[^>]*?) fill-rule="evenodd"'%fl,r'\1',s)
    left,right=(L,mir(L))
    setd(tr,d(left,k))
    F=[];X=[]
    for q in (fw,mir(fw),fs,mir(fs)):
        F.append(f'<path id="floor-{nf}" data-layer="floor-L0" class="rm-f-floor_built" d="{d(q,k," Z")}"/>'); nf+=1
    X.append(f'<path id="wall-{nw}" data-layer="walls" class="{W}" d="{d(right,k)}"/>'); nw+=1
    for q in (w,mir(w),sw,mir(sw)):
        X.append(f'<path id="wall-{nw}" data-layer="walls" class="{W}" data-unreached="1" d="{d(q,k)}"/>'); nw+=1
    s=re.sub(r'(<path id="%s"[^>]*/>\n)'%fl,lambda m:m.group(1)+'\n'.join(F)+'\n',s)
    s=re.sub(r'(<path id="%s"[^>]*/>\n)'%tr,lambda m:m.group(1)+'\n'.join(X)+'\n',s)
open(p,'w').write(s)
