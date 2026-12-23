s=open("scratch/build.py").read()
a='"Parade\\nGround",[1332,1004],[1332,1004]'; assert a in s
s=s.replace(a,'"Parade Ground",[1094,990],[1094,990]').replace('wrapped and one type smaller to fit on the lawn beside",ty="region"','two types smaller to fit on the lawn beside, where place and region touch the kerb",ty="door"')
open("scratch/build.py","w").write(s)
