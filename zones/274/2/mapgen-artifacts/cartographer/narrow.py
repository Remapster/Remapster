# r0 of 2026-12-31: corridors 18 -> 14 px, chambers 54 -> 48, recess at the west door (F003). Run once on the placed drawing.svg.
import re,runpy
src=open('mapgen-artifacts/build.py').read()
R={}
for m in re.finditer(r"^'([\w-]+)':\('[^']+',(ring|octa|diamond)\((\d+),(\d+)[^)]*\),(\[.*\])\),$",src,re.M):
    k,kind,x,y,c=m[1],m[2],int(m[3]),int(m[4]),eval(m[5])
    ch=[];seg=[];di=None
    if kind=='ring':
        ch=[(x+a,y+b) for a in(0,128) for b in(0,128)]
        seg=[((x,y),(x+128,y)),((x,y+128),(x+128,y+128)),((x,y),(x,y+128)),((x+128,y),(x+128,y+128))]
    elif kind=='octa': ch=[(x,y)]
    else: di=(x,y)
    for l in c: seg+=list(zip(l,l[1:]))
    R[k]=(ch,seg,di)
assert len(R)==13
near=lambda a,b:abs(a-b)<=1
sg=lambda v:1 if v>0 else -1
def mp(k,x,y):
    ch,seg,di=R[k]
    for cx,cy in ch:
        dx,dy=x-cx,y-cy
        for sw in(0,1):
            a,b=(dy,dx) if sw else(dx,dy)
            if near(abs(a),27) and abs(b)<=10:
                a2,b2=24*sg(a),(b if abs(b)<=6 else 7*sg(b))
                return (cx+b2,cy+a2) if sw else(cx+a2,cy+b2)
    if di:
        dx,dy=x-di[0],y-di[1]
        for sw in(0,1):
            a,b=(dy,dx) if sw else(dx,dy)
            if abs(a)==81 and abs(b)==9:
                a,b=83*sg(a),7*sg(b)
                return (di[0]+b,di[1]+a) if sw else(di[0]+a,di[1]+b)
        if max(abs(dx),abs(dy))<=90 and (abs(dx)+abs(dy)<=91): return x,y
    nx,ny=x,y
    for (x1,y1),(x2,y2) in seg:
        if x1==x2 and abs(x-x1)==9 and min(y1,y2)-9<=y<=max(y1,y2)+9: nx=x1+7*sg(x-x1)
        if y1==y2 and abs(y-y1)==9 and min(x1,x2)-9<=x<=max(x1,x2)+9: ny=y1+7*sg(y-y1)
    return nx,ny
s=open('drawing.svg').read()
def grp(m):
    k=m[1]
    if k not in R: return m[0]
    return re.sub(r' d="([^"]+)"',lambda d:' d="'+re.sub(r'(\d+),(\d+)',lambda p:'%d,%d'%mp(k,int(p[1]),int(p[2])),d[1])+'"',m[0])
s=re.sub(r'<g id="([\w-]+)".*?</g>',grp,s,flags=re.S)
def el(i,*subs):
    global s
    m=re.search(r'<path id="%s"[^>]*>'%re.escape(i),s);t=m[0]
    for a,b in subs: assert a in t,(i,a); t=t.replace(a,b)
    s=s.replace(m[0],t)
# the way past the exit in L-8
el('floor-8',('1061','1059'),('1043','1045')); el('wall-t82e6d',('1061','1059')); el('wall-t82e6d.1',('1043','1045')); el('floor-99',('1061','1059'),('1043','1045'))
# F003
el('floor-7',('L521,969 L521,1135','L521,969 L521,1021 L514,1027 L514,1077 L521,1083 L521,1135'))
el('wall-t5c991',('L521,1046','L521,1021 L514,1027 L514,1046'))
el('wall-t36855',('M521,1058','M514,1058 L514,1077 L521,1083'))
for i in('floor-21','wall-tfb7e8'): el(i,('521,','514,'),('516,','509,'))
open('out/drawing.svg','w').write(s)
