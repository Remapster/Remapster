import json
p='out/trim.json'; t=json.load(open(p))
L=[([240.4,232,271.8,312.3],3,"great hall, its corridors and the teleporter chamber (floor -4 to 2): cornices, capitals and post tops"),
([204,208,308,231.5],-0.5,"north row (floor -4): cornices, corridor ceilings and lintels"),
([199,231.5,216,264],-0.5,"north-west chamber and ramp (floor -8 to -4): cornices and ramp ceiling"),
([296,231.5,313,264],-0.5,"north-east chamber and ramp (floor -8 to -4): cornices and ramp ceiling"),
([216,247,233,263.5],-12.5,"west dead-end chamber (floor -16): cornices and lintels"),
([280,247,296,263.5],-12.5,"east dead-end chamber (floor -16): cornices and lintels"),
([184,264,240.4,312.4],-7.5,"west row of chambers, its ramps and corridors (floor -16 to -8): cornices and ceilings"),
([271.8,264,328.5,312.4],-7.5,"east row of chambers, its ramps and corridors (floor -16 to -8): cornices and ceilings"),
([184,312.4,328.5,361],-12.5,"south chambers and entry ramp (floor -20 to -16): cornices, ceilings and lintels")]
t['trims'][0]['ops']=t['trims'][0]['ops'][:1]+[{"op":"notfloor","box":b,"h":[h,20],"why":w+"; nobody can get up there"} for b,h,w in L]
json.dump(t,open(p,'w'),indent=1)
