import re
p='out/decor.svg'; s=open(p).read()
s=re.sub(r'<path id="stairs-[^>]*/>\n|<use id="drop[^>]*/>\n|<circle id="pillar[^>]*/>\n','',s)
G={}
def f(g,id,ls):
    d=' '.join('M%g,%g L%g,%g'%l for l in ls)
    G.setdefault(g,[]).append(f'<path id="stairs-{id}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
H=lambda x0,x1,ys:[(x0,y,x1,y) for y in ys]
V=lambda y0,y1,xs:[(x,y0,x,y1) for x in xs]
f('north-way','north-way',V(602,614,[775,779,783,787,791])+[(794,614,797,602),(794,614,803,605),(794,614,806,611)]+H(794,806,[617,621,625,629,633]))
f('north-canal','bed-north-west',H(985,990,[909,913,917,921]))
f('canal-ring','bed-north-east',H(1186,1191,[807,811,815,819]))
f('west-canal','bed-west',H(930,935,[1063,1067,1071,1075]))
f('west-canal','bed-south-west',H(1051,1061,[1192,1196,1200]))
f('south-canal','bed-south-east',H(1243,1253,[1104,1108,1112]))
f('fountain-way','fountain-upper',H(730,742,range(1031,1052,4)))
f('fountain-way','fountain-lower',H(730,742,[1000,1004,1008,1012])+[(742,998,730,995),(742,998,731,990),(742,998,735,986),(742,998,741,986)]+V(986,998,[745,749,753,757,761]))
f('great-hall','hall-way',V(1178,1190,range(805,826,4)))
m=lambda ys:[2240-y for y in ys]
for n,(a,b) in {'west':(726,733),'east':(803,810)}.items():
    y=[1092,1096,1102,1106]; f('great-hall','hall-'+n,H(a,b,y+m(y)))
y=[1054,1058,1095,1100,1106,1111]; f('great-hall','hall-middle',H(765,771,y+m(y)))
xs=[734,738,798,802]; f('great-hall','hall-cross',V(1085,1091,xs)+V(1149,1155,xs))
xs=[755,759,777,781]; f('great-hall','hall-basins',V(1068,1076,xs)+V(1164,1172,xs))
y=[1078,1082]; y+=m(y); f('great-hall','hall-low',H(747,754,y)+H(782,789,y))
f('north-way','fountain-exit',V(666,678,[746,750,754,758])+H(730,742,[682,686,690,694]))
f('great-hall','hall-channel',V(1113,1127,[755,759,777,781]))
f('west-canal','end-west-canal',V(1179,1189,[1069,1073]))
f('west-canal','end-bed-west',H(923,933,[1039,1043]))
f('west-canal','end-hall-side',V(1115,1125,[860,864]))
f('north-canal','end-north-canal',H(987,997,[940,944]))
f('canal-ring','end-north-east',H(1179,1189,[783,787]))
G['canal-ring'].append('<path id="stairs-end-ring-south-west" class="rm-s-stair" data-layer="stairs" d="M1115,987 L1125,987 L1125,997 M1115,991 L1121,991 L1121,997"/>')
f('east-canal','end-east-canal',V(923,933,[1311,1315]))
f('south-canal','end-south-canal',V(1115,1125,[1261,1265]))
P=lambda i,x,y:f'<circle id="{i}" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="{x}" cy="{y}" r="6"/>'
G['bed-tunnels']=[P('pillar-east',1056,1056)]; G['west-chamber']=[P('pillar-west',672,1120)]
G['north-way'].append('<use id="drop-fountain" href="#rm-one-way" data-layer="decorations" x="745" y="651" width="112" height="40"/>')
for g,l in G.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda k:k[1]+'\n'.join(l)+'\n',s)
open(p,'w').write(s)
