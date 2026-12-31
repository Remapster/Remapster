s=open("scratch/draw.py").read()
for a,b in {"floor-lift-hall":"floor-1","floor-west-chamber":"floor-2","floor-west-corridor":"floor-3","floor-east-corridor":"floor-4","floor-northeast-chamber":"floor-5","floor-dais":"floor-6","floor-south-corridor":"floor-7","wall-door-n":"wall-1","wall-door-s":"wall-2","wall-rockfall":"wall-3","M1146,903 L1139":"M1146,914 L1146,903 L1139","L1158,903\"":"L1158,903 L1158,914\""}.items():
  assert a in s,a; s=s.replace(a,b)
open("scratch/draw.py","w").write(s)
