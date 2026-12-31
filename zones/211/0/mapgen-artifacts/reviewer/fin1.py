import json
p="out/review-delta.json"; d=json.load(open(p))
d["summary"]="The bed of the chamber and the passage is a pond now, up to its shore all round, and the shelves beside it are the only floor. The exit is open and named, both banks fade out with the way, and the step on the east shelf has its ledge. All three findings are fixed and nothing new was found."
d["new"]=[]
d["changes"]=[
{"id":"F001","status":"fixed","why":"The floor is off the bed and water.bed fills it with the pond colour, from ledge to ledge and up to the rim, with no pale strip between fill and line. At the exit no line crosses it and it fades out with the banks. Whether the game looks so is a question for an editor."},
{"id":"F002","status":"fixed","why":"ledge-t8745f stands on the step and joins the wall at both ends. Running it on to (1390,1486) is right: the height map has the edge steep there too, -34.7 to -33.5 within 8 px at y 1456."},
{"id":"F003","status":"fixed","why":"Both ledges run on level past the exit and fade out together with the outer walls."}]
json.dump(d,open(p,"w"),indent=1,ensure_ascii=False)
