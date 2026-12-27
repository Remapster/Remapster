import json
d=json.load(open('out/trim.json'))
t=d['trims'][1]
t['target'].append({"source":"main","box":[320,288,342,310],"h":[3,20]})
o=t['ops'][3]
o['ids']=["0:74","0:123","0:564"]
o['why']="the ceilings of the tunnel at the lower end of this one and of the round cave beside it, with a hanging cloth; the caves trim shows their floor"
json.dump(d,open('out/trim.json','w'),indent=1)
h=open('out/handoff.json').read()
h=h.replace("height 10 to 46. It crosses","height 6 to 46, from (320, 304) up. It crosses").replace("ends of the upper tunnel at (320, 240) and the lower way at (320, 272) are cuts of the data.","ends at (320, 240) and, in the caves trim, at (320, 272) are cuts of the data. The straight end of the upper-tunnel trim at (320, 304) is only where that trim stops: the caves trim shows the way going on.")
open('out/handoff.json','w').write(h)
r=open('out/report.md').read().replace("height 10 to 46","height 6 to 46")
open('out/report.md','w').write(r)
