import sys,re
cls=sys.argv[1]
s=open('decor.svg').read()
west="M777,1293 L779,1313 L772,1327 L760,1338 L757,1348 L740,1356 L725,1357 L716,1368 L716,1390 L714,1407 L708,1420 L715,1435 L716,1448 L728,1461 L752,1460 L768,1465 L781,1469 L795,1462 L808,1459 L822,1458 L824,1448 L823,1435 L815,1419 L813,1411 L815,1402 L824,1388 L824,1374 L828,1370 L838,1360 L845,1351 L843,1345 L831,1329 L825,1319 L822,1293 L814,1287 L803,1272 L799,1273 L793,1277 L781,1293 Z"
east="M887,1293 L884,1308 L890,1328 L900,1333 L908,1340 L915,1349 L937,1353 L947,1358 L948,1382 L958,1395 L955,1405 L951,1410 L949,1430 L948,1453 L938,1460 L923,1462 L908,1469 L893,1462 L880,1461 L860,1460 L842,1459 L841,1448 L841,1427 L829,1410 L839,1395 L840,1375 L849,1368 L854,1362 L860,1346 L857,1335 L844,1321 L840,1314 L839,1300 L842,1285 L854,1281 L858,1272 L870,1277 L884,1293 Z"
we="M967,1204 L975,1203 L984,1203 L983,1211 L988,1218 L988,1228 L984,1231 L977,1232 L970,1229 L962,1228"
ee="M1021,1214 L1014,1206 L1008,1200 L1001,1200 L996,1204 L996,1212 L1000,1217 L1001,1222 L999,1229 L1009,1229 L1019,1226"
f=lambda i,d:f'<path id="{i}" class="{cls}" data-layer="water" d="{d}"/>\n'
e=lambda i,d:f'<path id="{i}" class="rm-s-water_edge" data-layer="water" d="{d}"/>\n'
def put(a,x):
    global s
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+x,s); assert n==1
put('lava-hall',f('lava.lake-west',west)+f('lava.lake-east',east))
put('twin-pools',f('lava.pool-west',we+' L963,1212 Z')+f('lava.pool-east',ee+' Z')+e('lava.pool-west-edge',we)+e('lava.pool-east-edge',ee))
s=re.sub(r'(id="lava\.pool[^>]*data-layer=)"water"',r'\1"decorations"',s)
open('out/decor.svg','w').write(s)
