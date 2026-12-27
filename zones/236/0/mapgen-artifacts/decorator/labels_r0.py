import json
p='out/labels.json'; d=json.load(open(p))
L={l['id']:l for l in d['labels']}
def put(i,text,a,o,pts,note):
    l=L[i]; l['anchor']={'map':a}
    l['label']={'align':'right','offset':o,'text':text,'valign':'middle'}
    l['leader']={'attach':'right','points':pts,'shape':'straight','start':'dot'}
    l['note']=note
put('shop.air-travel-agency','Air Travel Agency',[800,857],[-180,-491],[[-112,-112],[-112,-491]],'gamemap: printed at (376, 556); placed by feedback labels-west-side')
put('shop.galvins-travel-gear',"Galvin's Travel Gear",[651,892],[-161,-340],[[9,-20],[9,-340]],'gamemap: printed at (948, 1133); placed by feedback labels-west-side')
put('shop.steaming-sheep','Steaming Sheep\nRestaurant',[573,800],[-233,-48],[[-48,-48]],'gamemap: printed at (275, 708); placed by feedback labels-west-side')
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
