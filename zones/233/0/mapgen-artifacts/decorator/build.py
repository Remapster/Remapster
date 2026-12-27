import json,re,subprocess
src=subprocess.run(["git","show","27aa60f:./out/decor.svg"],capture_output=True,text=True).stdout or open("decor.svg").read()
G={}
def add(a,s): G.setdefault(a,[]).append(s)
def P(a,i,layer,cls,d): add(a,f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>')
n=0
def stair(a,x0,y0,x1,y1):
    global n; n+=1; P(a,f"stair-{n}","stairs","rm-s-stair",f"M{x0},{y0} L{x1},{y1}")
D="decorations"; L="rm-s-decoration"; V="rm-f-vegetation"
bed="M752,899 L783,898 L818,894 L831,895 L832,923"
inner="M807,923 L807,912 L803,907 L790,909 L781,918 L782,940 L775,948 L762,957 L753,958 L745,955 L744,943 L747,933 L746,920 L743,907 L752,899 L783,898 L818,894 L831,895 L832,923"
P("garden","garden.beds",D,V,"M731.5,884.5 L843.5,884.5 L843.5,945.5 L833.5,945.5 L833.5,923 "+" ".join("L"+p.lstrip("ML") for p in reversed(inner.split()))+" L804.5,923 L804.5,945.5 L778.5,945.5 L778.5,971.5 L731.5,971.5 Z")
P("garden","garden.path-edge",D,L,inner)
P("garden","garden.basin",D,"rm-f-paper rm-s-decoration","M744,946 L750,946 L757,953 L757,957 L753,958 L745,955 Z")
C="central-garden"
P(C,"lawn.nw",D,V,"M910.5,945.5 L956.5,945.5 L956.5,970 L953,973 L950,976.5 L910.5,976.5 Z")
P(C,"lawn.sw",D,V,"M910.5,995.5 L950,995.5 L953,999 L956.5,1002 L956.5,1025.5 L910.5,1025.5 Z")
P(C,"lawn.east",D,V,"M975.5,945.5 L1025.5,945.5 L1025.5,1025.5 L975.5,1025.5 L975.5,1002 L979,999 L983,993 L984,986 L983,979 L979,973 L975.5,970 Z")
P(C,"lawn.nw-edge",D,L,"M958,958 L958,970 L953,973 L950,978 L922,978")
P(C,"lawn.sw-edge",D,L,"M922,994 L950,994 L953,999 L958,1002 L958,1013")
P(C,"lawn.east-edge",D,L,"M974,958 L974,970 L979,973 L983,979 L984,986 L983,993 L979,999 L974,1002 L974,1013")
P(C,"beds.nw-edge",D,L,"M922,944 L922,978"); P(C,"beds.sw-edge",D,L,"M922,994 L922,1027")
P(C,"fountain","landmarks","rm-f-paper rm-s-building","M966,979 L971,981 L973,986 L971,991 L966,993 L961,991 L959,986 L961,981 Z")
add(C,'<circle id="fountain.inner" data-layer="landmarks" class="rm-s-decoration" cx="966" cy="986" r="2"/>')
for y in(947,951,955,1016,1020,1024): stair(C,958,y,974,y)
for x in(912,916,920): stair(C,x,978,x,994)
W="garden-way"
for y in(923,927,931,969,973): stair(W,806,y,832,y)
for x,y in((806,980),(806,988),(806,998),(817,998),(826,998)):
    r=((832-x)**2+(y-973)**2)**.5; k=5/r; stair(W,round(832+(x-832)*k),round(973+(y-973)*k),x,y)
for y in(1070,1076,1082,1088): stair("west-corridor",1026,y,1047,y)
A="audience-chamber"
for y in(918,922,1049,1053): stair(C,962,y,971,y)
P(A,"throne.dais","landmarks",L,"M1077,1005 L1077,1022 L1082,1030 L1094,1030 L1099,1022 L1099,1005")
P(A,"throne","landmarks","rm-f-paper rm-s-building","M1085,1009 L1091,1009 L1091,1014 L1085,1014 Z")
for y in(1051,1056,1061): stair(A,1078,y,1098,y)
H="great-hall"
for y in(1126,1130,1134,1138): stair(H,1078,y,1098,y)
for s,x in(("west",1058),("east",1118)):
    P(H,f"gallery.{s}-n",D,L,f"M{x},1101 L{x},1153"); P(H,f"gallery.{s}-s",D,L,f"M{x},1177 L{x},1203")
O="cellar-way"
for x in(1187,1192,1197,1202,1206): stair(O,x,1104,x,1125)
for x in(1154,1159,1164,1187,1192,1197,1202): stair(O,x,1066,x,1085)
for a,b,x,y in((1217,1086,1227,1066),(1218,1087,1233,1070),(1219,1088,1238,1076),(1219,1101,1238,1112),(1218,1102,1233,1119),(1217,1103,1227,1125)): stair(O,a,b,x,y)
P("room-372","quarters.west-gallery",D,L,"M1002,1145 L978,1145 L978,1203")
P("room-371","quarters.east-gallery",D,L,"M1174,1145 L1198,1145 L1198,1203")
for a,v in G.items(): src=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+"\n".join(v)+"\n",src,count=1)
open("out/decor.svg","w").write(src)
lab=json.load(open("out/labels.json")); ex=next(l for l in lab["labels"] if l["id"]=="exit.zone_line:z6h2")
ex["anchor"]={"map":[1184,1075]}; ex["arrow"]={"angle":180.0,"gap":0,"length":48}
ex["label"]={"text":"Bostaunieux Oubliette","align":"left","valign":"middle","offset":[-48,-39],"wrap":600}
ex["note"]="exits: exits.json z6h2 (not on the game map); moved off the Audience Chamber to the paper above its way, arrow on the way itself"
def lb(i,t,text,a,off,al,pts,note,**k):
    d={"id":i,"type":t,"anchor":{"map":a},"label":{"text":text,"offset":off,"align":al,"valign":"middle"},"note":note}
    if pts is not None: d["leader"]={"points":pts,"shape":"straight","start":"dot"}
    d.update(k); return d
