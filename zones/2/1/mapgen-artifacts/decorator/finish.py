import json
p='out/labels.json'; d=json.load(open(p))
for l in d['labels']:
    if l['id']=='water.emfea-waterway':
        l['anchor']['map']=[1358,880]
        l['note']="gamemap: printed at (1560, 865), with a leader to the river. Stands on the paper beside the river instead of the place in water-names.json, for F005 (N-08); moved 8 px right and 5 px up to clear the new shore line (N-06)"
    if l['id']=='water.newtpool':
        l['anchor']['map']=[975,1036]; l['label']['offset']=[-327,-114]
        l['leader']['points']=[[-13,-42],[-89,-114]]
        l['note']="gamemap: printed at (648, 930), with a leader into the pool. Position from water-names.json, 8 px up so that the leader passes above the knoll, for F006 (N-03). The dot moved into the middle of the open water, as the new shore of the big island runs past its old place (N-11)"
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='river-north']
for e in h:
    if e['id']=='river-ends':
        e['applies_to']={'box':[870,455,1600,1595]}
        e['text']="For river-course-water the river fills the cartographer's new shores, traced from the game map, so it lies off the texture and the data's water on purpose. It runs about 20 px past the shore lines at its three open ends (north-west, south, south-east), and compose fades it there. The decorator's own two shore lines in the north are gone, as wall-2 and wall-9 replace them."
    if e['id']=='south-landing-name':
        e['text']="South Landing is printed east of the river at (1615, 1075) on the game map. A leader from there would be about 400 px long and cross the east bank, both sides of the south island and the landing's shore, so the name stays south of the landing, where it was in the last run."
    if e['id']=='water-names-moved':
        e['text']="Emfea Waterway and Newtpool do not stand quite where water-names.json puts them (F005, F006). Newtpool has a leader, though N-08 names water without one, as the name does not fit in its pool. It has two bends, to pass through the narrow part of the landing and end in open water. svgq.py leaders reports that it ends on no drawn floor: it ends on the water it names."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator, map 2/1 Carpenters' Landing, round r0

## Remarks

- river-course-water, done: the river is drawn again from the new shore lines of the drawing. It runs from H-5 through both arms round the south island, which join at K-11, and on to L-12. The seven islands and islets are left out of it. It has no steps of its own: its edge is the shore line everywhere but at the three open ends, where it fades.

There were no open findings.

## Also changed

- The two shore lines the decorator had added in the north are taken out; the drawing has its own there now.
- Emfea Waterway moved 8 px right and 5 px up, clear of the new shore.
- Newtpool's leader ends in the middle of the open water in its pool. Its old end lay beside the new shore of the big island.

The three knoll rocks, the other names and the exits are as they were.

## Unsure

- Newtpool's leader has two bends and runs over the landing for about 130 px. With one bend it would end close to a shore or cross more lines.
- South Landing stands south of its landing, not east of the river as on the game map.
- Jugner Forest stands twice; the game map prints it once for both exits.
""")
