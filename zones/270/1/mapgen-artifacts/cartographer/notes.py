import json
f='out/handoff.json'; h=json.load(open(f))
for e in h:
    if e['id']=='not-on-game-map':
        e['text']="Four parts are missing on the game map but are floor in the data: the chamber and loop in the north-west, the cave in the far west, the ring of four caves in the south-east, and the chamber and loop in the south. People reach the last two. The first two lie behind rock doors that do not open and have paler walls (see shut-door-north, shut-door-west)."
h=[e for e in h if e['id'] not in('shut-door-north','shut-door-west')]
for i,b,w,d,r in [('shut-door-north',[655,305,810,484],'wall-3','_pi5 at (796, 480)','the way north and the large room with its loop'),
                  ('shut-door-west',[288,964,448,1166],'wall-4','_7i5 at (444, 1152)','the way west and north and the cave in the far west')]:
    h.append(dict(id=i,**{'for':['decorator','reviewer']},applies_to={'box':b},meant=True,text=f"Remark two-doors-are-walls: the rock door {d} does not open, so {w} closes the way there on purpose. Behind it lie {r}, which nobody can reach: walls paler (data-unreached), floor as usual. It is no climb: no vine and no arrow here. The remark's point is about 14 px off, on the side people come from; the wall stands at the door itself."))
json.dump(h,open(f,'w'),indent=1,ensure_ascii=False)
