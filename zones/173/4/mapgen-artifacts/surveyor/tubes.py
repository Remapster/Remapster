import json
t=[("NW chamber wall",[193.4,223.9,199.3,230.0],2.9),("NW chamber north wall",[204.7,220.7,206.8,226.6],7),
("north wall",[212.4,219.1,216.8,227.2],3.9),("north wall",[229.2,221.0,231.7,228.2],2.5),("north wall",[235.0,220.9,237.0,226.4],4.5),
("east chamber NE wall",[282.0,225.4,288.7,231.3],2.9),("east chamber east wall",[285.4,236.7,291.3,238.8],7),
("west chamber west wall",[156.7,273.2,162.6,275.3],7),("west chamber SW wall",[159.6,280.7,166.0,286.5],2.9),
("west chamber south wall",[177.2,285.4,179.3,291.2],7),("west chamber SE wall",[184.7,282.0,190.6,288.8],2.9),
("south chamber west wall",[204.4,290.3,212.7,294.9],1.8),("south chamber SW wall",[215.6,299.0,220.6,304.7],2.2),
("south chamber south wall",[227.9,299.5,234.1,308.2],5.5),("south chamber SE wall",[232.8,294.1,240.6,302.5],2.8),
("south chamber east wall",[237.2,290.5,242.4,293.4],7)]
d=json.load(open('out/trim.json'))
for n,b,h in t:
    d['layers'][0]['ops'].append({"op":"notfloor","box":b,"h":[h,13],"why":f"small burrow high in the {n}: a dead-end hole nobody can climb to, not on the game map"})
json.dump(d,open('out/trim.json','w'),indent=1)
