import json,math
f='out/labels.json'; d=json.load(open(f)); L={l['id']:l for l in d['labels'] if l['type']=='exit'}
# id: road end, tip of the arrow, middle of the label
X={'z1p0':((1648,878),(1736,878),(1822,878)),'z1p2':((1424,1021),(1424,1114),(1424,1144)),
'z1p4':((1133,1121),(964,1192),(935,1240)),'z1p6':((973,963),(878,1036),(785,1032)),
'z1p8':((799,1228),(799,1284),(799,1314)),'z1pa':((814,744),(814,708),(860,678)),
'z1pc':((560,762),(560,652),(560,620)),'z1pe':((568,1201),(622,1232),(674,1257)),
'z1pi':((530,934),(530,974),(538,1034)),'z1pm':((922,757),(957,757),(1104,752))}
for k,(a,t,c) in X.items():
    l=L['exit.zone_line:'+k]; w=math.dist(a,t)
    l['anchor']={'map':list(a)}
    l['arrow']={'angle':round(math.degrees(math.atan2(t[1]-a[1],t[0]-a[0]))%360,1),'gap':0,'length':round(w-8,1)}
    l['label'].update(align='center',valign='middle',offset=[c[0]-a[0],c[1]-a[1]])
n=[{'id':'water.sicklemoon-straits','type':'sea','anchor':{'map':[747,1464]},'label':{'text':'Sicklemoon\nStraits','align':'center','valign':'middle'},'note':'gamemap: printed at (820, 1471); water-names.json gives the line breaks and (785, 1468); moved 38 px left, clear of the south islet'},
{'id':'region.zazalda','type':'region','anchor':{'map':[1628,640]},'label':{'text':'Zazalda Island','align':'center','valign':'middle','offset':[0,0]},'note':'gamemap: printed at (1679, 671); moved up and left, off the coast line'},
{'id':'region.vozold','type':'region','anchor':{'map':[313,912]},'label':{'text':'Vozold Island','align':'center','valign':'middle','offset':[0,0],'wrap':120},'note':'gamemap: printed at (648, 1054); moved to the west of the island and wrapped: the coast line, the volcano and the exit label Navukgo Execution Chamber take the rest'},
{'id':'region.halvung','type':'region','anchor':{'map':[1305,738]},'label':{'text':'Halvung','align':'center','valign':'middle','offset':[0,0]},'note':'gamemap: printed at (1135, 755); moved right to leave room for the exit label Alzadaal Undersea Ruins'}]
L['exit.zone_line:z1pi']['note']+='; on the island, where three lines fit between the coast and the canyon only with a grid line through the last'
d['labels']=list(L.values())+n
json.dump(d,open(f,'w'),indent=2)
