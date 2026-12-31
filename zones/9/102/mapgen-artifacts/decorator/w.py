import json
H=[
("shrine-half",["cartographer","reviewer"],"The shrine is drawn as the data has it: the north half, closed by a straight line where the data is cut (y 1306). South of it is the half-round gap in the floor data, left as plain floor. From the south the 3D picture shows a hollow half shell over a round opening, in the whole zone too. Question for an editor: what stands there in the game?",[1004,1286,1044,1318]),
("lift-ring",["reviewer"],"The lift is a ring without a fill, as people stand on it. The four small circles round it are the pillars, which the trim cuts away; they show in the 3D picture. The steps of half a yalm round them are left out.",[1006,1006,1042,1042]),
("teleport-name",["reviewer"],"Beaucedine Glacier is a teleport on the platform with no zone line, so its name is small and pale and has no exit arrow (N-02). The brief marks it as leaving only.",[736,868,912,928]),
("rubble-blocks",["reviewer"],"Three plain blocks stand for the fallen column and slabs, simplified. They lie south of the wall line, in the part nobody can reach. Whether people can get over the heap is untried in the game.",[1139,1000,1165,1036]),
("south-room-treads",["reviewer"],"Three real steps lie south of the shrine, over about 1.3 yalm in all. The ring steps beside them are under 1 yalm and have no line, so the treads stand free on the floor.",[1015,1324,1033,1336])]
json.dump([{"id":i,"for":f,"text":t,"applies_to":{"box":b}} for i,f,t,b in H],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Decorator, map 9/102, round r0

There were no remarks and no findings. The zone has no game map for this map, so shapes come from the texture map, the height map and the 3D pictures. There is no water.

## Drawn
- Stairs: the platform in the square room, two flights in the east corridor, three steps in the south room.
- Landmarks: the lift with its four pillars, the shrine, four stone stumps in the south room.
- Decorations: three fallen blocks behind the wall line in the east corridor.
- Labels: Beaucedine Glacier at the teleport, Elevator at the lift. Both names come from the brief.

## Unsure
- Shrine: the data has only its north half. An editor who knows the place should say what stands south of it.
- Rubble: nobody has tried in the game whether people can get over it.
- Door _i9d at the lift has nothing to see in the pictures, so nothing is drawn for it.
- The three steps in the south room could be left out if they read badly without a ledge line.
""")
