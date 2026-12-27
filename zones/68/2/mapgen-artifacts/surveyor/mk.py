import json
B=[([230,222.4,363.5,273],-31.3,"roots and rock shoulders across the eastern tunnels, 5 yalm and more over the floor"),
([116,205,206,315],-3.1,"tree roots, branches and rock shoulders over the north-western chambers, floor at -8"),
([241,263,305,302.5],-32.1,"roots and rock shoulders over the south-central tunnels"),
([277.5,283,331,318.5],-27.9,"roots over the south-eastern tunnels and chamber"),
([296.8,214,338,236],-34.0,"roots over the north-eastern tunnels"),
([208.5,229.8,222.5,253],-31.1,"roots over the tunnel north of the long corridor"),
([340,247,369.8,267.3],-34.0,"roots and rock shoulders over the tunnels to the east chamber"),
([212,209.8,297.7,316],-5.9,"roots over the three sloping tunnels to the surface"),
([263.4,210.2,278.5,309.3],-20.3,"roots over the lower part of two sloping tunnels"),
([217.5,260.8,262.2,310.5],-17.3,"roots over the bends of the sloping tunnels"),
([297.1,245.1,310.9,249],-33.2,"root arch over the crossing, 5 yalm up"),
([249.1,277.2,292.7,282],-33.2,"root arch over the crossing"),
([169.5,242.2,174.3,251.2],-17.3,"roots over the sloping tunnel to the pool cave"),
([293.1,304.2,297,310.9],-30.2,"root arch over the crossing"),
([227,265.3,235,268.2],-33.1,"rock lip on the back wall of the small cave, over its shelf"),
([325,244,333,246.6],-33.1,"rock lip on the back wall of the small cave, over its shelf"),
([261,276,269,278.6],-36.1,"rock lip on the back wall of the small cave, over its shelf"),
([277,260,285,262.6],-36.1,"rock lip on the back wall of the small cave, over its shelf"),
([194.2,233.5,198.2,238.3],-15.2,"roots over the sloping tunnel"),
([251.8,246.5,254.9,251.3],-34.2,"root arch over the corridor"),
([225.2,244.7,228.2,249.5],-34.2,"root arch over the corridor"),
([162,261.4,169,269.2],-31.5,"rock ceiling and roots over the pool cave"),
([275.9,312,279.2,315.3],-31.1,"roots over the tunnel")]
ops=[{"op":"cut","above":2.5,"why":"rock ceilings, roots and branches over the tunnels and chambers"}]
ops+=[{"op":"notfloor","box":b,"h":[h,25],"why":w+"; nobody gets up there"} for b,h,w in B]
json.dump({"format":"remapster-trim/2","trims":[{"name":"cave","why":"all tunnels and chambers: one floor, no way lies over another","target":[{"source":"main","level":0}],"ops":ops}]},open('out/trim.json','w'),indent=1)
