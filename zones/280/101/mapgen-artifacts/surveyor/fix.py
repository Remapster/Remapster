import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='objects':
        e['text']="Things that stand on the floor, no walls. At the north cliff, west to east: a heap of straw (253, 190), a large feeding trough in a wooden frame (263, 189), sacks (276, 184) and crates (289, 186). At the east rock: a round hut of patched hide on a low wooden platform (320, 208), with barrels and a crate; it and the trough are kept whole. One shrub (189, 215) is left in the west corner."
        e['applies_to']={"box":[184,180,325,222]}
i=[e['id'] for e in h].index('objects')
h.insert(i+1,{"id":"rock-shelf","for":["cartographer","decorator","reviewer"],"applies_to":{"box":[314,210,332,232]},"text":"South of the hut a shelf of rock stands above the grass, under the overhang, with a rope fence, posts, chests and a barrel on it. The data has no floor on it, so it is no target. The wall runs along the front of the shelf, about x 317, not along its back."})
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
p='out/report.md'; r=open(p).read()
r=r.replace("## Remarks","## Remarks",1).replace("- **Drop four shrubs**","- **Keep the round hut and the feeding trough.** They are landmarks, and the cut opened the hut from above.\n- **Drop four shrubs**")
open(p,'w').write(r)
