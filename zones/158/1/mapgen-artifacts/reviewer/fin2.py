import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The name Tenth Floor now stands where the game map prints it. The step lines on the two spirals and on the short flight to the platform are right: the ground there has real steps. Nothing else changed and nothing new was found."
d["new"]=[]; d["remarks"]={}
d["coverage"].update({"I-9":"basin and water unchanged; treads of the east stairs right by F-08","J-9":"corridor mouth open, treads right by F-08","I-10":"east stairs unchanged, treads right by F-08","J-10":"east stairs unchanged, treads right by F-08; dashed end wall right by F-07"})
d["changes"]=[
{"id":"F004","status":"fixed","why":"Tenth Floor stands at about (1024,413), where the game map prints it, as a place name without the tildes, clear of the tower outline and of the grid lines."},
{"id":"F005","status":"accepted","why":"The decorator's refusal is right: the ground has steps, so F-08 asks for the lines. In 3D from (838,838) at eye height, yaw 315, the way up to the platform is a plain staircase between its side walls; from (866,1236) and (1180,1236) low risers cross both spirals. The height map agrees on the west spiral: along a line from (852,1248) to (812,1252) it goes up in level treads about 1 yalm deep, by 0.16 to 0.32 yalm each. From above the steps vanish, as all of it has one texture. The game map leaves both spirals out, so it says nothing about steps. Whether 158/6 lacks lines it should have is a question for that map."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 after the zone review, map 158/1

F004 is fixed. F005 is accepted as drawn: the step lines stay. No new findings.

The missing name Tenth Floor was on the game map all along; my earlier reviews of this map should have raised it and did not.

## What I am unsure of

- **Steps in the zone (F005).** On this map the steps are real, in 3D and in the height map. The finding says 158/6 leaves its turn plain. I see only this map, so somebody has to check whether 158/6 has the same steps; if so, the lines are missing there.
- **Upper ends of the two stairs.** The treads at the east mouth belong to the flight about 14 yalms above the corridor's floor, and the west flight ends without a line over that floor, as the data is cut there.
- **Basin (I-9).** Water or dry is not settled: the game map and the data's flag say water, the brief's table says plain ground. It is drawn as water.
""")
