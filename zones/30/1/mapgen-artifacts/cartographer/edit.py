p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
for n in (4,6,15,31,8,14,7):
    r(f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" d=', f'<path id="wall-{n}" class="rm-s-wall" data-layer="walls" data-unreached="1" d=')
r('L905,857 L914,841 L932,835','L905,857 L914,841"/>\n<path id="wall-52" class="rm-s-wall" data-layer="walls" data-unreached="1" d="M914,841 L932,835')
r('L708,1298 L709,1301 L715,1306 L722,1309 L723,1311 L735,1318 L743,1329 Z','L708,1298 L715,1299 L720,1307 L721,1318 L725,1324 L733,1328 Z')
r('L889,1432 L905,1430 L909,1423 L914,1421 L918,1418 L925,1407 L926,1398 L923,1391 L925,1378 L919,1367 L915,1363 L894,1359 L883,1361','L889,1432 L901,1430 L912,1414 L910,1390 L913,1381 L910,1366 L900,1361 L889,1359 L883,1361')
open(p,'w').write(s)