R="I D'Oraguille's Room"
out=[ex,
lb("exit.northern-san-doria","exit","Northern San d'Oria",[1088,1237],[0,168],"center",None,"gamemap: printed at (1089, 1405); zone id from the marker in features.geojson; not in exits.json, see handoff south-exit-label",style="label.exit.city",link={"zone":231},arrow={"angle":90.0,"gap":4,"length":84}),
lb("room.trion","building","Prince Royal Trion\n"+R,[966,884],[85,-244],"center",[],"gamemap: printed at (1051, 657)",room=374),
lb("place.central-garden","place","Central Garden",[938,961],[-191,-157],"right",[[-138,-157]],"gamemap: printed at (589, 811)"),
lb("place.audience-chamber","place","Audience Chamber",[1100,1040],[190,-169],"left",[[150,-169]],"gamemap: printed at (1485, 871)"),
lb("place.great-hall","place","Great Hall",[1103,1178],[65,94],"left",[[30,94]],"gamemap: printed at (1395, 998); moved south of the hall: from there its leader would cross the way to the Oubliette and four walls (N-11)"),
lb("room.pieuje","building","Prince Regent Pieuje\n"+R,[966,1088],[-160,-52],"right",[],"gamemap: printed at (591, 1088); moved up, the grid line at y 1088 runs through it there",room=375),
lb("room.royal-knights","building","Royal Knights' Quarters",[1002,1180],[-136,0],"right",[],"gamemap: printed at (621, 1195)",room=372),
lb("room.temple-knights","building","Temple Knights' Quarters",[1174,1180],[110,0],"left",[],"gamemap: printed at (1546, 1196)",room=371)]
json.dump({"units":"px","labels":out},open("out/labels.json","w"),indent=1,ensure_ascii=False)
