import re,math
from pathlib import Path
B='rm-s-wall_built';N='rm-s-wall'
def P(s): return [tuple(map(int,a.split(','))) for a in s.split()]
W={}  # name: (area,class,points)
def w(n,area,c,s): W[n]=(area,c,P(s))
w('A','west-ring',B,'765,1050 790,1050 790,1043 851,1043 851,922 858,915 938,915 938,941 934,941 934,970')
w('n1','great-hall',N,'934,970 937,974 946,977 960,974 972,975 982,977 986,971')
w('bI','north-corridor',B,'986,971 986,943 1007,922 1043,922 1043,877 918,877 918,870 896,870')
w('bO','north-corridor',B,'896,858 918,858 918,851 1062,851 1069,858 1069,938 1043,938 1043,934 1011,934 998,947 998,971')
w('n2','great-hall',N,'998,971 1002,975 1014,977 1027,976 1030,983 1036,984 1040,977 1052,976 1064,974 1070,978 1073,986')
w('neO','east-corridors',B,'1073,986 1105,986 1126,1007 1126,1043 1178,1043 1178,1006')
w('r1a','round-room-north',N,'1178,1006 1171,1000 1168,991 1171,982 1178,977 1189,976 1196,980 1200,986')
w('eN','east-corridors',B,'1200,986 1280,986')
w('eS','east-corridors',B,'1200,998 1280,998')
w('r1b','round-room-north',N,'1200,998 1196,1003 1190,1006')
w('eR','east-corridors',B,'1190,1006 1190,1043 1194,1043 1194,1069 1126,1069 1126,1169')
w('r2a','round-room-south',N,'1126,1169 1133,1174 1136,1183 1133,1193 1126,1199 1115,1200 1108,1196 1104,1190')
w('sI','south-corridor',B,'1104,1190 1005,1190 1005,1299 1130,1299 1130,1306 1152,1306')
w('sO','south-corridor',B,'1152,1318 1130,1318 1130,1325 986,1325 979,1318 979,1174 986,1174 986,1139')
w('n3','great-hall',N,'986,1139 981,1134 970,1136 960,1138 948,1135 938,1134 934,1139')
w('sw','west-ring',B,'934,1139 934,1171 938,1171 938,1197 858,1197 851,1190 851,1069 790,1069 790,1062 765,1062')
# inner loop: hall, NE, E, round room S, S corridor
w('neI','east-corridors',B,'1073,998 1101,998 1114,1011 1114,1043 1107,1043 1107,1069 1114,1069 1114,1169')
w('r2b','round-room-south',N,'1114,1169 1108,1172 1104,1178')
w('wS','south-corridor',B,'1104,1178 1005,1178 1005,1174 998,1174 998,1139')
w('n4','great-hall',N,'998,1139 1004,1136 1008,1131 1006,1118 1008,1106 1000,1102 999,1096 1002,1092 1009,1091 1008,1082 1012,1075 1020,1072 1032,1074 1043,1071 1050,1075')
w('d1','statue-room',B,'1050,1075 1050,1104')
w('r3','statue-room',N,'1050,1104 1043,1109 1040,1118 1042,1128 1048,1134 1056,1136 1065,1134 1071,1127 1072,1117 1069,1109 1062,1104')
w('d2','statue-room',B,'1062,1104 1062,1075')
w('n5','great-hall',N,'1062,1075 1069,1072 1073,1065 1072,1054 1074,1043 1071,1032 1073,1018 1071,1008 1073,998')
w('i1b','west-ring',B,'910,986 877,986 877,941 922,941 922,972');w('i1n','great-hall',N,'922,972 914,976 910,980 910,986')
w('i2b','west-ring',B,'911,1050 877,1050 877,998 910,998');w('i2n','great-hall',N,'910,998 912,1006 910,1017 911,1025 918,1027 920,1032 918,1037 925,1038 927,1043 923,1048 911,1050')
w('i3b','west-ring',B,'910,1114 877,1114 877,1062 911,1062');w('i3n','great-hall',N,'911,1062 923,1064 927,1069 925,1073 918,1074 920,1079 917,1084 911,1086 910,1095 912,1105 910,1114')
w('i4b','west-ring',B,'922,1139 922,1171 877,1171 877,1126 910,1126');w('i4n','great-hall',N,'910,1126 911,1133 916,1137 922,1139')
def blob(n,x,y,r,k=8):
  pts=[(round(x+r*f*math.cos(a)),round(y+r*f*math.sin(a))) for i in range(k) for a in [2*math.pi*(i+.3)/k] for f in [(1,.88,1.04,.95)[i%4]]]
  W[n]=('great-hall',N,pts+pts[:1])
