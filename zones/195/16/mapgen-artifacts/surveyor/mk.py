import json
t=json.load(open('out/trim.json'));tr=t['trims'][0];tr['ops']=tr['ops'][:1]
for n,b,f in [("the five linked chambers around M-10",[402,306,446,350],0),("the chamber with coffins at D-5",[113.5,145.5,126.5,158.5],0),("the two side chambers at C-4",[95.5,131,112.5,141],8),("the end chamber at D-4",[130,131,141,141],-8),("the chamber at I-7",[273.5,209.5,286.5,222.5],16),("the chamber at M-7",[401.5,209.5,414.5,222.5],24),("the chamber at B-9",[49.5,273.5,62.5,286.5],0),("the end chamber at L-10",[371,322.5,382,333.5],8)]:
    tr['ops'].append({"op":"notfloor","box":b,"h":[f+3.9,f+12],"why":f"door frame tops and ceiling tops, 4 to 12 yalms over the floor (at {f}) of {n}: nobody stands there"})
json.dump(t,open('out/trim.json','w'),indent=1)
