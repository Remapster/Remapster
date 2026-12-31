import json
F=[f for f in json.load(open('findings.json'))['findings'] if f['id']=='F002'][0]
json.dump([{"id":"F002","reply":"fixed","text":"The 58 ponds are back on the layer water, class rm-f-pond, with the ids you list; pond-room-526-2 and -4 are unchanged, so there are 60. original.svg is not in my sandbox, so the shapes are not copied from it: each is the closed basin wall of drawing.svg, point for point, as the two ponds that were left are (wall-349, wall-363). The numbers follow the order of those walls in the drawing, which gives 2 and 4 for the two that were left. Please compare shapes and numbers with original.svg. All 50 hollows of the brief's table lie in one of the 60.","changed":F['ids']}],open('out/replies.json','w'),indent=1)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='decor-as-original':
        e['text']="No stairs, name or arrow stands behind any of the 23 closed ways (rows 2 to 24 of the brief's table). Besides the ponds, the decor is as it was placed. labels.json has one label, Misareaux Coast, the zone the undulating confluence leads to; the game map prints no names."
h.append({"for":["reviewer"],"id":"ponds-from-walls","text":"58 ponds were added for F002. Their shapes are the closed basin walls of drawing.svg, not a copy of original.svg, which the decorator does not get. Their numbers follow the order of the walls, so a number may differ from the original's."})
h.append({"for":["reviewer"],"id":"south-rings-dry","text":"The two long closed rings at the south edge, (972, 1350) to (989, 1386) and (1059, 1350) to (1076, 1386), have no pond on purpose: the brief lists no water there, and F002 names none.","applies_to":{"box":[972,1350,1076,1386]}})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report, 289/0 (Escha - Ru'Aun), r0

This run had one finding, F002, and no remarks.

- **F002, missing ponds:** fixed. The 58 ponds are back, so all 60 are drawn. The two that were there are unchanged. Every hollow with water in the brief's table lies in one of them.
- **Label:** Misareaux Coast, below the undulating confluence in H-11, stays where it was placed. It is clear of all lines.
- **Everything else** in the decor is unchanged.

## Unsure

- The original's drawing is not in my folder. I took each pond's shape from the closed wall round its basin, as the two remaining ponds do. The ids are those of F002, but which pond has which number is worked out from the order of the walls. The reviewer can compare both with the original.
- The game map shows no water in the basins. The zone's data does, and the style guide lets the data decide there.
- The two round plinths on the hall's landing are drawn about 4 px nearer the middle than in the texture, by the last run's report. That comes from the approved original, so I left it.
- The last run also saw a faint pointed shape on the game map over the shrine's porch, about (1024, 1040) to (1024, 1145). The original does not draw it, so I left it out.
""")
