s=open('scratch/build.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,a; s=s.replace(a,b)
r("sw=rnd(unary_union([sw,box(860,1206,877,1217)]))","""sw=rnd(unary_union([sw,box(860,1206,877,1217)]))
# the small nook behind a fence on the hill's south side, left out
main=rnd(main.difference(Polygon(L('898,886 907,889 919,890 930,889 930,893 918,894 906,892 898,894'))).union(Polygon(L('906,893 918,893 918,899 906,899'))))
# narrow ways 1.3 px wider on each side, so that the two lines leave the way open
def wide(p):
    n=p.difference(p.buffer(-4.5).buffer(5.2)); return rnd(p.union(n.buffer(1.3)).buffer(1.5).buffer(-3).buffer(1.5).simplify(1.1))
main,ne,west,sw=[max(big(wide(p)),key=lambda q:q.area) for p in (main,ne,west,sw)]""")
# helper order
i=s.index("def big(g)"); j=s.index("\n",i); bigdef=s[i:j+1]; s=s.replace(bigdef,''); s=s.replace("OUT={}\n","",1).replace("def reg(x,y)",bigdef+"OUT={}\ndef reg(x,y)",1)
a=s.index("C=['1050,1291"); b=s.index(" 976,1496",a); s=s[:a]+"C=['1050,1291 1044,1300 1046,1313 1040,1324 1027,1333 1016,1342 1011,1356 1000,1364 987,1372 983,1385 980,1396 984,1412 981,1437 983,1463 983,1480 984,1494"+s[b:]
r("787,1457 803,1449","787,1457 799,1449 804,1436 806,1414 812,1399 823,1395")
r("'724,1404","'724,1396 723,1406")
a=s.index("'1126,1259 1132"); b=s.index(" 1309,1379",a); s=s[:a]+"'1126,1259 1133,1268 1135,1284 1143,1297 1157,1302 1172,1308 1187,1303 1200,1297 1206,1284 1211,1273 1229,1267 1245,1270 1254,1279 1258,1300 1257,1322 1260,1337 1257,1353 1262,1363 1275,1366 1291,1367"+s[b:]
r("near=riv.buffer(20)","near=riv.buffer(30)")
r("add('river','walls','rm-s-water_edge',l)","add('river','walls','rm-s-wall',l,' data-unreached=\"1\"')")
r("add('leremieu-lagoon','walls','rm-s-water_edge',l)","add('leremieu-lagoon','walls','rm-s-wall',l,' data-unreached=\"1\"')")
open('scratch/build.py','w').write(s)
