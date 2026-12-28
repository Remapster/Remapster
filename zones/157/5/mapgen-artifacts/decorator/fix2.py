s=open('scratch/draw.py').read()
a='t=[((1205,851),(1214,890))]'; assert a in s
open('scratch/draw.py','w').write(s.replace(a,'t=[((1205,851),(1214,890)),((1211,850),(1220,890)),((1216,851),(1225,889))]'))
