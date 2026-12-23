import json
p='scratch/draw.py'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
CIRC=" A57,57 0 0 1 1081,1024 A57,57 0 0 1 1024,1081 A57,57 0 0 1 967,1024 A57,57 0 0 1 984,983"
LAND=" C988,989 992,990 998,990 C1006,990 1008,982 1016,982 L1016,1005"
RING=" A21,21 0 0 0 1003,1024 A21,21 0 0 0 1024,1045 A21,21 0 0 0 1045,1024 A21,21 0 0 0 1032,1005"
r('L1005,851 L1005,970")','L1005,851 L1005,970'+CIRC+'")')
r('Q979,975 984,983")]','Q979,975 984,983'+LAND+RING+' L1032,969")]')
r(' W("wall-1","M1005,970'+CIRC+'"),\n','')
r(' W("wall-t4bb20","M984,983'+LAND+'"),\n','')
r(' W("wall-t91b61","M1032,969 L1032,1005"),\n','')
r(' W("wall-tb4885",RING),\n','')
r('"M1133,966 L1133,1005 A33','"M1133,980 L1133,1005 A33')
r(' W("wall-t6fe44"',' F("floor-16","M1133,966 L1133,980 L1108,980 L1108,966 Z","context"),\n W("wall-t6fe44"')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for x in h:
    if x['id']=='corridor-cut': x['text']="The corridor goes on west into map 9/6 at the foot of a stair, so its end is open and fades."
i=[x['id'] for x in h].index('corridor-cut')
if not any(x['id']=='gallery-stair' for x in h):
    h.insert(i+1,{"id":"gallery-stair","for":["decorator","reviewer"],"text":"The stairs from map 9/6 climb along the north wall of the east pit and arrive on the gallery at (1133, 973). The parapet is open there, and the short fading floor west of it is the head of these stairs. The rest of the pit has no floor. The game's map does not show this way.","applies_to":{"box":[1105,964,1136,983]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
