s=open('scratch/m3.py').read(); s=s.replace('keep=sz>16*500','keep=sz>16*100'); open('scratch/m3.py','w').write(s)
s=open('scratch/draw.py').read()
s=s.replace("L=ints(L)\n","L=ints(L.union(Polygon([(1028,1400),(1058,1400),(1057,1424),(1046,1433),(1036,1446),(1028,1450)])))\n",1)
s=s.replace("P=P.union(LineString([(824,1364),(808,1366),(799,1376)]).buffer(6))","""P=unary_union([P]+[LineString(c).buffer(w) for c,w in [([(844,1346),(842,1358),(824,1364),(808,1366),(799,1376)],5.5),
([(748,730),(747,756)],5),([(1128,850),(1150,852)],5),([(1121,1366),(1125,1378),(1134,1388)],4.5),([(1273,1366),(1269,1378),(1260,1388)],4.5)]])""")
s=s.replace("(1003,1109),(995,1078)","(1003,1109),(999,1098),(991,1091),(981,1089)").replace("(555,1302),(545,1306),(539,1314),(536,1326)","(555,1302),(545,1305),(539,1312),(538,1322)")
s=s.replace("difference(N.buffer(4))","difference(N.buffer(4).difference(unary_union([box(1348,1345,1362,1425),box(950,585,992,602),box(1400,1118,1412,1155)]))).difference(unary_union([box(695,700,716,712),box(1111,670,1122,693),box(944,608,956,616),box(780,1500,870,1512)]))")
s=s.replace("for r in rocks:","sw=LineString([(524,1440),(528,1462),(545,1481),(572,1493),(601,1487),(634,1496),(668,1485),(702,1490),(738,1484),(768,1500),(798,1519),(828,1523),(852,1510),(859,1492)])\nadd(LAND[0],f'<path id=\"auto\" class=\"rm-s-wall\" data-layer=\"walls\" d=\"{fmt(sw.coords)}\"/>')\nfor r in rocks:")
open('scratch/draw.py','w').write(s)
import json
json.dump({'0':'South-West','1':'North-East','2':'South Centre','3':'North Centre','4':'North','5':'South-East','6':'West'},open('scratch/names.json','w'))
