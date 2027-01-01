import json
p='out/handoff.json'; h=json.load(open(p))
out=[]
for e in h:
    if e['id']=='decor-empty-on-purpose':
        e['id']='decor-only-the-pond'
        e['text']="decor.svg holds one shape, the pond water.pond, and labels.json is empty on purpose. The game map draws only the cave's outline: no landmark, no stairs, no name. There are no exits, and passages get no label (E-04). The title banner and the compass are compose's."
    elif e['id']=='dark-patch-maybe-a-pool':
        e['id']='pond-across-the-way'
        e['applies_to']={'box':[970,993,998,1014]}
        e['text']="ticket-2026-12-31 and W-12: the brief's table Hollows with water lists this hollow with deep water, so it is filled as a pond, though the game map and the pictures show bare ground. It lies across the whole way from wall to wall and people go through it: its two shores are the cartographer's light landing lines, and nothing closes the way. The table's other point, (999, 994), is in the drain behind the wall, outside the drawn floor, so no water is drawn there. This replaces dark-patch-maybe-a-pool."
    out.append(e)
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
