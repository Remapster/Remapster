import re
A={k:[] for k in("north-hall","east-hall","south-hall","west-hall","conflux-hall")}
def ln(a,i,n,x1,y1,x2,y2):
    r=lambda v:f"{round(v)}"
    A[a].append(f'<line id="stair-{i}-{n}" class="rm-s-stair" data-layer="stairs" x1="{r(x1)}" y1="{r(y1)}" x2="{r(x2)}" y2="{r(y2)}"/>')
def vs(a,i,x0,x1,y0,y1,top=lambda x:None):
    for n,x in enumerate(range(x0,x1+1,5),1): ln(a,i,n,x,top(x) or y0,x,y1)
def hs(a,i,y0,y1,x0,x1,right=lambda y:None):
    for n,y in enumerate(range(y0,y1+1,5),1): ln(a,i,n,x0,y,right(y) or x1,y)
vs("north-hall","north-end",1088,1130,751,777,lambda x:751+(x-1124)*1.4 if x>1124 else None)
vs("north-hall","north-east",1088,1200,879,905)
vs("south-hall","south-west",958,1073,1263,1289)
vs("south-hall","south-east",1087,1200,1263,1289)
vs("west-hall","west",831,946,1007,1033)
vs("west-hall","west-end",517,562,1007,1033,lambda x:1007+(523-x)*14/9 if x<523 else None)
hs("west-hall","south-west-end",1218,1236,619,645,lambda y:645-(y-1229)*1.3 if y>1229 else None)
hs("east-hall","south-east-end",1346,1382,1387,1413)
def tree(i,x,y,k):
    A["east-hall"].append(f'<use id="tree-{i}" data-layer="decorations" href="#rm-tree" x="{x-22*k:.1f}" y="{y-50*k:.1f}" width="{44*k:.1f}" height="{52*k:.1f}"/>')
tree("north-east",1369,943,.95); tree("west",1283,987,.92); tree("middle",1352,1088,1)
tree("south-1",1361,1207,.92); tree("south-2",1388,1230,.9)
S={"north":"1074,1005 1071,996 1080,981 1089,996 1086,1005","north-east":"1133,1026 1136,1014 1152,1012 1149,1028 1138,1032",
"east":"1159,1078 1167,1075 1182,1084 1167,1093 1159,1090","south-east":"1138,1136 1149,1140 1152,1156 1136,1153 1133,1142",
"south":"1086,1163 1089,1172 1080,1187 1071,1172 1074,1163","south-west":"1027,1142 1024,1153 1008,1156 1011,1140 1022,1136",
"west":"1001,1090 994,1093 978,1084 994,1075 1001,1078"}
for k,p in S.items(): A["conflux-hall"].append(f'<polyline id="spire-{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" points="{p}"/>')
s=open("decor.svg").read()
for k,v in A.items():
    s,n=re.subn(rf'(<g id="{k}"[^>]*>\n)',lambda m:m[1]+"\n".join(v)+"\n",s); assert n==1
open("out/decor.svg","w").write(s)
