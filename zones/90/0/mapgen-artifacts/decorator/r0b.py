import json
s=open('out/decor.svg').read()
a='cx="998" cy="657.5" r="2.5"';assert a in s
open('out/decor.svg','w').write(s.replace(a,'cx="998" cy="657.5" r="2"'))
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='boulders-not-seen':
        e['id']='boulders-place'
        e['text']="Two small circles mark the boulders of door _2i4, the larger on the largest rock at 998,657.5, in the gap between the two round ends of the bank (F002). The real rocks are about 2 px wide, so the marks are larger than they are, and the smaller circle at 1002,658.5 stands for the small rocks beside it and is no trace. When they open is not known."
h+=[{"id":"road-in-bay","for":["reviewer"],"text":"road.southwest-bay follows the line of road-in-bay-f11, 8 px wide with rounded ends. The texture shows the track about 3 to 5 px wide; the width is the one the remark asks for and that of the other roads. It joins no other road on purpose.","applies_to":{"feature":"road.southwest-bay"}},
{"id":"maw-name","for":["reviewer"],"text":"The label teleport.maw_present_left:90, Pashhow Marshlands [S], came over from the original and is taken out: on this map it named the zone itself, and its leader ran through the right name. The maw here leads to Pashhow Marshlands (109), as exits.json has it. That name keeps its place and has the original's leader, as it stands 87 px from the maw. Its dot is 5.6 px from wall-4, as on the approved original.","applies_to":{"box":[1300,885,1440,1045]}}]
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F001","reply":"fixed","text":"Drawn as road.southwest-bay, one rm-f-road piece 8 px wide with rounded ends, along the points of road-in-bay-f11, which lie on the track in the texture. It joins neither road.southwest nor the gate.","changed":["road.southwest-bay"]},
{"id":"F002","reply":"fixed","text":"The view from above and the height map show the gap where you say. The larger circle is now centred on it at 998,657.5; a smaller one at 1002,658.5 stands for the small rocks beside it. Neither lies on the ends of the bank any more.","changed":["boulder.north-way-1","boulder.north-way-2"]}
],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Pashhow Marshlands [S], 90/0, round r0: decorator

One remark and two findings, all done. One more fault was found and put right.

## Changed
- road-in-bay-f11 and F001: the short road in the bay at F-11 is drawn, 8 px wide with rounded ends, as a piece of its own.
- F002: the boulders at H-5 now stand in the gap between the two ends of the bank, the larger one at 998,657.5.
- The maw at K-8: the name Pashhow Marshlands [S] is taken out. It came over from the original and named this zone itself. The right name, Pashhow Marshlands, keeps its place and now has the leader.
- All else is as it was: ponds, older roads, gates, hut, tower, marsh names and exits.

## Unsure
- Maw: the regeneration brought the wrong name in, so the next one may bring it again. The dot of the leader is 5.6 px from the wall, as on the original.
- Boulders: the marks are larger than the real rocks, which are about 2 px wide. When they open is not known.
- Outpost: the name stays out, because the guard house is gone, nobody can enter the new tower and this game map does not print it. An editor may want it, as the campaign fort marker stands there.
- Whether people can enter the hut at F-5 was not checked.

## Checks
- `svgq.py labels`: all 10 labels clear.
- `svgq.py leaders` names the dot of the maw's leader, see above.
- `svgq.py decor-check` names the gates, the hut and the tower, because they lie on walls. That is meant.
""")
