import re
p="out/drawing.svg";s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a));s=s.replace(a,b)
def setd(i,d,extra=lambda t:t):
    global s
    m=re.search(r'<path id="%s"[^>]*/>'%re.escape(i),s);t=re.sub(r' d="[^"]*"',' d="%s"'%d,m[0]);s=s.replace(m[0],extra(t))
# F001: the ramp and its islet
sub=re.compile(r'M[^MZ]*Z')
def ring(fid,near,new):
    global s
    m=re.search(r'<path id="%s"[^>]*/>'%fid,s);t=m[0]
    hit=[q for q in sub.findall(t) if near in q];assert len(hit)==1,(fid,hit)
    s=s.replace(t,t.replace(hit[0],new));print(fid,hit)
isl="M821,1137 L827,1136 L831,1140 L831,1143 L824,1149 L821,1149 L818,1146 L817,1141"
ring("floor-1","831,1143",isl+"Z")
ring("floor-4","831,1143","M815,1131 "+isl.replace("M","L")+" L811,1135Z")
setd("wall-46",isl)
M=max(int(x) for x in re.findall(r'id="floor-(\d+)"',s));W=max(int(x) for x in re.findall(r'id="wall-(\d+)"',s))
add=[]
def fl(cls,d):
    global M;M+=1;add.append(f'<path id="floor-{M}" class="{cls}" data-layer="floor-L0" d="{d}"/>')
def wl(cls,d,i=None,x=""):
    global W
    if not i: W+=1;i=f"wall-{W}"
    return f'<path id="{i}" class="{cls}" data-layer="walls"{x} d="{d}"/>'
fl("rm-f-floor_built","M811,1135 L815,1131 L821,1137 L817,1141Z")
add+=[wl("rm-s-wall_built","M811,1135 L817,1141"),wl("rm-s-wall_built","M815,1131 L821,1137")]
# F003: small islets
I={"t7a1a8":"M748,1232 L750,1229 L755,1230 L757,1234 L757,1237 L753,1239 L748,1236Z",
"t8546e":"M820,1241 L823,1238 L826,1237 L829,1238 L830,1243 L827,1246 L824,1247 L821,1244Z",
"t5a0d9":"M807,1214 L810,1213 L813,1214 L816,1219 L813,1223 L810,1223 L807,1221Z",
"t91e13":"M836,1169 L839,1166 L842,1165 L845,1168 L844,1174 L838,1175Z",
"tfc6cc":"M852,1169 L855,1169 L858,1170 L860,1174 L856,1182 L851,1179 L849,1177 L849,1172Z",
"ted4c3":"M720,1342 L726,1342 L729,1348 L726,1351 L723,1351 L720,1349 L719,1345Z"}
m=re.search(r'<path id="floor-4"[^>]*/>',s)[0]
s=s.replace(m,m.replace('Z"/>','Z '+" ".join(I.values())+'"/>'))
for k,d in I.items(): fl("rm-f-floor_field",d);add.append(wl("rm-s-wall",d,"wall-"+k,' data-trace="surface"'))
i=s.index("</g>",s.index('<g id="mud-south"'));s=s[:i]+"\n".join(add)+"\n"+s[i:]
# F002: the ways past, along their true bend
O=[(785,975),(766,998),(754,997),(747,992)];N=[(773,975),(761,985),(757,985),(753,982)]
O,N=O[:3],N[:3];O4=O[:3];N4=[(773,975),(761,985),(757,985)]
T=[("floor-33",lambda x,y:(x,y),O,N),("floor-34",lambda x,y:(x+256,1856-y),O,N),("floor-35",lambda x,y:(2112-x,y-192),O,N),("floor-36",lambda x,y:(2432-y,1792-x),O4,N4)]
ends={"floor-33":((785,975),(773,975)),"floor-34":((1041,881),(1029,881)),"floor-35":((1327,783),(1339,783)),"floor-36":((1457,1007),(1457,1018))}
side=[]
for f,t,o,n in T:
    a=[ends[f][0]]+[t(*q) for q in o[1:]];b=[ends[f][1]]+[t(*q) for q in n[1:]]
    j=lambda l:" L".join("%d,%d"%q for q in l)
    setd(f,"M"+j(a+b[::-1])+"Z",lambda x:x.replace("rm-f-floor_field","rm-f-paper"))
    side+=[wl("rm-s-trail","M"+j(a)),wl("rm-s-trail","M"+j(b))]
open("scratch/noside.svg","w").write(s)
i=s.index("</g>",s.index('<g id="stairs-down"'));s=s[:i]+"\n".join(side)+"\n"+s[i:]
open(p,"w").write(s)
