import json
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id']!='spiral-treads']
h+=[{"id":"west-door-exit-label","for":["reviewer"],"applies_to":{"box":[920,940,1232,1090]},"text":"The exit to Upper Delkfutt's Tower is set by hand after the remark exit-upper-delkfutts; the data has no zone line for it. The name is centred at y 1016, 8 px lower than the remark's about 1008, so that the letters stand between the grid lines y 960 and 1088. svgq labels still reports the line y 960, because its text box for three lines is 132 px high and the cell 128; the letters themselves are clear."},
{"id":"west-door-no-treads","for":["reviewer"],"applies_to":{"box":[960,960,1216,1090]},"text":"No treads west of the door at x 1216, on purpose: the remark west-stairs-steps-out takes out the flight at I-8 and the spiral stairs at H-8. The texture and the game map still show them."}]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F005","reply":"fixed","text":"stair-h8-33 is gone. The neighbours stair-h8-32 and stair-h8-34 are gone too, with every other tread of the spiral stairs: the newer remark west-stairs-steps-out asks for that, and the dashed wall-17 is no longer in the floorplan.","changed":["stair-h8-33"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','a').write("""
## Run of 2026-12-31 (regeneration ticket), round r0

- west-stairs-steps-out: done. Taken out are the 9 treads in the corridor at I-8 and all 38 of the spiral stairs at H-8. All other treads stay. What the rounds above say about steps at these two places no longer holds.
- exit-upper-delkfutts: done. A brown arrow points west along y 1024, from x 1168 to 1116. The name "Upper Delkfutt's Tower" stands left of it in three lines, right edge at x 1102. It has no map number, door symbol or red arrow. The name is centred at y 1016, not about 1008: at 1008 the grid line y 960 ran through "Upper".
- F005: fixed. The tread went out with the rest of the spiral stairs.
- Unchanged: the tower outline and the label "Basement".

Unsure of: whether 8 px lower is fine for the exit name. The label check still reports the grid line, as its text box is taller than the letters. The two older points, on "Basement" and on the strength of the tower outline, are still open.
""")
