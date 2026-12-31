import json
p='out/handoff.json'; h=json.load(open(p))
h=[e for e in h if e['id']!='south-tunnel-one-way']
for e in h:
    if e['id']=='south-tunnel-closed':
        e['text']="Remark south-tunnel-closed: the south tunnel in H-9 ends with one straight natural wall (wall-10) at y 1099, where an unseen wall stops people in the game. The original goes on south of it; here that floor and its walls are left out on purpose (E-11), though walkable.geojson, the texture and the game map still show floor there down to y 1280. Nothing belongs south of y 1099: no exit label, name, arrow or decoration."
        e['applies_to']={"box":[1004,1085,1070,1286]}
h.insert(2,{"id":"threshold-marker-outside","for":["decorator","reviewer","editor"],"text":"The marker dynamis_threshold, set by hand at (1035, 1113), now lies south of the closing wall at y 1099, outside the drawn floor. Its data names zone 26, the original. The brief lists it among the points the floor must hold, but remark south-tunnel-closed goes before that. Question for the editor: should the marker be left out on this map, or moved north of the wall?","applies_to":{"box":[1025,1100,1045,1125]}})
json.dump(h,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Report, 42/3, round r0

This map is an alternate of 26/3. This run is for a regeneration ticket, with one new remark and no open findings.

## Remarks

- **south-tunnel-closed (done, new):** the south tunnel in H-9 now ends at y 1099. One straight natural wall (`wall-10`) runs from (1012, 1099) to (1037, 1099) and meets `wall-6` and `wall-t61a68` at their ends. The floor south of it, the rest of those two side walls and `wall-8` are gone. The tunnel north of the wall is unchanged. This replaces the end wall at y 1280 of the last run, and answers that run's question about y 1099.
- **north-gate-closed (done in the last run, kept):** the north tunnel in I-7 ends at its gate with `wall-9` at y 877.

## Kept

- Everything else is as this run found it, with `floor-3` (H-8/a4) from master.
- `svgq.py finish` is clear. It still names one loose end and four ways to 42/1 and 42/2 with no drawn floor; the approved original has them too.

## Unsure

- **Marker `dynamis_threshold` at (1035, 1113):** it was set by hand and now lies south of the new wall, outside the floor. The brief wants the floor to hold it, but the remark goes before that. The handoff asks the editor whether to leave it out or move it.
- **Unseen wall at y 1099:** the data has it stop only people who come from the north, and nothing shows there in 3D. The wall follows the remark, which was tried in the game.
""")
