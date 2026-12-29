import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="Halls, chambers and corridors now stand apart and are joined by short, narrow necks as in the data. The three platforms and the twelve columns are drawn where the heights and the texture have them. All four open findings are fixed, and I found no new fault."
d["changes"]=[
 {"id":"F001","status":"fixed","why":"Platforms with their disc stand at (960, 1024), (960, 1088) and (960, 1152); the north and the south one have four posts on the pedestals of the height map, the middle one has none."},
 {"id":"F002","status":"fixed","why":"All twelve columns are there: ten of r 6 and two of r 4, on the round feet that the heights and the texture show."},
 {"id":"F003","status":"fixed","why":"All 22 doorways are necks about 5 px long and 8 px wide between the lines. Every one is open, the walls join and the floors end at the necks."},
 {"id":"F004","status":"fixed","why":"All ten lines run from y 1081 to 1095, 14 px long, about the middle of the corridor and clear of its walls."}]
json.dump(d,open(p,'w'),indent=1)
