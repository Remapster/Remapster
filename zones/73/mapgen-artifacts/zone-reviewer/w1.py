import json
W={"F001":"All three platforms are drawn, each a square with a ring as on 73/3 and 73/6; the two big halls stay empty.",
"F002":"All four platforms are now a square with a ring, the same drawing as on the other maps.",
"F003":"All five platforms have their square. The arrow was moved and keeps clear of the squares and of the round machine.",
"F004":"All four platforms are the light square with a ring; the heavy lines and the dots are gone.",
"F005":"The ten column rings are gone; the level of detail is that of the other maps.",
"F006":"Each arched hall has a red arrow over its ledge, from the hall floor to the lower floor, in the same size as the one on 73/7.",
"F007":"All fourteen doorways are one line with a gap, as on the other maps; the corridors join the chamber walls.",
"F008":"The lines of all flights are 12 px long and centred, as on 73/2 and 73/3.",
"F009":"Both flights are 12 px wide and centred, as on 73/2 and 73/3.",
"F010":"Both flights are 12 px wide and centred, as on 73/2 and 73/3.",
"F011":"The flight is 12 px wide and centred, as on 73/2 and 73/3."}
json.dump({"format":"remapster-review-delta/1","summary":"All eleven findings are fixed. The teleporter platforms, stairs, doorways and one-way arrows are now drawn the same way on all seven maps, and nothing new came up on the five maps that changed.","new":[],"changes":[{"id":k,"status":"fixed","why":v} for k,v in W.items()]},open('out/review-delta.json','w'),indent=1)
