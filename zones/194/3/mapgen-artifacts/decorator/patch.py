s=open("scratch/make.py").read()
s=s.replace("range(1027,1050,5)","range(1030,1051,5)")
s+='''
for a,l in dev.items():
    for n,x,y,dx,dy in l:
        if dx: ds=[f"M{x+dx*(k+1)},{y+dy*(k-1)} L{x+dx*(k-1)},{y+dy*(k+1)}" for k in (4,7)]
        else: ds=[f"M{x-2},{y+dy*k} L{x+2},{y+dy*k}" for k in (7,11)]
        flight(a,f"stairs-device-{n}",ds)
'''
open("scratch/make.py","w").write(s)
