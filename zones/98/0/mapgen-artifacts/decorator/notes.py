import json
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id'].endswith('z2q6'):
        l['arrow']['length']=146; l['label']['offset']=[-119,139]
        l['note']="exits.json: rid:z2q6>z4k3; moved off the land onto the sea for its map number, which the coast line ran through (#92): between the arrow, the pass and the coast the land has no room for three lines. The arrow runs on past the coast to stand beside the name"
    if l['id'].endswith('z2q4'):
        l['note']="exits.json: rid:z2q4>z4k1; on the sea, left of its arrow and higher than before, so that its map number is clear of the grid line and of the other Garlaige name (#92)"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
