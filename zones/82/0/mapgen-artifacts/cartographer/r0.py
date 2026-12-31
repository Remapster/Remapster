import re
p='out/drawing.svg'; s=open(p).read()
def tag(i): 
    m=re.findall(r'<path id="%s"[^>]*/>\n'%i,s); assert len(m)==1,i; return m[0]
def pts(i): return re.findall(r'\d+,\d+',re.search(r' d="([^"]*)"',tag(i)).group(1))
for i in ('ledge-314','ledge-315'): s=s.replace(tag(i),'')
new=''.join(f'<path id="{i}" data-layer="walls" class="rm-s-wall" d="M{" L".join(q.split())}"/>\n' for i,q in (
 ('ledge-326','1262,1270 1263,1276 1263,1284 1261,1291 1260,1297 1259,1303'),
 ('ledge-327','1297,1271 1296,1276 1296,1284 1298,1289 1299,1292')))
assert 'ledge-326' not in s
t=tag('ledge-325'); s=s.replace(t,t+new)
f=tag('floor-1'); subs=re.search(r' d="([^"]*)"',f).group(1).split('M')[1:]
subs=[re.findall(r'\d+,\d+',x) for x in subs]
def cut(k,a,b,new):
    "outline k: keep up to a, then new, then on from b"
    q=subs[k]; assert q.count(a)==1 and q.count(b)==1,(a,b); i,j=q.index(a),q.index(b); assert i<j
    print(k,a,b,'drops',j-i-1); subs[k]=q[:i+1]+new+q[j:]
east=pts('ledge-ta08ec')+pts('ledge-3')[1:]
south=pts('ledge-t8a06a')+pts('ledge-tc9679')[1:]+pts('ledge-t9022c')[1:]+pts('ledge-1')[1:]
l=pts('ledge-301'); h=[k for k,q in enumerate(subs) if q[0]=='842,991'][0]
cut(0,'756,1002','793,1068',l[1:-1])            # F-8
cut(0,'802,1110','663,1309',east)               # E-8 to F-10
cut(0,'899,1225','950,1313',south)              # G-9 to H-10
cut(h,'1043,1038','942,1107',pts('ledge-2')[::-1][1:-1])  # H-9
s=s.replace(f,re.sub(r' d="[^"]*"',' d="'+' '.join('M'+' L'.join(q)+' Z' for q in subs)+'"',f))
open(p,'w').write(s)
