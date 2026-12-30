import re
p='out/drawing.svg'; s=open(p).read()
def one(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# towers out
for g in ('northwest-tower','southwest-tower','east-tower'):
    s,n=re.subn(r'<g id="%s".*?</g>\n'%g,'',s,flags=re.S); assert n==1
# nook ledge, sharing a point with wall-1 and the floor
one('L867,600 L846,602','L867,600 L849,602 L846,602',2)
one('<path id="ledge-t4bed4"','<path id="ledge-102" class="rm-s-wall" data-layer="walls" d="M849,602 L849,614 L848,624 L842,627"/>\n<path id="ledge-t4bed4"')
# rocks
J='M1297,1005 L1301,1002 L1311,1002 L1320,1003 L1325,1006 L1323,1011 L1316,1014 L1306,1013 L1299,1011 Z'
G='M845,1302 L849,1301 L853,1304 L854,1312 L853,1319 L856,1323 L854,1327 L848,1326 L844,1321 L841,1314 L842,1307 Z'
one('L1018,808 L1018,795 Z"/>\n</g>','L1018,808 L1018,795 Z %s %s"/>\n</g>'%(J,G))
one('<path id="ledge-tf30cf"','<path id="wall-90" class="rm-s-wall" data-layer="walls" d="%s"/>\n<path id="ledge-tf30cf"'%J)
one('<path id="ledge-t62f5d"','<path id="wall-91" class="rm-s-wall" data-layer="walls" d="%s"/>\n<path id="ledge-t62f5d"'%G)
open(p,'w').write(s)