for i,(x,y,r) in enumerate([(976,1010,6),(960,1056,6),(1003,1055,6),(1036,1030,4),(944,1018,5),(958,1098,5)]): blob('p%d'%i,x,y,r)
def ring(names,extra={}):
  r=[]
  for n in names.split():
    for p in (extra[n] if n in extra else W[n][2]):
      if not r or r[-1]!=p: r.append(p)
  if r[0]==r[-1]: r.pop()
  return r
outer=ring('A n1 bI bO n2 neO r1a eN eS1 r1b eR r2a sI sO n3 sw',{'eS1':W['eS'][2][::-1]})
rings=[outer,ring('neI r2b wS n4 d1 r3 d2 n5'),ring('i1b i1n'),ring('i2b i2n'),ring('i3b i3n'),ring('i4b i4n')]
def area(r): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1]))
rings=[r if (area(r)>0)==(i==0) else r[::-1] for i,r in enumerate(rings)]
d=lambda p,z='':'M'+' L'.join('%d,%d'%q for q in p)+z
# ids of the traced lines each one follows
def dist(p,l):
  m=9e9
  for a,b in zip(l,l[1:]):
    dx,dy=b[0]-a[0],b[1]-a[1];q=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/q)) if q else 0
    m=min(m,math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy))
  return m
ids={}
for m in re.finditer(r'<path id="(wall-t\w+)".*? d="([^"]+)"',Path('walls.svg').read_text()):
  pts=[tuple(map(int,x.split(','))) for x in re.findall(r'\d+,\d+',m[2])]
  s=sorted((sum(dist(p,v[2]) for p in pts)/len(pts),n) for n,v in W.items())
  L=sum(math.dist(a,b) for a,b in zip(pts,pts[1:]))
  if s[0][0]<4.5: ids.setdefault(s[0][1],[]).append((L,m[1]))
  else: print('not used',m[1],s[0])
areas={}
f='rm-f-floor_built'
areas['castle-floor']=['<path id="floor-1" class="%s" data-layer="floor-L0" d="%s"/>'%(f,' '.join(d(r,' Z') for r in rings))]
for i,s in enumerate(['765,1050 688,1050 673,1062 666,1072 666,1088 678,1088 678,1076 691,1062 765,1062']):
  areas.setdefault('ways-on',[]).append('<path id="floor-%d" class="%s" data-layer="context" d="%s"/>'%(i+2,f,d(P(s),' Z')))
k=0
for n,(a,c,p) in W.items():
  t=[x[1] for x in sorted(ids.get(n,[]),reverse=True)]
  if not t: k+=1;t=['wall-%d'%k]
  j=' data-joined="%s"'%' '.join(t[1:]) if t[1:] else ''
  areas.setdefault(a,[]).append('<path id="%s" class="%s" data-layer="walls"%s d="%s"/>'%(t[0],c,j,d(p)))
src=Path('drawing.svg').read_text()
g=''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(a,a.replace('-',' ').title(),'\n'.join(v)) for a,v in areas.items())
Path('out/drawing.svg').write_text(src.replace('</svg>',g+'</svg>'))
