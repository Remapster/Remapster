import sys; sys.path.insert(0,'.')
import json, svgq, svglabels as L; L.Q=svgq
for k,v in L.shapes_of(json.load(open('out/labels.json'))['labels']).items(): print(k, v[0].bounds, v[2] and v[2].bounds, v[3])
