import json
s=open('scratch/draw.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("tr=big(opn(enc&(hz<2.6),1.2),60); L[tr]=TRENCH","tr=big(opn(enc&(hz<2.6),1.2),60); tr=nd.binary_dilation(tr,disk(2))&~(L==TOP); L[tr]=TRENCH")
r("(1251,1237),(1238,1237)","(1251,1226),(1238,1226)")
r("hid=l.intersection(UP); vis=l.difference(UP)","l=l.difference(CX); hid=l.intersection(UP); vis=l.difference(UP)")
r("for (g,cl,t),sg in G.items():","CX=shapely.union_all([p for p,k in zip(S,labs) if k==9]).buffer(-1.5).buffer(3.5,join_style=2)\nfor (g,cl,t),sg in G.items():")
open('scratch/draw.py','w').write(s)
m=open('scratch/mk.py').read()
for a,b in(("1042,858,1072,866","1045,858,1068,866"),("796,1042,804,1068","796,1045,804,1068"),("1108,1052,1134,1060","1109,1052,1131,1060"),("1170,1242,1200,1250","1173,1242,1196,1250"),('id="wall-{n}{i}"','id="wall-5{n}{i}"'),("json.dump","""
o.append(('abbey-hill','<path id="floor-107" class="rm-f-paper" data-layer="floor-L0" d="M1098,1072 L1107,1074 L1113,1084 L1114,1102 L1104,1102 L1104,1084 L1098,1081 Z"/>'))
o.append(('cavern-mouths','<path id="wall-9601" class="rm-s-trail" data-layer="walls" d="M1098,1072 L1107,1074 L1113,1084 L1114,1102"/>'))
o.append(('cavern-mouths','<path id="wall-9602" class="rm-s-trail" data-layer="walls" d="M1098,1081 L1104,1084 L1104,1102"/>'))
json.dump""")): 
    assert m.count(a)==1,a; m=m.replace(a,b)
open('scratch/mk.py','w').write(m)
