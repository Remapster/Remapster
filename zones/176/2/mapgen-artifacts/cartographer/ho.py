import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='rock-faces': e['text']=e['text'].replace("The data does not say whether people jump down there; the arrows are the decorator's, by F002.","stops.geojson now has a drop at each: a simulated walker gets down there, and back up only by another way round. The red arrows (F002) fit that.")
i=[k for k,e in enumerate(h) if e['id']=='way-to-map-1'][0]
h[i]={"id":"way-to-map-1","for":["decorator","reviewer"],"applies_to":{"box":[716,832,832,950]},"text":"By the remark drop-to-map-1-ledge. The passages to 176/1 at (768,833) and (831,896) lead onto one high floor, about -10, which now is ordinary floor (floor-20) and ends at the ledge ledge-11: 746,870 752,874 758,883 765,899 773,909 779,917 791,931. South-west of it lies the low ground of 176/1, about -20: a strip 32 px deep (floor-22) that fades out. People only get down here, not back up. The red one-way arrow is the decorator's: across the ledge near (768,903), head to the south-west. This map's data stops at x 832 and y 832, so the pictures show nothing here; mg view --of zone does, from below the roof (at 765,892, height 2, pitch -90)."}
h.insert(i+1,{"id":"low-strip-is-cut-off","for":["reviewer"],"meant":True,"applies_to":{"box":[716,868,794,950]},"text":"svgq reach calls the strip south-west of ledge-11 an island. It is meant: it is the ground of 176/1 below a one-way drop. Reach also calls the two sides about level, because this map's height data does not cover the place."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
