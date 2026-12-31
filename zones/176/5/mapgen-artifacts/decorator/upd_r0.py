import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='no-labels-no-landmarks':
        e['text']=e['text'].replace("only the one-way arrow.","only the two red one-way arrows.")
    if e['id']=='one-arrow-for-the-steps':
        e['text']="One red arrow, oneway.tunnel, stands for all four ledges on the way down to the south cavern, as two arrows do not fit in the tunnel. Its tail lies between ledge-3 and ledge-4, it crosses ledge-4, and its head lies on the floor below. It is the stencil in its own size, turned, and it was not changed in this run. The game map does not show it. No stairs: each ledge is a single rock step without treads (F-08)."
h.append({"id":"arrow-to-map-4","for":["reviewer"],"text":"The red arrow oneway.to-map-4 at the north mouth of the southwest tunnel is asked for by the remark drop-to-map-4-arrow. Tail (768, 1142) and head (761, 1097) are the remark's points, which gives the stencil 0.9 of its size and about 7 px free on each side of the head. The tip lies about 11 px past the end of the drawn floor (y 1108), where the way has faded out. No ledge is drawn on purpose: the edge lies farther north, on map 4.","applies_to":{"box":[738,1080,802,1172]}})
json.dump(h,open(p,'w'),indent=1)
