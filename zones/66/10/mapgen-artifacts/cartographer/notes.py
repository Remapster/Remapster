import json
H={'northwest':[835,780,946,946],'northeast':[974,780,1140,946],'southwest':[780,973,948,1082],'southeast':[974,973,1204,1140]}
o=[{"id":f"banks-{n}","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":b},
 "text":f"The {n} hall has a low floor and a ledge walk about 8 yalms higher, with a step halfway at the corners. Every bank between them is a drop of 2 to 8 yalms, so the corner steps are closed all round on purpose. The game map draws none of these lines."} for n,b in H.items()]
def a(i,t,b,f=("decorator","reviewer"),**k): o.append({"id":i,"for":list(f),"text":t,"applies_to":{"box":b},**k})
a("ramp-northwest","Way between ledge walk and low floor: the bank is open here on purpose, a ramp runs down to the southeast between the two line ends. It is a slope, not stairs.",[862,844,886,872])
a("ramp-southwest","Way between ledge walk and low floor: the bank is open here on purpose, a ramp runs down to the northeast between the two line ends. It is a slope, not stairs.",[838,1034,872,1058])
a("log-bridges","At the hall corners the ledge walk crosses side gaps on short logs, about 5 by 2.5 yalms. The walk is drawn as running through, and the small pockets behind the logs are left out as too small.",[780,780,1204,1140])
a("gap-without-log","The only corner gap with no log: the ledge walk is cut here, and the step reaches the wall. Seen in the height map and in 3D.",[1064,1104,1084,1134])
a("ledge-walk-cut-off","The ledge walk in the southwest corner of the northeast hall lies between two tunnel mouths and joins no tunnel. I found no way up to it; the lines keep full strength, as its outer wall is the hall's wall.",[977,874,1048,938])
a("terrace-rims","Curved lines with a free end: the rims of low terraces, 1 to 2 yalms high, at the inner corners of the two east halls. Where a line ends, the rim flattens into a slope.",[1036,834,1136,1088])
a("cave-bank","A bank of about 4 yalms across the cave. The north and west side is the low one (-18), the south and east side the high one (-14).",[1232,1170,1262,1192])
a("tunnels-not-on-game-map","Two short tunnels join the halls and are walkable in the data; the game map leaves them out.",[930,850,1070,990])
a("passages","Three doors lead to maps 66/6 (two) and 66/9 (one). The game map draws no way past them. The short ways past them are marked as not covered so that all three look alike.",[726,854,1062,1320])
json.dump(o,open('out/handoff.json','w'),indent=1)
