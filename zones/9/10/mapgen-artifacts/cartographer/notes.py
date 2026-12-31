import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='corridor-ends-at-warps':
        e['id']='corridors-fade-behind-portals-drawn'
        e['applies_to']={'box':[976,848,1186,978]}
        e['text']=("As remark corridors-fade-behind-portals asks, the three corridors are drawn in full, floor and both side walls, up to their coloured portals: south at y 928 (x 979 to 1005), east at x 1136 (y 851 to 877 and y 915 to 941). "
        "Behind each portal floor-3, floor-4 and floor-5 lie on the context layer, 48 px long, and only fade the corridor out. Nobody gets behind the portals, so this is no floor to walk on and wants no label. They are marked data-covered=\"no\" so that their sides are solid. "
        "This replaces the earlier entry corridor-ends-at-warps, which had the fade before the portals. The coloured waves across the portals are the decorator's (L-06): they belong on the three lines named here, from wall to wall.")
    if e['id']=='north-rooms-only-drawn':
        e['text']=e['text'].replace('up to the warps are drawn.','up to the warps are drawn, with a 48 px fade behind each.')
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
