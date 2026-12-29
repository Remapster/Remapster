import json
t=json.load(open("scratch/b1.json")); ops=t["trims"][0]["ops"]
cut=ops.pop()
w="outside of the rock ceiling over the %s ramp (%s), which climbs with it; this step's ramp floor lies below %s"
def r(box,h,n,c,f): ops.append({"op":"notfloor","box":box,"h":[h,10],"why":w%(n,c,f)})
r([236,191,241.5,203],-22.5,"north-west","-30 to -20","-25"); r([241.5,191,243.5,203],-20.5,"north-west","-30 to -20","-22"); r([243.5,191,248,203],-18.5,"north-west","-30 to -20","-19.8")
r([268,223,279,227],-18.5,"south-east","-20 to -30","-19.8"); r([268,227,279,229],-20.5,"south-east","-20 to -30","-22"); r([268,229,279,236],-22.5,"south-east","-20 to -30","-24")
r([279,196,291,203.5],-12.5,"north-east","-20 to -10","-14"); r([279,203.5,291,205.5],-9.5,"north-east","-20 to -10","-11"); r([279,205.5,291,207],-7.5,"north-east","-20 to -10","-9.8")
ops.append({"op":"notfloor","names":["root_*"],"why":"tops of the roots that run along the walls and across the tunnels"})
ops.append(cut)
json.dump(t,open("out/trim.json","w"),indent=1)
