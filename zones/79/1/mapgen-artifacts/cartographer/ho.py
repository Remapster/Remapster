import json
p='out/handoff.json'; h=json.load(open(p)); dr=["decorator","reviewer"]
h=[e for e in h if not e['id'].startswith('ledge-')and e['id']!='z278-down-only']
def a(i,t,ap,**k): h.append({"id":i,"for":dr,"text":t,"applies_to":ap,**k})
a("ledge-i9-drop","ledge-78 crosses the way on purpose (remark ledge-i9-above-marsh). High in the north, about 7 yalm, low in the south, about 4.3: people drop down south and cannot walk back up there. It needs a one-way arrow (E-09) pointing down (south), across the edge near 1118,1160. The way back to the high side goes round, through the covered way at 1210,1168.",{"box":[1088,1150,1140,1182]})
a("ledge-k6-drop","ledge-79 crosses the way on purpose (remark ledge-k6-below-reef-way). High in the north, about 31 yalm, low in the south, about 28. It needs a one-way arrow (E-09) pointing down (south), across the edge near 1374,712.",{"box":[1350,704,1396,730]})
a("ledge-j6-drop","ledge-80 crosses the way on purpose (remark ledge-j6-way-south). High in the north, about 23 yalm, low in the south, about 20. It needs a one-way arrow (E-09) pointing down (south), across the edge near 1343,808.",{"box":[1314,800,1364,830]})
a("ledge-between-drops","The ground in J-6 and K-6 between ledge-79 and ledge-80 is no island: people drop into it from the north and out of it to the south.",{"box":[1318,706,1438,826]},meant=True)
a("z278-down-only","From the Arrapago Reef exit z278 people come down over ledge-79 and ledge-80 and cannot walk back up to it. So no other exit leads to it on this map, and that is right. The data does not mark the exit itself as one-way, so its usual exit label and arrow stay.",{"feature":"z278"},meant=True)
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
