import re,json
p='out/drawing.svg'; s=open(p).read()
def one(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
def pts(d): return [tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
def area(q): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
def ring(q): return 'M'+' L'.join('%d,%d'%a for a in q)+' Z'
for i in (76,77,78,79,80,81,240,242):
    one(f'<path id="wall-{i}" class="rm-s-wall" data-layer="walls" data-pit="1" ',f'<path id="wall-{i}" class="rm-s-wall" data-layer="walls" ')
A=[(1160,1095),(1156,1094),(1153,1097),(1153,1104),(1155,1108),(1159,1108),(1161,1106),(1161,1099)]
B=[(x+160,y+288) for x,y in A]
# cave floors and dashed sides end on the ponds' cave side
one('d="M1155,1102 L1160,1104 L1162,1111 L1155,1111','d="M1161,1099 L1161,1106 L1162,1111 L1155,1111')
one('L1163,1096 L1158,1097 Z M1167','L1163,1096 L1160,1095 Z M1167')
one('M1317,1384 L1315,1390 L1320,1393 L1322,1400 L1315,1400 L1315,1403','M1320,1383 L1321,1387 L1321,1394 L1322,1400 L1315,1400 L1315,1403')
one('L1162,1111 L1160,1104 L1155,1102 L1158,1097 L1163,1096 L1163,1086','L1162,1111 L1161,1106 M1160,1095 L1163,1096 L1163,1086')
one('L1322,1400 L1320,1393 L1315,1390 L1317,1384 L1323,1383 L1325,1373','L1322,1400 L1321,1394 M1320,1383 L1323,1383 L1325,1373')
# split the two dashed sides into lines of their own
for i,n in ((57,243),(239,244)):
    assert f'"wall-{n}"' not in s
    t=re.search(rf'<path id="wall-{i}" [^>]*/>',s)[0]
    h,d=t.split(' d="'); a,b=d[:-3].split(' M')
    s=s.replace(t,f'{h} d="{a}"/>\n'+h.replace(f'wall-{i}"',f'wall-{n}"')+f' d="M{b}"/>')
# the ponds, and their holes in the clearing's floor
last=re.search(r'<path id="wall-240" [^>]*/>',s)[0]
s=s.replace(last,last+''.join(f'\n<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d="{ring(q)}"/>' for n,q in ((245,A),(246,B))))
f=re.search(r'<path id="floor-1" [^>]*/>',s)[0]
outer=area(pts(re.search(r'M[^M]*',f.split(' d="')[1])[0]))
w=pts(re.search(r'<path id="wall-242"[^>]* d="([^"]*)"',s)[1])
g=f
for q in (A,B,w):
    q=q if area(q)*outer<0 else q[::-1]
    g=g.replace('"/>',' '+ring(q)+'"/>')
s=s.replace(f,g)
open(p,'w').write(s)
