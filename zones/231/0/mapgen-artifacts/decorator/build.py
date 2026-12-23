import json,re
def P(s): return "M"+" L".join(s.split())
W='<path id="%s" data-layer="water" class="rm-f-water_city" d="%s Z"/>'
G='<path id="%s" data-layer="landmarks" class="rm-s-building rm-f-building" d="%s Z"/>'
O='<path id="%s" data-layer="landmarks" class="%s" d="%s"/>'
K='<path id="%s" data-layer="decorations" class="%s" d="%s"/>'
A={k:[] for k in ["labormans-way","carpenters-hall","blacksmiths-hall","west-gardens","parade-ground","moat","cathedral"]}
def w(a,i,p): A[a].append(W%(i,P(p)))
def g(a,i,p): A[a].append(G%(i,P(p)))
def o(a,i,p,c="rm-s-detail"): A[a].append(O%(i,c,P(p)))
def k(a,i,p,c="rm-s-decoration"): A[a].append(K%(i,c,P(p)))
L="labormans-way"
w(L,"water.channel-north","678,435 710,403 768,461 781,461 781,486 755,486 730,512 730,525 691,525 691,486 678,474")
w(L,"water.channel-mid","691,563 730,563 730,602 704,602 691,589")
w(L,"water.channel-yard-n","693,627 717,627 717,672 704,685 693,685")
w(L,"water.channel-yard-s","693,710 704,710 717,723 717,768 693,768")
w(L,"water.channel-east","858,397 877,416 858,435 858,448 845,461 845,486 858,499 858,538 890,570 890,595 858,627 858,782 880,804 880,820 819,883 774,838 832,781 832,614 864,582 832,550 832,499 819,486 806,486 806,461 819,461 832,448 832,422")
g(L,"statue.north-east","725,342 747,320 760,343 743,361")
g(L,"statue.north-west","678,422 672,399 688,381 702,402")
g(L,"statue.yard-n","666,653 681,638 693,638 693,667 666,667")
g(L,"statue.yard-s","666,728 693,728 693,756 680,756 666,742")
o("carpenters-hall","hall-wing.carpenters","668,291 687,271 722,305")
o("blacksmiths-hall","hall-wing.blacksmiths","592,669 592,640 640,640")
w("west-gardens","water.pool","819,934 915,838 960,883 960,973 909,973 896,986 870,986")
a="west-gardens"
k(a,"kerb.pool-lawn","754,861 754,871 780,871 780,908 793,934 793,948 858,1011 909,1011 922,998 935,998 954,1011 973,1011")
k(a,"kerb.inn-lawn","691,934 756,934 806,985 794,997")
k(a,"kerb.inn-south","808,1010 820,998 859,1037 868,1037 868,1048")
k(a,"kerb.shop-lawn","894,1048 894,1037 909,1037 922,1023 935,1023 954,1037 1126,1037 1141,1050 1133,1066 1127,1091 1093,1091")
k(a,"trellis.shop","894,1048 901,1042 911,1042 919,1050 919,1062")
k(a,"arch.west","973,1011 973,1062","rm-s-trail")
k(a,"arch.east","986,1011 986,1062","rm-s-trail")
a="parade-ground"
k(a,"kerb.north-west","986,1011 1127,1011 1148,1035 1165,1019 1190,1006 1190,896")
k(a,"kerb.north-east","1242,896 1242,1006 1267,1019 1285,1037 1298,1063 1357,1063 1440,980 1434,973")
k(a,"kerb.west","1093,1110 1127,1112 1135,1132 1153,1152 1124,1185")
k(a,"kerb.south-west","1137,1198 1178,1163 1192,1170 1192,1311")
k(a,"kerb.south-east","1295,1198 1254,1163 1240,1170 1240,1311")
k(a,"kerb.south","1308,1185 1279,1152 1297,1132 1305,1112 1383,1112 1453,1184")
k(a,"kerb.east","1485,1024 1479,1018 1420,1076 1420,1101 1478,1158")
k(a,"kerb.fountain-square","1192,1036 1240,1036 1255,1051 1255,1125 1240,1140 1192,1140 1177,1125 1177,1051 1192,1036")
A[a].append('<rect id="fountain" data-layer="landmarks" class="rm-s-building rm-f-water" x="1202" y="1062" width="28" height="54" rx="13" ry="13"/>')
for i,x in enumerate((1130,1158,1274,1302)): o(a,"gate-tower.%d"%(i+1),f"{x},1303 {x},1332","rm-s-building")
w("moat","water.moat-west","1024,960 1024,825 1069,825 1069,832 1082,832 1082,821 1134,768 1146,768 1146,794 1152,794 1158,801 1171,801 1178,794 1184,794 1184,768 1203,768 1203,793 1190,793 1190,896 1165,896 1101,960")
w("moat","water.moat-east","1229,768 1248,768 1248,794 1254,794 1261,801 1274,801 1280,794 1286,794 1286,768 1304,768 1358,811 1358,822 1371,822 1371,812 1421,772 1421,643 1472,592 1610,592 1792,774 1792,1024 1728,1088 1612,1088 1511,1190 1478,1158 1510,1126 1485,1101 1485,1024 1523,986 1523,960 1565,918 1571,918 1648,995 1709,934 1640,864 1738,765 1693,720 1594,820 1526,753 1467,812 1535,880 1535,897 1498,934 1472,934 1434,973 1344,973 1267,896 1242,896 1242,793 1229,793")
A["cathedral"].append('<path id="cathedral.block" data-layer="landmarks" class="rm-f-building" d="%s Z"/>'%P("1535,897 1535,880 1467,812 1526,753 1594,820 1693,720 1738,765 1640,864 1709,934 1648,995 1571,918 1597,890 1567,861"))
B="rm-s-building"
o("cathedral","cathedral.outline-w","1535,897 1535,880 1467,812 1526,753 1594,820 1693,720 1738,765 1640,864 1709,934 1648,995 1571,918",B)
o("cathedral","cathedral.hall-w","1535,897 1567,861 1530,822 1538,815",B)
o("cathedral","cathedral.hall-s","1571,918 1597,890 1637,927 1668,893",B)
o("cathedral","cathedral.hall-n","1543,810 1565,792",B)
o("cathedral","cathedral.pier-n","1594,820 1606,832",B)
o("cathedral","cathedral.pier-s","1628,853 1640,864",B)
o("cathedral","cathedral.stair-n","1565,818 1583,838 1593,829",B)
o("cathedral","cathedral.stair-s","1617,869 1640,892",B)
o("cathedral","cathedral.room-359","1543,810 1557,797 1530,770 1482,818 1534,870 1555,848 1530,823 1538,816")
o("cathedral","cathedral.room-360","1611,838 1598,824 1652,770 1688,806 1634,860 1620,846")
o("cathedral","cathedral.room-361","1637,829 1640,832 1608,865 1582,865 1574,857 1587,844 1584,840 1616,808 1629,821")
s=open("decor.svg").read()
for a,l in A.items():
    s,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m[1]+"\n".join(l)+"\n",s); assert n==1,a
