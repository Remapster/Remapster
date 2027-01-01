import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id'] in('headlands','land-behind-ponds-drawn'): e['meant']=True
    if e['id']=='towers-no-floor':
        e.pop('meant',None)
        e['text']=e['text'].split(' The exits z388')[0]+" The exits z388, z38a and z38c lie under the towers, so their names belong to the towers and no way to them is drawn. The drops that svgq lists there, up to 13 yalms, are the sides of the hidden stairways: they get no line."
    if e['id']=='small-rocks':
        e['text']+=" The floor now has a hole in each of the 32 drawn rocks and three long ridges, so bare paper shows inside (F-05). They are raised rock, no pits or ponds: no fill, and no stencil is needed inside them."
h.append({"id":"lake-island-unreached","for":["decorator","reviewer"],"meant":True,"applies_to":{"box":[774,1127,794,1144]},"text":"The island in the lake is floor that nobody reaches, with a line at half opacity (F-03). The game map shows it."})
json.dump(h,open('out/handoff.json','w'),indent=2,ensure_ascii=False)
r=open('out/report.md').read().replace('# East Sarutabaruta, 116/0, run of 2026-12-30, round r0\n\n## This round','# From the run of 2026-12-30\n\n## Round r0',1)
new='''# East Sarutabaruta, 116/0, run of 2026-12-31, round r0

## This round
- horutoto-towers-no-floor: already so in the drawing I got, and left so. At all three places the field runs on, with no room, ring, doorway or stairs, and the cliff line is unbroken north of the north tower and east of the east tower.
- west-way-open-end: still holds. floor-1 ends at x 667, open from (667,531) to (667,550).
- One change of my own: the 32 drawn rocks and three long ridges had floor inside their outlines. They are solid rock that nobody gets onto, so the floor now has a hole in each and bare paper shows there (F-05). No line moved. It touches floor-4, floor-5 and floor-6 only.
- Every line of stops.geojson has a drawn line within 6 px, by a script; I did not look at each one.

## Unsure in this round
- The parts of the brief that name the trims `field` and `stairs` do not fit my folder, which has L0 and L1 and no walls.svg. So nothing was compared with the traced lines.
- svgq finish lists 164 drops with no line. The tallest, 4.7 to 13 yalms, are the hidden tower stairs, left out as the remark asks. The others are 2.9 yalms or less; I did not look at each.
- The 13 loose ends are the known open ends: the west way, five terrace ends, the land behind the ponds and the coast.
- A slight step in the floor's tone still shows at x 684 on the west way. It comes from compose.

'''
open('out/report.md','w').write(new+r)
