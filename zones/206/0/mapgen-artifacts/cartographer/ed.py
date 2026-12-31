s=open('scratch/draw.py').read()
s=s.replace("(680,958),(736,958)]","(680,958),(725,958),(725,992)]")
s=s.replace("M736,958 L829,958 L829,1098 L736,1098 Z","M725,992 L829,992 L829,1064 L725,1064 Z")
open('scratch/draw.py','w').write(s)