open("out/decor.svg","w").write(s)

d=json.load(open("out/labels.json"));old={l["id"]:l for l in d["labels"] if l["id"].startswith("exit.") and "chateau" not in l["id"]}
def ex(i,arrow,off,align,valign,wrap,note,**kw):
    l=old["exit."+i]; l["arrow"].update(arrow); l["label"].update(offset=off,align=align,valign=valign,wrap=wrap); l["note"]=note
    l["label"].update(kw); return l
Z="zone: the exit's zone name (exits.json); "
R=[ex("zone_line:z6f8",dict(gap=22,length=64),[-104,-3],"right","middle",320,"gamemap: printed at (225, 868), 'Watchtower'",text="Watchtower"),
ex("zone_line:z6f2",dict(gap=84,length=64),[-140,-62],"right","middle",170,Z+"gamemap: printed at (217, 1100); lifted above the grid line at y 1088"),
ex("zone_line:z6f6",dict(gap=50,length=84),[71,-222],"left","middle",400,Z+"gamemap: printed at (1034, 178); lifted off the grid line at y 192",text="Port\nSan d'Oria"),
ex("zone_line:z6f0",dict(gap=80,length=52),[-92,204],"left","middle",400,Z+"gamemap: printed at (1265, 1554); lifted off the grid line at y 1600",text="Southern\nSan d'Oria"),
ex("residential:zmr2",dict(gap=22,length=84),[46,-91],"left","middle",300,"exits: Residential Area; gamemap: printed at (1823, 1180); lifted off the grid line at y 1216")]
c=old["exit.zone_line:z6fa"]; c.pop("arrow",None); c.pop("comment",None); c["label"].pop("sub",None)
c["label"].update(offset=[231,-235],align="left",valign="middle",wrap=400)
c["leader"]={"points":[[189,-235]],"shape":"elbow","start":"dot"}
c["note"]=Z+"gamemap: printed at (1258, 364) as Carpenters' Landing, with a leader and no arrow"
R.append(c)
R.append({"id":"exit.chateau","type":"exit","style":"label.exit.city","anchor":{"map":[1216,723]},"arrow":{"angle":270,"gap":18,"length":84},"label":{"text":"Chateau d'Oraguille","offset":[0,-211],"align":"center","valign":"middle","wrap":320},"link":{"zone":233},"note":"gamemap: printed at (1186, 509); centred over its arrow"})
def b(i,t,an,at,al,pts,note,room=None,ty="building",**lab):
    l={"id":i,"type":ty,"anchor":{"map":an},"label":{"text":t,"offset":[at[0]-an[0],at[1]-an[1]],"align":al,"valign":"middle",**lab}}
    if room:l["room"]=room
    if pts:l["leader"]={"points":[[x-an[0],y-an[1]] for x,y in pts],"shape":"elbow","start":"dot"}
    l["note"]="gamemap: printed at "+note; R.append(l)
