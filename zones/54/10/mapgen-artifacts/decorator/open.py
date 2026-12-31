import sys
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a); return s.replace(a,b)
s=open('decor.svg').read()
# coast.east in two lines, open at the inlet
s=sub(s,'L1545,1245 L1560,1262 L1566,1271 L1560,1280 L1545,1285 L1548,1305','L1545,1245 L1562,1262"/>\n<path id="coast.east-south" data-layer="decorations" class="rm-s-decoration" d="M1565,1281 L1545,1285 L1548,1305')
far=sys.argv[1]  # water beyond the gap, from south bank to north bank
s=sub(s,'L1546,1286 L1561,1281 L1567,1271 L1561,1261 L1546,1244','L1546,1286 L1565,1282 '+far+' L1562,1261 L1546,1244')
# south-west inlet (S-05), open to the south
s=sub(s,'L506,1518 L515,1526 L522,1518 L531,1508','L506,1519"/>\n<path id="coast.south-west-2" data-layer="decorations" class="rm-s-decoration" d="M521,1520 L531,1508')
s=sub(s,'L505,1519 L515,1527 L532,1509',f'L505,1520 {sys.argv[2]} L522,1521 L532,1509')
open('out/decor.svg','w').write(s)
