import json
p='out/drawing.svg';s=open(p).read()
a='M904,1198 L908,1193 L920,1193 L922,1202 L918,1214 L909,1217 Z';assert s.count(a)==1
open(p,'w').write(s.replace(a,'M904,1198 L909,1217 L918,1214 L922,1202 L920,1193 L908,1193 Z'))
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='manustery-bank': e['text']="The bank south of the Manustery and the ridge to its east are raised ground: full outline, bare paper inside, no floor. Their lines end free at (1060,1245) and (1061,1204): the building stands between them. Between those two ends the floor's edge has no line and runs just inside the building, near x 1056 to 1059, so the gold shape has to cover it."; e['for']=['decorator','reviewer']
    if e['id']=='small-outcrop': e['text']="The small closed shape west of the Manustery is the top of an outcrop: bare paper inside, no floor, as on the game map."; e.pop('meant',None)
    if e['id']=='farm-outcrop': e['text']+=" Its line is paler, with the field round it."
h.append({"id":"farm-field","for":["decorator","reviewer","editor"],"text":"The field of the Dhalmel Farm is drawn as a part nobody can reach (F-03): its west and north bank and the rock have paler lines, its floor stays. The deck's edges and the road's edge keep full strength. Open question for an editor: can people get into the field in the game? Unseen walls stop people at the deck's edges, and posts with ropes stand across the top of the ramp at (1088,755). But the ramp itself runs down to the grass without a step, from 5.2 to 0 yalm, the data has its upper half as reached, and stops.geojson has no wall across it. If there is a way down, take data-unreached off wall-tad6d6 and wall-t59d9e.","applies_to":{"box":[916,714,1101,976]}})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([
{"id":"F021","reply":"fixed","text":"The bank, the ridge and the outcrop are cut out of floor-1 along their lines and show bare paper, like the rock by the lake. The lines are as they were. Between the free ends at (1061,1204) and (1060,1245) the floor's edge runs just inside the Manustery, so its gold shape has to cover it. One difference from the finding: at x 1064 to 1070, y 1214 to 1236 the height map shows a shelf at 2.5 yalm, level with the ground round the building, not raised. It is about 2 yalm wide, shut in by the ridge, the cliff and the building, and the game map does not show it as street, so I took it out with the rest.","changed":["floor-1"]},
{"id":"F022","reply":"fixed","text":"data-unreached=\"1\" is on wall-tad6d6 and wall-t59d9e; wall-1, the deck's edges and the walls beside the stairs keep their strength. I know of no sure way in, but one place is open: the ramp at (1088,755 to 781) runs down to the grass without a step, and stops.geojson has no wall across it, though ropes hang across its top. The handoff farm-field asks an editor.","changed":["wall-tad6d6","wall-t59d9e"]}
],open('out/replies.json','w'),indent=2,ensure_ascii=False)
p='out/report.md';s=open(p).read()
s=s.replace("## The run of 2026-12-23, round r0","""### Round r1
- F021: the bank south of the Manustery, the ridge at its north-east end and the small outcrop west of it are no longer street floor. They show bare paper inside their old lines. A shelf about 2 yalm wide between the building and the ridge went with them: it is level with the ground round the building, but shut in on all sides.
- F022: the west and north bank of the farm field and the rock in it have paler lines, as nobody seems to get in.
- Unsure: whether people can walk down the ramp at (1088,755) into the farm field. Ropes hang across its top, but the data shows no wall there and the ramp has no step. An editor who tries it in the game can settle it.
- The soft shadow along the outer foot of the bank and ridge is gone from the preview, as compose draws none where bare paper lies above the line. The other hills on this map have none either.

## The run of 2026-12-23, round r0""",1)
s=s.replace("- The data has the ground of Dhalmel Farm out of reach, behind unseen walls along the deck. Its walls keep full strength, as before; F-03 could ask for paler ones.\n","")
open(p,'w').write(s)
