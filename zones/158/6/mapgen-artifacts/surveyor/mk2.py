import json,subprocess
subprocess.run(['true'])
t=json.load(open('out/trim.json'))
Q=[([256,240,271.5,256],0,'north-east'),([256,256,271.5,271.5],4,'south-east'),([240,256,256,271.5],8,'south-west'),([240,240,256,256],12,'north-west')]
W="shelves in the rock wall 6 yalms or more over the way in the %s, between turn %d and the next: nobody can climb to them"
b=t['trims'][0]
b['ops']=b['ops'][:1]+[{"op":"notfloor","box":[271.5,200,405,300],"h":[-14.0,-4],"why":"shelves in the rock walls of the hall and corridors, 2 to 7 yalms over the floor: a step is at most 1 yalm, so nobody gets onto them"}]
for q,o,n in Q:
    lo=-24+o-1
    b['ops'].append({"op":"notfloor","box":q,"h":[round(lo+1+6.31,2) if o else -15.49, round(lo+16,2)],"why":"shelves in the rock wall of the round chamber in the %s, 3.5 yalms or more over its floor or its first way up: nobody can climb to them"%n})
for k in range(1,9):
    T=t['trims'][k]; T['ops']=T['ops'][:1]
    for q,o,n in Q:
        lo=16*k-24+o
        T['ops'].append({"op":"notfloor","box":q,"h":[round(lo+6.31,2),round(lo+15,2)],"why":W%(n,k)})
# seam at the north: base shows the first way up as far as level 0 goes
b=t['trims'][0]
b['target'].insert(2,{"source":"main","level":0,"box":[256,240,271.5,256],"h":[-8.99,-4]})
NW=['0:95','0:2','0:5','0:189','0:194','0:198','0:202']
for k in range(1,8):
    t['trims'][k]['ops'].insert(1,{"op":"keep","ids":[NW[k-1]],"box":[253,240,257,252],"h":[16*k-9.5,16*k-5.7],"why":"the top end of this turn at the seam in the north, which the cut would take because the turn starts 16 yalms lower right beside it"})
for k in range(1,8):
    t['trims'][k]['ops'].insert(2,{"op":"drop","box":[256,240,258,252],"h":[16*k-20.5,16*k-9.5],"why":"the ceiling over the start of this turn at the seam in the north, left standing because the cut is averaged with the turn's top end beside it"})
b['ops'].insert(1,{"op":"keep","ids":["0:100"],"box":[256,240,264.5,249],"h":[-9,-6.2],"why":"the end of the first way up, where it comes to lie over the chamber: the cut would take its edge"})
json.dump(t,open('out/trim.json','w'),indent=1)
t['trims'][8]['ops']=[o for o in t['trims'][8]['ops'] if not (o['op']=='notfloor' and o['box'][0]==240)]
json.dump(t,open('out/trim.json','w'),indent=1)
