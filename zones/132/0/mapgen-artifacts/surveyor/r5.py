import json
p='out/trim.json';d=json.load(open(p))
d['trims'][0]['why']="the open ground of the plateau and its gorges, without the trees"
json.dump(d,open(p,'w'),indent=1)
p='out/handoff.json';H=[h for h in json.load(open(p)) if h['id']!='reached-floor-wrong']
for h in H:
    if h['id']=='tunnels-gone': h['text']=h['text'].replace("rows 4 to 8 and 10 of the table","rows 4, 5 and 7 to 10 of the table"); assert "7 to 10" in h['text']
    if h['id']=='rows-not-checked': h['text']=h['text'].replace("Rows 2, 3 and 9","Rows 2, 3 and 6"); assert "3 and 6" in h['text']
    if h['id']=='hollow-i7': h['text']="A hollow in the rock, open to the north at (283, 210), runs south under the rock to about (284, 216) and ends there. The walkable data counts it as floor people reach, at -12 to -8. Only the trim below shows it. The game map does not draw it."
H.insert(0,{"id":"rock-counts-as-floor","for":["cartographer","reviewer"],"text":"The walkable data counts nearly all ground as reached, the rock round the plateau and its tops up to 58 yalm too. Do not take the outline of floor-L0 as the edge of the plateau: follow the approved walls of the original 102/0, the plateau picture and the wall lines. The large pieces of levels 1 to 3, such as P296, P180, P103 and P367, are one rock lying in another, and P284 to P289 are single boulders: no bridges."})
H.append({"id":"hidden-rock","for":["reviewer"],"text":"The cover lists 14 patches of 20 square map units or more that no picture shows. I looked at the ten it gives a place for: in each, a rock tile lies over another. The game map draws no way there, so no trim opens them."})
H.append({"id":"small-trees","for":["cartographer"],"text":"The small dots in a line round the open ground of K-8 are trees (rat_w07_h) that the plateau trim leaves standing. Lines round them are no walls.","applies_to":{"box":[310,230,362,290]}})
json.dump(H,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Surveyor report, 132/0, r5

The cover passes on the new walkable data: `plateau` shows 98.2 % of its floor, `below` 100 %, all floor 98.2 %. The margin of `plateau` over the 98 % asked is small.

## What was wrong before

In r0 to r4 the walkable data held only a ledge at E-3. It was made again for r5 and now holds the plateau. The wall lines of `plateau` went from 5694 to 28954 px and follow the rock edges.

## The trims

- `plateau`: the operations are those of the original: only trees are dropped. Its `why` no longer names the Crag of Holla.
- `below`: only the hollow in the rock at I-7. The other eight targets of the original are out: the tunnels and cave mouths have no mesh left, and the Crag of Holla is not there. Its cut stands at a fixed height, -8, in a box round the hollow. It was -6 before, which left some of the low roof (91 % visible).

## Floor no picture shows

14 patches of 20 square map units or more. The ten with a place in the list are rock lying over other rock; the four smaller ones I did not look at. See `hidden-rock`.

## Unsure of

- The data now counts the rock and its tops as reached floor. The levels and the main floor height may come out too high for it. See `rock-counts-as-floor`.
- Many small pieces of level 1 lie along the gorges. I did not look at each.
- Rows 2, 3 and 6 of the table (M-7, I-12, E-3): not compared with the original.
- The brief calls three small ponds no water; the game map draws them. See `ponds-are-water`.

There were no remarks and no findings.
""")
