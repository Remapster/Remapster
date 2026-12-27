import json,copy
t=json.load(open('out/trim.json'))
nf=[{"op":"notfloor","box":b,"h":[-16.3,-15.9],"why":"SIMULATION ONLY"} for b in ([211,214,237,234],[275,214,301,234],[211,278,237,298],[275,278,301,298])]
ramp={"op":"cut","above":2,"box":[217,185,263,208],"why":"overhanging side walls of the winding ramp"}
for n,extra in (("a",[]),("b",[ramp])):
    c=copy.deepcopy(t); c["trims"][0]["ops"]+=extra+nf; json.dump(c,open(f'scratch/sim_{n}.json','w'))
