import json,re
S='out/decor.svg'; s=open(S).read()
s=re.sub(r'(<g id="[^"]+" data-name="[^"]+">\n).*?(</g>)',r'\1\2',s,flags=re.S)
G={}
def add(a,x): G.setdefault(a,[]).append(x)
d=open('drawing.svg').read()
def pts(i):
    p=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,d).group(1)
    return [tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',p)]
ring=pts('wall-t074e8')+pts('wall-13')[1:]+pts('wall-tb584a')[1:]+pts('wall-14')[1:]+[(1088,1206),(1062,1190),(1020,1190)]
add('coast','<path id="water-harbour" data-layer="water" class="rm-f-water" d="M'+' L'.join('%d,%d'%p for p in ring)+' Z"/>')
B='class="rm-f-paper rm-s-building"'
add('harbour-square','<path id="travel-agency" data-layer="landmarks" class="rm-f-building rm-s-building" d="M1137,1144 L1166,1144 L1166,1148 Q1174,1150 1174,1157 Q1174,1164 1166,1166 L1166,1171 L1137,1171 L1137,1166 Q1129,1164 1129,1157 Q1129,1150 1137,1148 Z"/>')
add('harbour-square','<path id="travel-agency-ends" data-layer="landmarks" class="rm-s-building" d="M1137,1148 L1137,1166 M1166,1148 L1166,1166"/>')
add('jetty','<path id="boat" data-layer="landmarks" %s d="M982,1173 L991,1173 Q994,1173 994,1177 L994,1198 Q993,1206 986,1206 Q979,1206 979,1198 L979,1177 Q979,1173 982,1173 Z"/>'%B)
add('jetty','<path id="boat-deck" data-layer="landmarks" class="rm-s-detail" d="M980,1187 L993,1187"/>')
add('north-road','<path id="main-gate" data-layer="landmarks" class="rm-s-building" d="M1000,909 L1016,909 M1032,909 L1048,909"/>')
D='data-layer="decorations" class="rm-f-paper rm-s-decoration"'
for i,y in enumerate((1188,1196,1204),1):
    add('boat-yard',f'<path id="rowing-boat-{i}" {D} d="M1015,{y} Q1024,{y-5} 1034,{y} Q1024,{y+5} 1015,{y} Z"/>')
add('harbour-square',f'<path id="crates-1" {D} d="M1132,1202 L1145,1202 L1145,1208 L1132,1208 Z"/>')
add('harbour-square',f'<path id="crates-2" {D} d="M1150,1201 L1162,1201 L1162,1207 L1150,1207 Z"/>')
def fl(a,i,lines):
    for k,(x,y,X,Y) in enumerate(lines,1):
        add(a,f'<path id="stair-{i}-{k}" data-layer="stairs" class="rm-s-stair" d="M{x},{y} L{X},{Y}"/>')
fl('west-stair','north',[(x,y,x,985) for x,y in ((978,956),(983,955),(988,954),(993,954),(997,956))])
fl('west-stair','west',[((948 if y<1036 else 947),y,(974 if y<1012 or y>1040 else 975),y) for y in range(1001,1047,5)])
fl('bridge','road',[(999,y,1049,y) for y in range(1067,1087,5)])
fl('governors-terrace','upper',[(x,1102,x,1127) for x in range(834,881,5)])
fl('west-terrace','middle',[(899,y,913,y) for y in range(1141,1187,5)])
fl('quay','quay',[(935,y,959,y) for y in range(1181,1205,5)])
fl('east-terrace','east',[(1157,y,1177,y) for y in range(1052,1098,5)])
fl('boat-yard','yard',[(x,1159,x,1202) for x in range(1091,1114,5)])
for a,l in G.items():
    s=re.sub(r'(<g id="%s" data-name="[^"]+">\n)'%a,lambda m:m.group(1)+'\n'.join(l)+'\n',s)
open(S,'w').write(s)
def L(id,typ,text,at,anchor,bends,align,pr,room=None,src='',**k):
    e={"id":id,"type":typ,"anchor":{"map":list(anchor)},"label":{"text":text,"offset":[at[0]-anchor[0],at[1]-anchor[1]],"align":align,"valign":"middle",**k},"note":f"gamemap: printed at ({pr[0]}, {pr[1]}){src}"}
    if room: e["room"]=room
    if bends is not None: e["leader"]={"points":[[x-anchor[0],y-anchor[1]] for x,y in bends],"shape":"straight","start":"dot"}
    return e
f=json.load(open('out/labels.json')); ex=[l for l in f['labels'] if l['type']=='exit'][0]
ex['anchor']={"map":[922,687]}; ex['arrow']={"angle":180.0,"gap":12,"length":70}
ex['label']={"text":"Buburimu Peninsula","align":"right","valign":"middle","offset":[-108,-14]}
f['labels']=[ex,
 L('gate.main','place','Main Gate',(1090,884),(1040,909),None,'left',(1206,884)),
 L('shop.goldsmiths',"building","Goldsmiths' Guild Salesroom",(800,896),(905,1046),[(830,896)],'right',(628,840),488,"; moved down between two grid lines",wrap=360),
 L('shop.orlando',"building","Orlando's Antiques",(776,1022),(910,1085),[(880,1072),(800,1022)],'right',(468,1000),490,wrap=230),
 L('house.governor',"building","Governor's House",(720,1130),(774,1180),[(740,1130)],'right',(370,1120),487),
 L('shop.blacksmiths',"building","Blacksmiths' Guild Salesroom",(740,1280),(822,1180),[(762,1280)],'right',(470,1280),489,wrap=380),
 L('warehouse',"building","Warehouse",(696,1388),(870,1186),[(870,1238),(720,1388)],'right',(510,1452)),
 L('inn.sailors-stay',"building","Sailors' Stay",(1350,926),(1090,1006),[(1190,926)],'left',(1484,935),491),
 L('agency.sea-travel',"building","Sea Travel Agency",(1300,1262),(1157,1158),[(1255,1262)],'left',(1500,1256)),
]
json.dump(f,open('out/labels.json','w'),indent=1)
