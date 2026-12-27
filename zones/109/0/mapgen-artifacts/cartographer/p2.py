s=open('scratch/draw.py').read()
s=s.replace("    i=max(c,key","    x,y=q.representative_point().coords[0]; hh=float(np.nanpercentile(f[int((y-402)*k):int((y-398)*k),int((x-402)*k):int((x-398)*k)],90))\n    print('mound' if c else 'NO TRACED LINE',[round(v) for v in q.bounds],round(q.area),round(hh,1))\n    if hh>-20: continue    # a tree's crown\n    i=max(c,key",1)
open('scratch/draw.py','w').write(s)
