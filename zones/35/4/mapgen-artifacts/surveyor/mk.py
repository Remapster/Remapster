import json,sys
above=float(sys.argv[1])
halls=[("south-west",192,384),("south-east",320,384),("north",256,144),("east",384,240),("west",128,240)]
ops=[{"op":"notfloor","box":[x-5,y-5,x+5,y+5],"h":[5.2,30],"why":f"{n} hall: the ring 14 yalm up and the stack of devices hanging in the middle, ornaments nobody can reach"} for n,x,y in halls]
ops.append({"op":"cut","above":above,"why":"the towers and ceilings over the halls and arms, and the outer walls where they lean in over the floor's rim from 2 yalm up"})
json.dump({"format":"remapster-trim/2","trims":[{"name":"halls","why":"the five halls, each with its outer ring, raised middle and one arm: all one level","target":[{"source":"main"}],"ops":ops}]},open("out/trim.json","w"),indent=1)
