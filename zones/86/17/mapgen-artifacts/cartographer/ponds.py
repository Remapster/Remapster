import re
from shapely.geometry import Polygon
P=lambda s:[tuple(map(int,q.split(','))) for q in s.split()]
D=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
f='out/drawing.svg'; s=open(f).read()
def get(i): return P(' '.join(re.findall(r'\d+,\d+',re.search(r'id="%s"[^>]* d="([^"]*)"'%i,s).group(1))))
def put(i,d):
    global s
    s,n=re.subn(r'(id="%s"[^>]* d=")[^"]*'%i,lambda m:m.group(1)+d,s); assert n==1,i
# new wall points where a shore meets the wall: wall, the point before it, the new point
new=[('wall-tfa745',(1187,1048),(1180,1052)),('wall-t2e566',(1160,1047),(1162,1045)),
 ('wall-tdae83',(914,1056),(916,1056)),('wall-tdae83',(923,1057),(923,1062)),('wall-t65075',(917,1076),(914,1073)),
 ('wall-t0e065',(865,1101),(864,1108)),('wall-t0e065',(863,1112),(858,1115)),('wall-t7a3e3',(842,1110),(846,1106))]
ring=get('floor-1')
def ins(p,a,q):
    p=list(p); p.insert(p.index(a)+1,q); return p
for w,a,q in new:
    put(w,D(ins(get(w),a,q))); ring=ins(ring,a,q)
# F001: softer shores, the ends stay
def swap(ring,t):
    i,j=ring.index(t[0]),ring.index(t[-1]); assert i<j; return ring[:i]+t+ring[j+1:]
ring=swap(ring,P("1099,868 1097,872 1097,877 1099,882 1102,886 1106,888 1110,889 1114,888"))
ring=swap(ring,P("999,891 1003,893 1008,893 1012,891 1016,887 1020,882 1021,878 1020,873 1018,869"))
S={'wall-2':P("1165,1036 1171,1034 1177,1034 1182,1036 1185,1039 1187,1043 1187,1048"),
 'wall-3':P("1162,1045 1166,1046 1170,1048 1174,1051 1180,1052"),
 'wall-4':P("916,1056 915,1060 912,1065 909,1068"),
 'wall-5':P("923,1062 922,1066 919,1070 914,1073"),
 'wall-6':P("852,1101 855,1104 859,1106 864,1108"),
 'wall-7':P("846,1106 849,1110 852,1113 858,1115")}
v=list(S.values())
def arc(a,b):   # along the ring from a to b
    i,j=ring.index(a),ring.index(b); return ring[i:j+1] if i<=j else ring[i:]+ring[:j+1]
def piece(*parts):
    o=[]
    for p in parts:
        for q in p:
            if not o or o[-1]!=q: o.append(q)
    return o[:-1] if o[0]==o[-1] else o
def sh(k,a): p=S[k]; return p if p[0]==a else p[::-1]
E,ES,W,WE,N,FS=S
pc=[
 piece(arc((1165,1036),(914,1073)),sh(WE,(914,1073)),arc((923,1062),(1187,1048)),sh(E,(1187,1048))),
 piece(arc((1180,1052),(1162,1045)),sh(ES,(1162,1045))),
 piece(arc((909,1068),(864,1108)),sh(N,(864,1108)),arc((852,1101),(916,1056)),sh(W,(916,1056))),
 piece(arc((858,1115),(846,1106)),sh(FS,(846,1106)))]
ponds={'east':piece(sh(E,(1165,1036)),arc((1187,1048),(1180,1052)),sh(ES,(1180,1052)),arc((1162,1045),(1165,1036))),
 'south-west':piece(sh(W,(916,1056))[::-1],arc((916,1056),(923,1062)),sh(WE,(923,1062)),arc((914,1073),(909,1068)))if 0 else piece(arc((916,1056),(923,1062)),sh(WE,(923,1062)),arc((914,1073),(909,1068)),sh(W,(909,1068))),
 'far-south-west':piece(arc((864,1108),(858,1115)),sh(FS,(858,1115)),arc((846,1106),(852,1101)),sh(N,(852,1101)))}
tot=Polygon(ring).area
for x in pc+list(ponds.values()): g=Polygon(x); print(g.is_valid,g.area)
print(tot,sum(Polygon(x).area for x in pc+list(ponds.values())))
for k,x in ponds.items(): print(k,D(x)+' Z')
put('floor-1',' '.join(D(x)+' Z' for x in pc))
L='\n'.join(f'<path id="{k}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{D(p)}"/>' for k,p in S.items())
s=s.replace('</g>\n</svg>',L+'\n</g>\n</svg>')
open(f,'w').write(s)
