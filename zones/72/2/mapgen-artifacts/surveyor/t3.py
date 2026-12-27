import json
d=json.load(open('out/trim.json'));o=d['trims'][0]['ops']
o[-1]={"op":"drop","names":["ar_kaite00","ar_kaite01"],"why":"the four rock faces outside, beside the towers: no floor, not on the game map"}
json.dump(d,open('out/trim.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for r in h:
    if r['id']=='scenery-north': r['text']=r['text'].replace('two rock faces','four rock faces')
    if r['id']=='outer-arc': r['text']=r['text'].replace('The data has no walkable floor there','walkable.geojson has no floor there')
    if r['id']=='doorways': r['text']="Between the halls the floor narrows to doorways about 2 map units (8 px) wide in walkable.geojson. The game map draws these openings as wide as the corridors; R-06 wants the true width. The wall preview has gaps there."
h.append({"id":"east-door","for":["cartographer","reviewer"],"text":"The east corridor ends at a closed door at (280, 248). The data has no floor behind it and brief.md lists no exit. The game map closes the corridor there.","applies_to":{"box":[271,245,281,251]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Survey of 72/2, Alzadaal Undersea Ruins, r0

## Trims

One trim, `halls`. The great hall, its corridors and the three small chambers have no storey over them, so one picture shows all floor.

- `cut`, 3 yalms over the floor: ceilings, arches and wall tops.
- `notfloor`, 7.5 to 25 yalms: tops of cornices, mouldings and arches. Seen in 3D in the great hall and two corridors, they are trim on sheer walls with no way up. This covers all level 1 and 2 pieces of that height, also those brief.md lists as crossing the floor.
- `notfloor` for the domes of one tower outside the arches, which the data counts as floor.
- `drop` of the domed towers and the four rock faces north of the arches: only a view, not on the game map.

## Cover

Passes: 99.65% of the target, 99.35% of all floor. What stays hidden is small: posts at the basins, door frames. "Floor no picture shows" lists one place, the tower domes at (1092, 782) px; left out on purpose.

The wall lines were previewed with the default settings. They follow the halls and leave the doorways open. The outer arc north of the arches is traced too; handoff `outer-arc` says what to do.

## Remarks and findings

None this round.

## Unsure

- `north-drop`: the north end of the hall lies about 4.5 yalms lower behind a sheer edge. I found no stairs, so I cannot say how players get down or back. The game map does not show the drop.
- `south-stairs`: the corridor with stairs behind the south door is in the data as walkable floor, but not on the game map. I kept it; an editor may want it left out.
- `outer-arc`: whether the paved strip outside the arches can be walked. The data gives no floor there, and I followed that and the game map.
""")
