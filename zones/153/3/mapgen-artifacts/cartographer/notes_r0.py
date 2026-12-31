import json
p='out/handoff.json'; h=json.load(open(p)); D=["decorator","reviewer"]
new={
"pool-shelf":{"id":"pool-shelf","for":D,"applies_to":{"box":[886,768,918,818]},"text":"The shelf beside the south end of the stream is part of the rock now (stream-shelf-wall, F008): one wall, wall-28, along the old line of ledge-8, with no floor behind it. The wall stands straight at the water from (907,779) to (894,805), so no pond edge is needed there. The short jog at (902,813) is where the old wall goes on, as the remark asks."},
"fall-top":{"id":"fall-top","for":D,"applies_to":{"box":[470,1298,526,1388]},"text":"The top of a rock face, 28 yalm over the pond, with no way up. It has a full outline and bare paper inside on purpose (cliff-top-bare, F-05): no floor is missing. It may be the head of a waterfall, but the 3D pictures show no falling water."},
}
h=[new.get(e['id'],e) for e in h]
h+=[
{"id":"hall-step","for":D,"applies_to":{"box":[884,1018,922,1052]},"meant":True,"text":"The line right across the way between the north hall and the middle hall is meant (hall-step-ledge): an upright rock face, about 2.4 yalm high, from wall to wall. The north-west side is the high one. People can drop down to the south-east, not climb back there, so it may want a one-way arrow (E-09). The game map draws no line here."},
{"id":"way-east-slope","for":D,"applies_to":{"box":[1034,620,1090,654]},"text":"The way east to map 2 is a smooth rock slope from about 5 yalm at the passage down to -8 at the pool. Its middle, x 1062 to 1075, is a little too steep to walk up, and the data says that people only arrive here from map 2. It has no sharp edge, so I drew no ledge (W-05). It may want a one-way arrow to the west (E-09), and no brown exit arrow."},
]
json.dump(h,open(p,'w'),indent=1,ensure_ascii=False)
json.dump([{"id":"F008","reply":"fixed","text":"One wall, wall-28, runs along the old line of ledge-8 from 911,770 to 902,813. The floor behind it and the piece of wall-tc6950 between those points are gone; the rest of wall-tc6950 stays. The floor south-east of the stream hung together with the rest only through the shelf, so it is a piece of its own now, floor-9. The sliver of F004 went with the shelf.","changed":["wall-28","ledge-8","wall-tc6950","floor-1","floor-9"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
i=r.index('## This round'); j=r.index('The rest of this report')
r=r[:i].replace(', r1',', r0 of the regeneration run')+'''## This round
- hall-step-ledge: a ledge (ledge-15) right across the way between the north hall and the middle hall, from wall to wall. It follows the points of the remark, but for the east end: that is on the wall corner at (920, 1029), not at (916, 1024). The height map has the step there at y 1030 to 1031, and floor of the upper side runs on down to it.
- stream-shelf-wall and F008: one wall (wall-28) along the old ledge-8, with the floor behind it and the piece of wall-tc6950 between its ends gone. The floor south-east of the stream is a piece of its own now (floor-9), with the same edge as before.
- cliff-top-bare: the floor on the cliff top west of the pond is gone, and its outer wall has full strength. The line down to the pond stays.
- I went through the drops in stops.geojson. All have a line but the way east to map 2: see below.

'''+r[j:]
def sub(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
sub('at one shelf by the stream, round the hillock','across the way between the north and the middle hall, round the hillock')
sub('- The tunnel at (800, 1405) ends closed','- The way east to map 2 has no ledge: it is a smooth slope, too steep to walk up only between x 1062 and 1075, with no sharp edge in the height map or in 3D (W-05). The handoff tells the decorator that it may be one-way.\n- The tunnel at (800, 1405) ends closed')
sub('- Whether the small shelf at the stream (ledge-8) should become wall like the banks of F006.\n','- Whether the short jog in the wall at (902, 813) should be smoothed. The remark and F008 both name that point, so I kept it.\n- Whether people can get back up the step between the two halls. I went by its height of about 2.4 yalm and the simulated walker, not by a try in the game.\n')
open('out/report.md','w').write(r)
