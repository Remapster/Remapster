import json
p='out/review-delta.json'; d=json.load(open(p))
n=d['new'][0]
n['ids']=['wall-61','wall-74','wall-80']
n['text']="wall-61 cuts a sliver off the corner of wall-23 (1550 to 1561, 757 to 770) and shows as a second line about 3 px beside it. wall-74 does the same at the corner of wall-22 (1587 to 1595, 1217 to 1225). Neither corner needs a second line: take both out. wall-80 pokes about 4 px past the joint with wall-75, up to 1465,1242 inside the star pillar (W-04): end it on the joint at 1464,1247. Also in: K-10, L-10."
d['coverage']['L-10']="wall-74 cuts a sliver off a spike's corner and shows as a double line; the other shapes and seams are right"
d['coverage']['K-10']="wall-80 pokes a little past its joint into the star pillar; spikes otherwise joined as in the texture, rim solid"
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read().replace("Four seams are raised","Three seams are raised (wall-61, wall-74, wall-80)")
open('out/report.md','w').write(r)
d=json.load(open(p)); print(len(d['coverage']),[(x['cell'],x['severity'],x['ids']) for x in d['new']])
