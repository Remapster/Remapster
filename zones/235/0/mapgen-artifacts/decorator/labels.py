import json
ex={e['id']:e for e in json.load(open('exits.json'))['exits'] if e['type']=='exit'}
def E(id,off,al,va,gap,ln,printed,leader=None,**kw):
    e=ex['exit.'+id]; e['label'].update(offset=off,align=al,valign=va,**kw); e['arrow'].update(gap=gap,length=ln)
    e['note']='exits: exits.json; gamemap: printed at '+printed
    if leader: e['leader']=leader
E('zone_line:z6j4',[-131,124],'right','middle',72,60,'(322, 1597)',wrap=220)
E('zone_line:z6j0',[30,226],'left','middle',127,64,'(1282, 1698)')
E('zone_line:z6j2',[-152,-187],'right','middle',137,70,'(740, 352)')
E('zone_line:z6j6',[245,-194],'left','middle',35,30,'(1540, 637)',{"points":[[41,0],[41,-92],[105,-92],[205,-194]],"shape":"straight","start":"none","attach":"left"})
E('residential:zmra',[84,-10],'left','middle',14,56,'(1770, 772), one name for both exits',wrap=500)
E('residential:zmrc',[84,3],'left','middle',14,56,'(1770, 772), one name for both exits',wrap=500)
L=[]
def lab(id,type,text,at,box,al,note,leader=None,**kw):
    l={"text":text,"offset":[box[0]-at[0],box[1]-at[1]],"align":al,"valign":"middle"}; l.update(kw)
    e={"id":id,"type":type,"anchor":{"map":list(at)},"label":l,"note":note}
    if leader: e["leader"]={"points":[[x-at[0],y-at[1]] for x,y in leader],"shape":"straight","start":"dot","attach":"left" if al=="left" else "right"}
    L.append(e)
g=lambda x,y,m='':f'gamemap: printed at ({x}, {y})'+m
lab('place.firewater-circle','door','Firewater Circle',(812,1049),(867,937),'center',g(808,995,'; it does not fit there without crossing the fountain, so it stands in the strip north of it, in a smaller type'))
lab('place.gold-street','door','Gold Street',(1470,1147),(1472,1145),'center',g(1470,1160,'; moved up off the canal, smaller to stand clear in the street'))
lab('place.kulatz-bridge','door','Kulatz Bridge',(695,1258),(695,1258),'center',g(546,1197,'; that is water, so it is turned along the bridge, smaller'),rotate=-45)
lab('place.galkan-bridge','door','Galkan Bridge',(1049,1452),(1049,1452),'center',g(1085,1475,'; it crosses the bridge there, so it is turned along it, smaller'),rotate=90)
lab('place.west-gate','place','West Gate',(500,1410),(324,1443),'center',g(324,1443))
lab('water.blackash-river','water_name','Blackash River',(1480,1425),(1525,1425),'center',g(1525,1425))
lab('shop.sororo','building','Sororo - Scribe and Notary',(1000,660),(1280,470),'left',g(1566,452,'; lowered off the grid line'),[(1190,470)],wrap=700)
lab('shop.auction','building','West\nAuction House',(588,1075),(390,1165),'right',g(270,770,'; moved south: there it lies on the cliff line and its leader crosses both pipe bridges'),[(455,1165)])
lab('shop.mjoll','building',"Mjoll's\nGeneral Goods",(676,1385),(425,1254),'right',g(266,1258),[(545,1254)])
lab('shop.brunhilde','building','Brunhilde the\nArmourer',(730,1335),(600,1794),'right',g(465,1795),[(730,1794)])
lab('shop.dragon','building',"Dragon's Claws\nWeaponry Store",(795,1280),(825,1794),'left',g(918,1860,'; raised off the grid line'),[(795,1794)])
lab('shop.music','building',"Harmodios's\nMusic Shop",(1450,1250),(1680,1152),'left',g(1814,1152),[(1484,1216),(1640,1216),(1660,1152)])
lab('shop.goldsmiths','door',"Goldsmiths'\nGuild",(1050,1020),(1264,989),'left',g(1568,1477,'; that is water: moved to the land north of the street, smaller'),[(1050,983),(1244,983)])
lab('shop.jewelry','building',"Carmelide's Jewelry",(1216,1068),(1590,979),'left',g(1674,1374,'; that is water: moved to the land north-east'),[(1440,1030),(1440,975.6),(1570,975.6)])
for l in L:
    r={'shop.goldsmiths':274,'shop.jewelry':280,'shop.sororo':277,'shop.music':278,'shop.mjoll':279,'shop.brunhilde':276,'shop.dragon':275}.get(l['id'])
    if r: l['room']=r
json.dump({"units":"px","labels":list(ex.values())+L},open('out/labels.json','w'),indent=1)
