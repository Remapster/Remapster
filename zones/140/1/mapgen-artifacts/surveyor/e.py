import json
p='out/trim.json'; d=json.load(open(p))
o,t=d['trims']
o['exclude'][0]={"source":"main","box":[234,198,281,238],"h":[2,20]}
o['ops'][0]['why']="tree crowns, hut roofs, and the hills and roofs over the ways"
t.update(name='lower',why="the lower ground and the tunnels under the plateau and the upper paths",
 target=[{"source":"main","h":[-4,24]}])
t['ops'][0]['why']="the hills, the plateau and the upper paths over the tunnels; bridges"
json.dump(d,open(p,'w'),indent=1)
