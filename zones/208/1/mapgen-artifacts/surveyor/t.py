import json
C="cornice of the stone walls, about 6 yalm over the floor: nobody gets up there"
nf=[([90,142,144,166],[13.5,14.3],"west corridor: "+C),
([379,112.2,401,165],[21.5,22.3],"north-east corridor: "+C),
([311,87,361,136],[13.5,16.8],"north-east hall: "+C),
([282,135,326,230],[13,16.2],"great hall, the corridor north of it and the ledge round its pillars: "+C),
([135,184,249,216],[5.5,8.7],"west hall and its side ways: "+C),
([154,282,198,326],[5,8.1],"square hall in the south-west: "+C),
([280,326,296,424],[5.5,6.7],"south hall: "+C),
([309,402,334,430],[7.2,9.9],"wooden beams under the ceiling of the south-east chamber"),
([250,374,263,426],[4.5,6.9],"poles hung under the ceilings of the two west chambers"),
([278,443,293,458],[8.5,10.5],"ledge inside the shaft in the ceiling, 15 yalm over the floor"),
([299.8,170.2,308.3,178.6],[7.5,10.5],"inside of the north brick pillar of the great hall, which is solid"),
([299.8,199,308.3,207.6],[7.5,10.5],"inside of the south brick pillar of the great hall, which is solid")]
t={"format":"remapster-trim/2","trims":[{"name":"caves","why":"the whole map: one walkable storey of tunnels, halls and chambers",
"target":[{"source":"main","level":0}],
"ops":[{"op":"cut","above":3,"why":"cave ceilings, the stone roofs of halls and corridors, and the beams and cornices under them"}]+
[{"op":"notfloor","box":b,"h":h,"why":w} for b,h,w in nf]}]}
json.dump(t,open('out/trim.json','w'),indent=1)
