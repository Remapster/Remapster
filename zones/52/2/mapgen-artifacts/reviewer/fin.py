import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket's name, Aht Urhgan Whitegate, stands small and pale beside the camp of the Runic Portal. The camp gate and the name Mamool Ja Staging Point are there too. All 69 cells were looked at and no fault was found."
d['remarks']={"decorator:camp-gate":"followed: two closed shapes 1.5 px thick and 2.5 px apart, at y 1309.25 to 1314.75, plain between, from wall to wall; walls and floor go on through",
"decorator:staging-point-name":"followed: two lines, type region, left edge at x 1064, middle at y 1308, clear of walls and of the other names; the tails of two g just reach the grid line, which comes with the place given",
"decorator:whitegate-name":"followed: type door, 40 px east of the portal and as near as the camp's wall allows, clear of the walls, the gate, the other two names and the grid line"}
d['new']=[]; d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
