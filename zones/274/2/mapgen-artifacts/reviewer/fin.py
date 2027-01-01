import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="All three points of the ticket are on the map: corridors 14 px and chambers 48 px, Ra'Kaznar Inner Court beside its Elevator, and the recess round the west hall's west door. Every way is open, walls join and the exit to Woh Gates is named. The loose patches on the twelve ramps are gone too, so nothing is left open."
d['remarks']={k:"followed" for k in ("cartographer:corridors-as-wide-as-map-1","cartographer:ticket-2026-12-31","decorator:ticket-2026-12-31")}
d['new']=[]
d['changes']=[
 {"id":"F001","status":"fixed","why":"looked at all twelve ramps: each changes from shade to shade in one clean edge, with no loose patch before it"},
 {"id":"F003","status":"fixed","why":"the wall steps out to x 514 on both sides of the west door, from y 1021 to 1083 with slanted corners, floor in it, and the door gap is 12 px; it agrees with the texture map and the game map"}]
c=d['coverage']
c['L-8']="east hall; the way out to Woh Gates is open and 14 px wide, north door open; the wall steps in beside the exit as the walkable floor does, the wider bay is only on the game map"
c['I-7']+="; svgq calls it far from its lift, but it is the first line of the block whose leader starts below"
c['H-6']+=", so the drops the check names there have no line"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
