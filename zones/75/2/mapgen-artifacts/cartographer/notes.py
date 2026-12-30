import json
p='out/handoff.json'; h=json.load(open(p))
t="Nobody gets to the floor at the windows: it lies about 4.9 yalms below the round balcony (4.5 below the hall), an unseen wall stops people along the whole edge both ways, and no stairs or ramp lead down. So it is drawn as a part nobody can reach (F-03): the floor stays, and its outer wall, %s, has data-unreached and shows at half opacity. The ledge and the walls of the hall keep full strength. No red arrow belongs on this ledge. The game map draws hall and terrace as one floor, without the ledge."
for e in h:
    if e['id']=='west-terrace': e['text']=t%'wall-1.2'
    if e['id']=='east-terrace': e['text']=t%'wall-56.2'
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
json.dump([{"id":"F004","reply":"fixed","text":"wall-1 is split at (843,836) and (949,836), wall-56 at (1205,836) and (1099,836). The outer piece of each, wall-1.2 and wall-56.2, has data-unreached=\"1\" and shows at half opacity in the preview. The hall's pieces, both ledges and the floor are as they were; no point moved. The handoffs west-terrace and east-terrace now say that nobody gets down and that no red arrow belongs there. Checked against stops.geojson, the height map and the 3D view.","changed":["wall-1","wall-1.1","wall-1.2","wall-1.3","wall-56","wall-56.1","wall-56.2","wall-56.3"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write('''# Map 75/2, round r0 of the run for ticket #323

F004 is fixed: the curved ends of the two north halls are now drawn as parts nobody can reach. Nothing else in the drawing changed.

## Changed
- The outer walls of the two window terraces, wall-1.2 and wall-56.2, have half their opacity (F-03). For this wall-1 and wall-56 were split where they meet the ledges; no point moved.
- The ledges and the walls of the halls keep full strength. The floor of the terraces stays, as F-03 says and as the game map draws it.
- The handoffs west-terrace and east-terrace now say that nobody gets down, and that no red arrow belongs there.

## Why
- The terraces lie at -8.5 yalms, the balcony at -3.6 and the hall at -4.0.
- stops.geojson has an unseen wall along the whole edge, both ways, and reachable.geojson leaves the ground out. The 3D view shows no stairs or ramp.

## Left as it was
- One line stands for the two wall faces at each doorway, on the face of the chamber. The door check therefore finds no line at eight of the ten doors; the openings are there.
- The loose ends lint lists are the sides of doorways.
- Blind niches, pillars, raised floor ornaments and the posts of the teleporters have no line.

## Unsure
- That nobody gets down comes from the data. Nobody has tried it in the game, as far as this folder says.
- F-03 leaves it to an editor when the data gives no way to a part but the game map draws it as floor, as here. The ticket and F004 both take it as out of reach, so it is drawn so. If the editors want the floor itself to look different or to go, that needs a remark.
''')
