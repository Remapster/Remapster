import json
p='out/handoff.json'; h=json.load(open(p))
out=[]
for e in h:
    if e['id']=='platforms-no-arrow':
        e={'id':'platform-arrows','for':['reviewer'],'applies_to':{'box':[948,984,984,1128]},'text':"Places 2 and 4: new this round, each of the two platforms has a one-way arrow (E-09), drop-platform-north at (972, 1008) pointing south and drop-platform-south at (960, 1105) pointing north. Earlier rounds left them out for want of proof. stops.geojson now has a drop of about 13 yalm at the open end of each, reached, with no way back up. In 3D the north platform has rows of spikes along both sides and an open end over the hall of map 99/1. E-09 asks for the arrow also where a drop leads to another map. compose shows the openings as pits, and a pit has no arrow; I read these as ledges, since people leave only at the platform's end and unseen walls stop them along most of the ring beside it. The arrows are half the stencil's size, as the platforms are about 8 px wide. No stairs: the platforms are smooth slopes. The original, 151/2, has no such platforms in the brief's comparison."}
    elif e['id']=='drop-north-half-size':
        e={'id':'one-way-north','for':['reviewer'],'applies_to':{'box':[984,748,1000,800]},'text':"The north drop has one arrow now, one-way-north, as it came from the original, 151/2, across ledge-1 and pointing north. This map's own drop-north is taken out (F004). The way beyond, south of the ledge, lies about 6 yalm above the corridor, so people come from the south and land in the corridor. That is read from the 3D shape; stops.geojson has no line there, since this map's data ends at the ledge."}
    out.append(e)
json.dump(out,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F004","reply":"fixed","text":"drop-north is taken out. one-way-north stays where it was, unchanged, and is the only arrow at the north drop. In the preview at zoom 12 its red head keeps clear of both walls, ledge-1 shows on both sides of the shaft, and the arrow clears the stair lines. Only the faint outer edge of its light border still touches the inner edge of the walls beside the wings, far less than before (F003).","changed":["drop-north"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator, map 99/2, round r0 of the regeneration

One finding for this role, F004, and no remarks. `labels.json` is unchanged.

## This round

- F004, fixed: two one-way arrows lay on each other at the north drop. This map's own, `drop-north`, is taken out. `one-way-north`, from the original, 151/2, stays as it was.
- New: a one-way arrow at the open end of each of the two platforms over the great hall, `drop-platform-north` and `drop-platform-south`. The data on drops shows that people get down there to map 99/1 and not back up. Earlier rounds had left this open.
- The ticket's reason, solid sides past an exit (E-02): the preview shows all five ways past the passages with solid sides that fade. That is not the decorator's to draw, and nothing in the decor had to change for it.

## Still so

- The stairs in the North, West and East Passage and the two braziers in the South Hall came from the original and stay.
- The idol dot stays in the middle of its stand.
- The war machines and banners on the ring are not drawn: small, and not on the game map.
- No labels: the game map prints no names in the drawing, and the map has no exits to other zones. No water shows.

## Unsure

- The two platform arrows point into openings that the map shows as dark pits, and a pit has no arrow by the rule. I read the platforms as ledges, which do. A simulated walker found the drops; nobody tried them in the game for this run.
- The drop at the North Passage is read from the 3D shape, not tested in the game.
- The outer edge of the light border of `one-way-north` still touches the walls very faintly (F003, for compose).
""")
