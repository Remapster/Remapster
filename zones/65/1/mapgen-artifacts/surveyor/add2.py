import json
p='out/trim.json';d=json.load(open(p));f,g=d['trims']
ops=f['ops']
i=[k for k,o in enumerate(ops) if o.get('names')==['rogoku_base_h']][0]
cells={ (212-5,227.5,210.5,231.5):0}
prs=[([207.7,228.4,209.9,230.6],[-11,-5]),([193.2,215.1,195.4,217.3],[-11,-5]),([151,223.7,154,227.5],[-11,-5]),([198.8,254.1,201.7,258],[-11,-5]),([166.5,271.3,169.4,275.2],[-11,-5]),([263.7,254.2,267.6,257.8],[-11,-5]),([310.2,317.2,314.4,320.9],[-11,-5]),([282,206.8,285.6,210.2],[7,13])]
ops[i:i+1]=[{"op":"notfloor","box":b,"h":h,"why":"tops and rims of the jar-shaped clay prison cells; the floor inside them stays"} for b,h in prs]
ops[-1]={"op":"notfloor","box":[222,187.5,226.5,195],"h":[-3,4],"why":"top of the tunnel at the door _1t1, over the way"}
g['target']=[{"source":"main"}]
g['exclude']=[{"source":"main","box":b,"h":[-8.3,-4.5]} for b in ([176.5,261.5,186.5,274.5],[198,213.8,207.2,226.2],[273,263,283.5,265.8],[287,268.3,289.8,279.3],[321.5,277.2,332.5,279.7],[335.3,284.2,337.7,295.3])]
g['why']="the same map with the creek footbridges and platforms taken away: the ground, creek and banks under them"
g['ops'][1]['names']+=["_hasi3_ha","hasi3_tesuri1","hasi3_tesuri2"]
json.dump(d,open(p,'w'),indent=1)
