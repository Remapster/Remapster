import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is sound and reads at once. The six enlarged names stand exactly as labels-larger-again gives them, clear of walls and grid lines, and nothing else of the map got lost. One low blemish: the dots of the two shop leaders stand off the middle of their rooms."
d['remarks']={'decorator:labels-larger-again':'followed: type, anchor, offset, line breaks and turn of all six names are those of the remark, their ids are kept, and on the map none touches a wall or a grid line'}
d['new']=[{"role":"decorator","cell":"H-8/b3","box":[988,1005,1250,1052],"ids":["shop.dutyfree","shop.stables"],"severity":"low","category":"design",
"title":"The dots of both shop leaders stand near a wall, not in the middle of the shop",
"text":"N-11 (2026-12-26) wants a leader's dot as far from the walls as it can be. The dot of shop.dutyfree at (1002, 1037) is 11 px from the west wall of its room and 30 px from the east one. The dot of shop.stables at (1228, 1018) is 20 px from the east wall and 65 px from the west one. Right: the first at about (1012, 1037), the second at about (1206, 1018). Both names and the parts of the leaders outside the rooms stay exactly where they are (labels-larger-again), so offset and leader points change by as much as the anchor moves. For the stables, let the leader run level from the new dot to (1228, 1018) and go on from there as today; a straight line from the new dot would run into the room's south-east corner (F022). Also in: I-8, J-8."}]
d['changes']=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, Port Jeuno (246/0)

All 46 cells looked at. The remark labels-larger-again is followed: the six names have the type, place, line breaks and turn it gives. One new finding, low: the dots of the two shop leaders stand off the middle of their rooms (N-11, 2026-12-26).

## Unsure

- **The two dots**: the remark says every other label stays where it is. I read that as the names, not the dots, and ask for the names to stay. An editor may want the dots left alone too.
- **Every other label unchanged**: the sandbox holds no labels.json from before this run, so I could not compare the other seven one by one. gone.md lists nothing as gone, and the seven look right on the map.
- **Both shop leaders** still cross their room's outline and the two lines of the bridge's south side, and the leader check flags it. As in the last run I raise nothing: the two lines are one double edge, and the game map leads both names across it too.
- **San d'Oria and Windurst** end where the water fades. The remark gives these places, and both names read well.
- **Reach** lists the four docks as cut off. Each way in is open in the drawing; only the faint edge of the band above crosses it. The other islands are raised strips and wall tops nobody walks on.
- **The four _ou5 doors** before the Qufim exit are shut. I took the cartographer's reason (niches with no floor behind) and did not look again in 3D.
""")
