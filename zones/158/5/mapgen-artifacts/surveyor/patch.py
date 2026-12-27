import re
s=open('scratch/gen.py').read()
s=s.replace("json.dump(","""W="bulges of the rock wall that encloses the ramp, 2 to 7 yalm over it: nobody can stand there"
S=[("north",[250,240,263.5,243.6],-15),("north-east",[264.8,241,271,246.6],-9),("east",[268.7,249,271.5,263],-9),("south-east",[265,265.4,271,271],-13),
   ("south",[248.5,268.4,262,271],-15.2),("south-west",[241,265.4,247.2,271],-14),("west",[240.5,249,243.4,263],-12),("north-west",[241,241,247.2,246.6],-10)]
N=[{"op":"notfloor","box":b,"h":[lo,122],"why":n+" side: "+W} for n,b,lo in S]
T[0]["ops"]+=N
json.dump(""",1)
open('scratch/gen.py','w').write(s)
