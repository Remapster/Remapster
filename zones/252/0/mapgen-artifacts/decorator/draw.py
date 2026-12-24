import re
p='out/decor.svg'; s=open(p).read()
def L(i,x1,y1,x2,y2): return f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="M{x1},{y1} L{x2},{y2}"/>'
def P(i,layer,cls,d): return f'<path id="{i}" class="{cls}" data-layer="{layer}" d="{d}"/>'
box='rm-f-paper rm-s-decoration'
g={}
g['main-cave']=[L(f'stair-main-{k}',x,1013,x,1035) for k,x in enumerate((1114,1119,1124,1129,1134,1139),1)]+[
 L(f'stair-shop-{k}',x,1093,x,1103) for k,x in enumerate((1136,1140,1145),1)]+[
 P('step-landing','decorations','rm-s-detail','M1120,1012 L1120,1005 L1095,1005 L1088,1012 L1088,1036 L1095,1043 L1120,1043 L1120,1036'),
 P('ramp-north','decorations','rm-s-detail','M1165,998 L1165,988 M1178,998 L1178,988'),
 P('ramp-south','decorations','rm-s-detail','M1165,1050 L1165,1061 M1178,1050 L1178,1061')]
g['vault']=[P('vault-counter','decorations',box,'M812,808 L822,808 L822,843 L812,843 Z'),
 '<use id="vault-rock" href="#rm-rock" data-layer="decorations" x="872" y="904" width="28" height="20"/>']
g['quay']=[P('water-quay','water','rm-f-water','M448,1008 L475,1007 L500,990 L526,980 L548,984 L556,993 L575,997 L600,998 L627,996 L678,998 L845,998 L858,996 L870,997 L881,1010 L883,1040 L887,1062 L896,1069 L907,1064 L912,1049 L923,1038 L932,1038 L939,1048 L960,1049 L997,1050 L1003,1057 L1012,1058 L1019,1064 L1019,1119 L1008,1131 L986,1134 L974,1127 L961,1123 L945,1129 L930,1138 L902,1139 L880,1134 L866,1122 L856,1125 L845,1134 L810,1134 L798,1127 L782,1125 L768,1131 L755,1134 L720,1129 L692,1129 L677,1134 L603,1134 L587,1129 L530,1126 L500,1118 L475,1128 L448,1139 Z')]
g['room-515']=[P('bunks','decorations',box,'M1212,956 L1218,956 L1218,992 L1212,992 Z M1212,968 L1218,968 M1212,980 L1218,980')]
g['room-514']=[P('desk','decorations',box,'M1479,1056 L1475,1059 L1475,1066 L1479,1069 Z')]
for k,v in g.items():
    s=re.sub(rf'(<g id="{k}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(v)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
import json
q='out/labels.json';d=json.load(open(q))
e=[l for l in d['labels'] if l['type']=='exit'][0]
e['anchor']['map']=[1037,1274]; e['arrow']={'angle':90.0,'gap':8,'length':84}
e['label'].update(offset=[72,6],align='left',valign='middle',wrap=260)
def lab(i,t,a,text,off,align,note,**k): return dict(id=i,type=t,anchor={'map':a},label={'text':text,'offset':off,'align':align},note=note,**k)
d['labels']=[e,
 lab('vault','region',[858,775.5],'Vault',[0,0],'center','gamemap: printed at (887, 768), across the cave wall there; one type smaller and moved 29 px west to stand inside'),
 lab('quay','water_name',[823,1064],'Quay',[0,0],'center','gamemap: printed at (823, 1064), on the water of the quay'),
 lab('room.buccaneers','building',[1234,966],"Buccaneers' Quarters",[62,-158],'left','gamemap: printed at (1518, 808)',room=515,leader={'points':[[0,-158]],'shape':'elbow','start':'dot'}),
 lab('room.captain','building',[1444,1062],"Captain's Chamber",[40,-126],'left','gamemap: printed at (1687, 936)',room=514,leader={'points':[[0,-126]],'shape':'elbow','start':'dot'})]
json.dump(d,open(q,'w'),indent=1)
