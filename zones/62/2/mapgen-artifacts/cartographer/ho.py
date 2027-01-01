import json
p='out/handoff.json'; d=json.load(open(p))
for e in d:
    if e['id']=='lava-as-pits':
        e['text']="The lava of the two canyons and of the small pools in the halls and caves is drawn as pits (data-pit, W-12): the ground drops to lava nobody walks on. The two lakes of the lava cavern are no pits, see lava-lakes."
    if e['id']=='tunnel-steps-one-way':
        e['text']=e['text'].replace('so each needs its red arrow','so each has its red arrow')
    if e['id']=='platform-front':
        e['text']=e['text'].replace('New in this run, from no remark:','Added in the run of 2026-12-30, from no remark:')
i=[e['id'] for e in d].index('lava-as-pits')
d.insert(i+1,{"applies_to":{"box":[1224,1080,1500,1320]},"for":["decorator","reviewer"],"id":"lava-lakes","text":"Remark lava-lakes: wall-46 and wall-47, the two lakes of lava in the cavern (J-9 to K-10), have no data-pit any more. They are no floor and get no fill, so they show the bare paper inside their outlines, and so do the closed shapes in them, which are rock pillars. Only the path between the lakes is floor. That lake and pillar have the same colour is meant; the lakes need no water, brown or tone."})
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False,sort_keys=True); open(p,'a').write('\n')
