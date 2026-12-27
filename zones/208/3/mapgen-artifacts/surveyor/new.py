import json
p='out/trim.json'; d=json.load(open(p))
c=d['trims'][0]
c['exclude']=[{"source":"main","level":0,"box":[343,182,368,198],"h":[-23,-8]},{"source":"main","box":[366,111,454,200]}]
c['ops']=[o for o in c['ops'] if o['op']!='keep']
c['ops'].insert(1,{"op":"drop","ids":["0:563"],"why":"the lower tunnel's west end, 15 yalms under the upper cave: beside the cave it looked like a way on"})
c['ops'].insert(2,{"op":"drop","box":[366,111,454,200],"h":[-23,19],"why":"the rest of the lower tunnel; the trim lower-tunnel shows it"})
json.dump(d,open(p,'w'),indent=1)
