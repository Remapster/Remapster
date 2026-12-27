import json
t=json.load(open('out/trim.json'))
c,h=t['trims']
c['why']="all the tunnels, chambers and both round huts, their rock ceilings and roofs taken off"
R=[{"source":"main","box":[120,140,166,184],"h":[-5,30]}]
c['exclude']=R
c['ops'][0]['why']+="; also the ramp over the north-west hut, which is past the exit to the Temple of Uggalepih"
r={"name":"exit-ramp","why":"the ramp past the west exit to the Temple of Uggalepih, which winds up over the north-west hut",
"target":[dict(R[0])],
"ops":[{"op":"cut","above":3,"why":"the rock ceiling of the ramp"},dict(c['ops'][1])]}
t['trims']=[c,r]
json.dump(t,open('out/trim.json','w'),indent=1)
