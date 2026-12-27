import json
p='out/handoff.json';H=json.load(open(p))
for h in H:
    if h['id']=='reached-floor-wrong':
        h['text']=h['text'].replace("This zone has no exit, which may be why the search began in the wrong place.","The likely cause: the zone has no exit, and the marker maw_abyssea_right at (620, 358) px lies less than 1 map unit from this ledge, 16 to 19 yalm over the valley. With max_drop 0 a search that starts there cannot get down.").replace("from a point on the plateau.","from a point on the plateau, such as verdical_conflux_1 at (643, 388) px, height 0.")
        assert "likely cause" in h['text'] and "conflux_1" in h['text']
json.dump(H,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read().replace("132/0, r1","132/0, r2")
s+="""
## Round r2

- The cover fails for the same reason: `below` has a target of 0, because the walkable data did not change. The trims did not change either.
- Likely cause, not proven, as I cannot see how the search picks its start: it began at the marker `maw_abyssea_right`, (620, 358) px. That lies less than 1 map unit from the reached ledge, whose floor there is at 16 to 19 yalm. `max_drop` is 0 in `frame.json`, so nothing leads down to the valley.
- Fix: make the walkable data again with `verdical_conflux_1`, (643, 388) px, height about 0, as the start. That point is on the valley floor, which counts as unreached now.
- A way to a pass that I did not take: remove `below`, or move its cut into `plateau`. The gate would then pass on the 26.9 square map units of the ledge alone, while the floor and the wall lines stay wrong. This is for the coordinator or the editors to decide.
"""
open(p,'w').write(s)