b("shop.carpenters","Carpenters' Guild",[657,320],[479,166],"right",[(503,166)],"(316, 186); lifted off the grid line at y 192",350)
b("shop.armoury","Royal Armoury",[614,552],[446,420],"right",[(482,420)],"(303, 418)",355)
b("shop.blacksmiths","Blacksmiths' Guild",[608,697],[434,554],"right",[(465,554)],"(275, 554)",351)
b("shop.inn","Phoenix Perch Inn",[741,1046],[670,1244],"right",[(741,1244)],"(494, 1242)",353)
b("shop.justi","Justi's Furniture",[904,1076],[820,1316],"right",[(904,1316)],"(673, 1322)",354)
b("consulate.windurst","Consulate of Windurst",[994,1110],[920,1408],"right",[(994,1408)],"(706, 1406)",356)
b("consulate.jeuno","Consulate of Jeuno",[1064,1254],[996,1498],"right",[(1064,1498)],"(814, 1494)",358)
b("consulate.bastok","Consulate of Bastok",[1368,1254],[1440,1408],"left",[(1368,1408)],"(1631, 1406)",357)
b("building.cathedral","Cathedral",[1702,781],[1756,516],"center",[(1756,781)],"(1749, 516)")
b("water.moat","Moat",[1534,644],[1534,644],"center",None,"(1534, 644)",ty="water_name")
b("place.drawbridge","Drawbridge",[1216,860],[1262,860],"left",None,"(1216, 854), across the bridge's walls; moved east of the bridge",ty="place")
b("place.parade","Parade Ground",[1094,990],[1094,990],"center",None,"(1224, 1009), over the kerbs; two types smaller to fit on the lawn beside, where place and region touch the kerb",ty="door")
b("place.laborman","Laborman's Way",[822,678],[878,678],"left",[(860,678)],"(882, 684), over the channel; moved just east of it",ty="place")
R[-1]["leader"]["shape"]="straight"; R[-1]["leader"]["points"]=[]
b("place.ranperre","Ranperre Gate",[480,1076],[480,1076],"center",None,"(552, 1074), across the square's wall; turned to fit inside the square",ty="place",rotate=90)
d["labels"]=R; json.dump(d,open("out/labels.json","w"),indent=1,ensure_ascii=False)
