import json
p='out/trim.json'; d=json.load(open(p))
t,s=d['trims']
t['exclude']=t['exclude'][:1]
k=t['ops'].pop(1)
t['ops'].insert(1,{"op":"keep","names":["crs_cn_02","crs_cn_03"],"why":"the bends of the track, which hang over the edge of the two pits"})
s.pop('tracing',None)
s['name']='upper'
s['why']="what stands over the track: the five boxes of the grandstand, the bridge and the roof of the closed building opposite"
s['ops'].insert(1,k)
json.dump(d,open(p,'w'),indent=1)
