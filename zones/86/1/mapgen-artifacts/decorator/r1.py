import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-empty':
        e['id']='decor-nearly-empty'
        e['text']="The red arrow at ledge-1 is the only decor, and labels.json is empty, on purpose. "+e['text'].split('on purpose. ',1)[1]
    elif e['id']=='ledge-no-arrow':
        e['id']='ledge-arrow'
        e['text']="ledge-1 has the red one-way arrow, pointing west, as F001 asks (E-09). It has the small size (65 %): at full size its tail would end about 2 px from the rock wall at (1112, 1056). That people can jump down here is taken from the heights and from F001; nobody has reported it checked in the game."
        e['applies_to']={'box':[1029,1037,1102,1073]}
json.dump(h,open(p,'w'),indent=1)
json.dump([{"id":"F001","reply":"fixed","text":"One rm-one-way now crosses ledge-1 at (1074, 1055), pointing west: the tail on the upper floor in the east, the head on the lower floor in the west, clear of the walls. It has the small size (65 %), as the tail of the full one would nearly touch the rock wall at (1112, 1056). The jump itself is not checked in the game.","changed":["ledge-1.one-way"]}],open('out/replies.json','w'),indent=1)
