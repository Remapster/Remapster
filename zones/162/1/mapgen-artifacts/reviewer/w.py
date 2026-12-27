import json
d={"format":"remapster-review-delta/1","summary":"in work","remarks":{},"coverage":{
"H-6":"the east leg now fades out before the room, its stair lines stop where the fade starts; the west leg is open as before",
"G-7":"unchanged: rooms and doors match the data","H-7":"wall-33 closes the room fully and joins the outline on both sides; doors unchanged and open"},
"new":[{"role":"compose","cell":"H-10/b3","box":[1002,1279,1014,1283],"ids":["floor-41"],"severity":"low","category":"correctness","title":"A hairline at the end of the south leg's fade",
"text":"Where floor-41 ends, at y 1281, a very faint pale line about 10 px long stays after the floor has faded to paper. It shows at zoom 8 and can hardly be seen at normal size. The north leg, floor-40, has none in the same view. Right: the fade ends in plain paper."}],
"changes":[{"id":"F001","status":"fixed","why":"wall-33 and wall-34 are full wall lines that join the rooms' outlines, and both east legs fade out before them, as on the game map. The west legs are open."}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
