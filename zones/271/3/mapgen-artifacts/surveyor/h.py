import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='middle-door':
        e['text']="Door _pie. In 3D a sheet of rock stands across the way here, and the same one at the doors of both passages: it looks like the closed door itself. The floor runs on under it and the game map draws the way as open cave, so it is an opening in one floor, not the door of a room: no line across. That it opens in play is not checked in the data."
json.dump(h,open(p,'w'),indent=1)
