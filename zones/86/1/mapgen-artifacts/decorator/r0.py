import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='decor-nearly-empty':
        e['id']='decor-empty'
        e['text']="decor.svg and labels.json are both empty, on purpose. The game map draws only the cave's walls and the ledge, and prints no name but the title. The map has no water, no exits to other zones and no rooms, and passages get no label (E-04). The plants in the texture are left out (L-09, T-06)."
    if e['id']=='ledge-arrow':
        e['id']='ledge-no-arrow'
        e['text']="ledge-1 has no red arrow, on purpose: the remark no-drop-arrows takes it out and puts nothing in its place. By that remark, the game's collision data has a wall 6.9 yalms high along the upper edge, from rock to rock, so people cannot drop here (E-09). This goes before the older finding F001, which asked for the arrow from the heights alone. The ledge's line stays."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
