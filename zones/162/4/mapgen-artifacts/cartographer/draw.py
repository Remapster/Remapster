import re
p='out/drawing.svg'; s=open(p).read()
head=s[:s.index('</defs>')+7]
n=[0,0,0]
def F(d,layer='floor-L0'):
    n[0]+=1; return f'<path id="floor-{n[0]}" class="rm-f-floor_built" data-layer="{layer}" d="{d}"/>'
def W(d):
    n[1]+=1; return f'<path id="wall-{n[1]}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
def L(d):
    n[2]+=1; return f'<path id="ledge-{n[2]}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>'
def R(x0,y0,x1,y1): return f'M{x0},{y0} H{x1} V{y1} H{x0} Z'
G=[
('way-to-throne-room','Way to the Throne Room',[F(R(851,924,900,932),'context')]),
('west-hall','West Hall',[
  F('M900,916 H918 V854 H1005 V1002 H918 V940 H900 Z'),
  W('M900,924 V916 H918 V854 H1005 V858'), W('M900,932 V940 H918 V1002 H1005 V998'),
  W('M1005,870 V924'), W('M1005,932 V986'),
  L('M918,916 H980 V854'), L('M918,940 H980 V1002')]),
('north-corridor','North Corridor',[F(R(1005,858,1046,870)),W('M1005,858 H1046'),W('M1005,870 H1046')]),
('south-corridor','South Corridor',[F(R(1005,986,1046,998)),W('M1005,986 H1046'),W('M1005,998 H1046')]),
('north-hall','North Hall',[F(R(1046,790,1130,874)),W('M1046,858 V790 H1130 V874 H1126'),W('M1046,870 V874 H1114')]),
('south-hall','South Hall',[F(R(1046,982,1130,1066)),W('M1046,998 V1066 H1130 V982 H1126'),W('M1046,986 V982 H1114')]),
('east-chamber','East Chamber',[
  F('M1114,874 H1126 V906 H1142 V922 H1152 V934 H1142 V950 H1126 V982 H1114 V950 H1098 V906 H1114 Z'),
  W('M1126,874 V906 H1142 V922 H1152'),W('M1126,982 V950 H1142 V934 H1152'),
  W('M1114,874 V906 H1098 V950 H1114 V982')]),
('way-to-map-3','Way to map 3',[F(R(1152,922,1188,934),'context')]),
('hidden-chamber','Hidden Chamber',[
  F('M1005,924 H1034 V906 H1078 V950 H1034 V932 H1005 Z'),
  W('M1005,924 H1034 V906 H1078 V950 H1034 V932 H1005')]),
]
t=open('walls.svg').read()
ids='t6b77c tdcaac t123e5 ta0a5a t91b92 t924d5 t71549 tad7bc tb1eb5 tf7ffe t20baa tb1408'.split()
st=[F(R(*b)) for b in [(896,858,918,870),(922,1002,934,1024),(1024,794,1046,806),(1114,768,1126,790),(1050,1066,1062,1088),(1130,1050,1152,1062)]]
for i in ids: st.append(re.search(rf'<path id="wall-{i}"[^>]*/>',t)[0].replace(' d="',' data-unreached="1" d="'))
G.append(('sealed-corridors','Sealed corridor ends',st))
open(p,'w').write(head+'\n'+'\n'.join(f'<g id="{a}" data-name="{b}">\n'+'\n'.join(c)+'\n</g>' for a,b,c in G)+'\n</svg>\n')
