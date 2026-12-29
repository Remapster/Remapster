import re
p='scratch/draw.py'; s=open(p).read()
names=['floor-north-chamber','floor-west-corridor','floor-east-corridor','floor-west-chamber','floor-east-chamber','floor-middle-corridor','floor-hall-north','floor-hall-south','floor-machine-ring','floor-machine-ramp']
for n,k in enumerate(names,1): s=s.replace(f"'{k}'",f"'floor-{n}'")
s=s.replace("'wall-south-arcade'","'wall-1'").replace("'ledge-hall-drop-east'","'ledge-1'").replace("'ledge-machine-ring'","'ledge-2'")
for a,b in [('995,859','995,860'),('1053,859','1053,860'),('995,869','995,868'),('1053,869','1053,868'),('1019,893','1020,893'),('1029,893','1028,893'),('955,899','956,899'),('965,899','964,899'),('1083,899','1084,899'),('1093,899','1092,899'),('1019,960','1020,960'),('1029,960','1028,960')]: s=s.replace(a,b)
open(p,'w').write(s)
