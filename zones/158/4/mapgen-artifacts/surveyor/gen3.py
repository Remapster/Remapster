import json,subprocess,sys
subprocess.run([sys.executable,"scratch/gen2.py",sys.argv[1]],check=True)
d=json.load(open("out/trim.json"))
why="behind the rock face of the tower wall: its shelves, and the ramp's slab where it runs on inside the rock; the face is higher than the 1 yalm people climb"
for cn,fx,fy in (("north-west",0,0),("north-east",1,0),("south-east",1,1),("south-west",0,1)):
    for a,b in ((244.8,247.8),(246.3,246.3),(247.8,244.8)):
        x=[240,a] if not fx else [round(512-a,1),272]
        y=[240,b] if not fy else [round(512-b,1),272]
        d["trims"][0]["ops"].append({"op":"notfloor","box":[x[0],y[0],x[1],y[1]],"h":[46,120],"why":cn+" side: "+why})
for o in d["trims"][0]["ops"]:
    if o["op"]=="notfloor": o["why"]=o["why"].split(":")[0]+": "+why
json.dump(d,open("out/trim.json","w"),indent=1)
