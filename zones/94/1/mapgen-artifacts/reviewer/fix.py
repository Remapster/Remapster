import json,os
p=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/out/review-delta.json"; d=json.load(open(p))
d["new"][2]["box"]=[1552,1344,1576,1368]
d["new"][3]["text"]=("ledge-102 and ledge-103 run straight along y 1402. In the data the terrace's front swings back in a rounded bay on each side of the stairs, at about x 1441 to 1447 and x 1497 to 1503, down to y 1410, and comes forward again to the stairs (traced lines wall-t5f3e3 and wall-tadbe5). "
"The bays are narrow at the bottom, but over 3 yalms deep, and the game map draws these curves clearly, so they are no nook to leave out (W-07). Give each ledge its bay in a few points; the ends at the stairs, (1462, 1402) and (1484, 1402), stay. Also in: L-11.")
d["coverage"]["K-11"]="wall closed to the west bank and open at the gate, mound in place; the terrace has lost its bay, and the arch reads as a wall across the way (findings)"
d["coverage"]["L-11"]="the arch closes the way to the Residential Area for the eye, the outermost east tower and the terrace's bay are missing (findings); the banks join"
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
print(len(d["coverage"]),[(f["role"],f["severity"],f["title"]) for f in d["new"]])
