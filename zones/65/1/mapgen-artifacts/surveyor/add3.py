import json
p='out/trim.json';d=json.load(open(p));f,g=d['trims']
for o in f['ops']:
    if o.get('box') in ([207.7,228.4,209.9,230.6],[193.2,215.1,195.4,217.3]): o['h']=[-8,-3]
for n,b,h in (("_1t4",[301.5,333,306.5,339],[-1.5,4]),("_1t5",[301.5,365,306.5,371],[-7.5,-2]),("_1t3",[133,293.5,139,298.5],[-4.5,1])):
    f['ops'].append({"op":"notfloor","box":b,"h":h,"why":f"top of the tunnel at the door {n}, over the way"})
json.dump(d,open(p,'w'),indent=1)
