import json
R='./'
p=R+'scratch/build.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("main=coast+gw[1:]","rim=P('1067,1108 1073,1098 1084,1096 1102,1094 1122,1098 1129,1098 1131,1088 1132,1072 1139,1066 1158,1065 1168,1069 1173,1078 1175,1098 1174,1130 1168,1140 1160,1144 1142,1146 1143,1160 1137,1171 1129,1175 1106,1175 1099,1167 1097,1145 1076,1141 1068,1133 1065,1121')\nmain=coast+gw[1:]")
r("list(hills.values())+[hole]","list(hills.values())+[rim]")
r("wall(hole,True),","wall(rim,True).replace(' d=\"',' data-pit=\"1\" fill-rule=\"evenodd\" d=\"').replace('\"/>',' '+D(hole,True)+'\"/>'),")
r("shelf=P('1391,1015 1398,1010 1412,1010 1429,1005')","shelf=P('1398,1013 1412,1010 1426,1011 1444,1013 1446,1018 1450,1022 1447,1034 1449,1039 1446,1047 1449,1059 1444,1065 1435,1066 1430,1056 1425,1039 1412,1033 1401,1029')")
r("wall(shelf,u=True)","wall(shelf,True,True)")
r("R+'drawing.svg'","R+'scratch/base.svg'")
open(p,'w').write(s)
# the empty canvas: header of the present drawing, without groups
t=open(R+'out/drawing.svg').read(); open(R+'scratch/base.svg','w').write(t[:t.index('<g id=')]+'</svg>\n')
h=json.load(open(R+'out/handoff.json'))
for e in h:
    if e['id']=='central-plateau':
        e['text']="A plateau about 12 yalms high with a lower step about 4 yalms high on its west side, standing free in an open cleft. The cleft is marked as a pit (W-12): nobody can walk on below. It is 3 to 6 px wide in the data; its outer line stands off a little so that the two lines read apart, as on the game map. The few small rocks in it are left out. The data has floor on the plateau, so it is drawn as floor, but no way up was found."
        e['applies_to']={'box':[1062,1062,1178,1178]}
    if e['id']=='northeast-basin':
        e['text']="No floor here on purpose: the island's edge runs round a bay in which a shelf of land floats about 15 yalms lower, without floor data. The pale closed line is that shelf, drawn a few px smaller than it is so that the cleft round it shows."
json.dump(h,open(R+'out/handoff.json','w'),indent=1)
