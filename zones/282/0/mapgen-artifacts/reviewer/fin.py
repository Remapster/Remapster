import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows two closed snow fields with a deep gap between them, the gorge that leaves the south field, and pale cliffs and rock islands round them. All lines lie on the edges of the data, the gorge is open from end to end, and nothing was found to fix. Two questions stay with the editors: is there water in the basin, and how do players get from one field to the other?"
d['remarks']={"decorator:wood-round-the-arena":"followed: the remark asks for a wood only if the data shows one. The texture map and the 3D views from both fields, the gorge and high above the zone show snow and bare rock and no tree, so none is drawn"}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
need=open('START.md').read().split('Cells this review needs (91): ')[1].split('. `')[0].split(', ')
print(len(need),[c for c in need if c not in d['coverage']],[c for c in d['coverage'] if c not in need])
