import json,re
s=open('drawing.svg').read()
el={m[1]:m[0] for m in re.finditer(r'<path id="([^"]+)"[^>]*>',s)}
print('still there:',[f'floor-{i}' for i in range(21,26) if f'floor-{i}' in el])
print('unreached:',sorted(k for k in el if 'data-unreached' in el[k]))
r=[x for x in json.load(open('cartographer.feedback.json'))['remarks'] if x['id']=='neighbour-caves-west-south'][0]['text']
lines=re.findall(r'Line \d: ((?:\(\d+,\d+\) ?)+)',r)
svg=set()
for k in ('wall-65','wall-66','wall-67','wall-68','wall-69','wall-70'): svg|=set(re.findall(r'\d+,\d+',el[k]))
for i,l in enumerate(lines,1): 
    p=re.findall(r'\d+,\d+',l); print('line',i,len(p),'not in walls:',[q for q in p if q not in svg])
d=json.load(open('out/review-delta.json'))
d['summary']="The map is clean and can be read. The three new remarks are followed: the inlet beside the landing, the pale caves of maps 54/8 and 54/7, and the pale northeast land. F012 is fixed. One new finding, low: a tiny corner of floor-5 on the water beside the landing's plank in H-10."
d['remarks']={"cartographer:landing-hollow":"followed","cartographer:neighbour-caves-west-south":"followed","cartographer:north-east-land-unreached":"followed"}
d['new']=[{"role":"cartographer","cell":"H-10/a1","box":[959,1211,966,1220],"ids":["floor-5"],"severity":"low","category":"correctness","title":"A corner of floor-5 lies on the water beside the plank","text":"West of the plank from the south wreck to the landing, the corner of floor-5 at 961,1215 sticks out about 2 px past floor-20 and lies on the water, as a small darker triangle between the hull's end and the plank. It shows only when enlarged. Right: that corner ends under floor-20, so that only the plank crosses the water there; the plank, the landing and the shore line stay as they are."}]
d['changes']=[{"id":"F012","status":"fixed","why":"Enlarged ten times, both corners of floor-26 end under the shore line: no floor lies on the water at 1265,1123 and no speck of water shows inside at 1272,1142."}]
d['coverage']['H-10']="new inlet beside the landing filled up to its bank; a tiny corner of floor-5 on the water by the plank (raised); ledge-7 whole, no arrow; door _1i4 open into the pale way of 54/7"
d['coverage']['J-9']="ledge-22 from wall to wall with its arrow; both ways to 54/10 open and fading; the corners of floor-26 now end under the shore line"
json.dump(d,open('out/review-delta.json','w'),indent=1)
