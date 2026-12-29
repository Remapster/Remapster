import json,subprocess
t=json.load(open('scratch/trim-simple.json'))
ops=t['trims'][0]['ops']
arch=[("I-9",280.8,276.8,282.4,278.4,10.45,11.75),("H-10 east end",248.8,316.8,250.4,318.4,2.45,3.75),("F-9 north",204.8,280.8,206.4,282.4,-5.75,-4.25),("H-8 west",244.8,256.8,246.4,258.4,10.25,11.75),("H-9 north",265.6,272.8,267.2,274.4,10.45,11.75),("I-10 south",276.8,325.6,278.4,327.2,10.15,11.75),("G-7 south",212.8,237.6,214.4,239.2,10.15,11.75),("G-10 south",221.6,321.6,223.2,323.2,-5.75,-4.25),("H-8 east",253.6,265.6,255.2,267.2,10.25,11.75),("G-6 north-east",213.6,193.6,215.2,195.2,26.25,27.75),("G-10 east",237.6,316.8,239.2,318.4,-5.75,-4.25)]
new=[]
for n,a,b,c,d,lo,hi in arch:
  new.append({"op":"notfloor","box":[round(a-1.8,1),round(b-1.8,1),round(c+1.8,1),round(d+1.8,1)],"h":[round(lo-2.5,2),round(hi+.4,2)],"why":f"rock over the tunnel mouth at {n}: nobody walks on it, the way runs under it"})
new.append({"op":"notfloor","names":["pba_tent01a","pa_mon02","_pba_maho01a"],"why":"tops of the two tents, the gate and the lamps in I-9"})
t['trims'][0]['ops']=[ops[0]]+new+[ops[1]]
json.dump(t,open('out/trim.json','w'),indent=1)
