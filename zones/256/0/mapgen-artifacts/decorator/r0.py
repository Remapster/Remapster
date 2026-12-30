import json,sys
p='out/decor.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('d="M1207 1246 L1254 1199 L1325 1269 L1276 1316 Z"/>','d="M1219 1234 L1254 1199 L1325 1269 L1276 1316 L1220 1259 L1232 1247 Z"/>\n<path id="hall.inventors.porch" data-layer="landmarks" class="rm-s-building" d="M1219 1234 L1207 1246 L1220 1259"/>')
r('d="M1219 1234 L1270 1286"','d="M1232 1247 L1270 1286"')
r('<path id="wall-end.north" data-layer="decorations" class="rm-s-decoration" data-unreached="1" d="M302 850 L332 850"/>',
  '<path id="wall-end.north" data-layer="decorations" class="rm-s-building" data-unreached="1" d="M302 851 L332 851"/>')
open(p,'w').write(s)
