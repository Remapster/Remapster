import json
C="rock shelf, 1 to 2 yalm wide, on the shoulder of a standing rock column (li_rob_st2) about 5 yalm over the hall floor: rock nobody can reach (F-05)"
T="rock shelf, under 1 by 2 yalm, over the roof of the tunnel bend (li_tua_4msco1), 9 yalm over its floor: nobody can reach it (F-05)"
col=[(274.4,317,276.1,319,-27.19,-25.69),(194.4,317,196.1,319,-27.19,-25.69),(205,251.9,207,253.6,-27.19,-25.69),(267.9,225,269.6,227,-27.19,-25.69),(251.9,273,253.6,275,-27.19,-25.69),(267.9,369,269.6,371,-23.19,-21.69),(219.9,369,221.6,371,-23.19,-21.69)]
tun=[(275,184,277,184.9,-19.49,-18.69),(243,135.1,245,136,-7.49,-6.69),(295.1,179,296,181,-7.49,-6.69),(312,211,312.9,213,-15.49,-14.69),(248,147,248.9,149,-11.49,-10.69)]
t=json.load(open("out/trim.json"));ops=t["trims"][0]["ops"][:1]
for L,w in((col,C),(tun,T)):
  for a,b,c,d,h,k in L:
    ops.append({"op":"notfloor","box":[round(a-.1,1),round(b-.1,1),round(c+.1,1),round(d+.1,1)],"h":[round(h-.2,2),round(k+.2,2)],"why":w})
t["trims"][0]["ops"]=ops
json.dump(t,open("out/trim.json","w"),indent=1)
B=["cartographer","reviewer"]
H=[
("one-storey",B,"The map is one storey: the trim caves shows all of it. The twelve small patches on level 1 are shelves on rock columns and over the tunnel roofs, no floor: draw none of them.",None),
("hall-ledges",["cartographer","decorator","reviewer"],"A drop of about 4 yalm runs across the whole width of both big halls, near y 345: high in the south (about -28), low in the north (about -33). No ramp was found in the heights across it. The wall lines have gaps along it, but the ledge is one line from wall to wall in each hall. People can only jump down, from south to north.",[200,343,280,348]),
("west-passage",B,"The tunnel south-west of the west hall, with its passage to 193/14 and its short southern end, is not on the game map, but it is real floor. The passage at (176, 376) is open. The southern end at (200, 391) is a closed rock wall, no passage.",[175,355,205,396]),
("exit-end",B,"The way to La Theine Plateau: the zone line lies near (344, 96); the floor runs on past it and is cut straight at (352, 87). That edge is open, no wall.",[340,84,354,100]),
("rock-columns",B,"Holes in the picture inside the halls are standing rock columns cut through 3 yalm over the floor, not pits. The game map does not draw them.",[186,215,298,378]),
("cut-passages",B,"The straight floor ends at (232, 128), (240, 200), (296, 176), (264, 288), (288, 360) and (176, 376) are passages to other maps of the zone, all open.",None),
("removed",["reviewer"],"The trim removes only the rock roof, with the tops of the rock columns and hanging rocks. The game map draws none of these: no shape of it is lost.",None)]
json.dump([dict(id=i,**{"for":f},text=x,**({"applies_to":{"box":b}} if b else {})) for i,f,x,b in H],open("out/handoff.json","w"),indent=1)
