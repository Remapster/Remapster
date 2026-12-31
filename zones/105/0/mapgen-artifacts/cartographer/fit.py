import re
s=open('scratch/mounds.py').read()
i=s.index("    y0,x0=int((c[1]-45)");k=s.index("    out.append(")
s=s[:i]+'''    best=(9e9,)
    for dy in range(-14,15,1):
        for dx in range(-14,15,1):
            q=c+(dx,dy);v=[]
            for r in (14,18,22,26):
                t=np.radians(np.arange(0,360,10));z=L[((q[1]+r*np.sin(t))*N).astype(int),((q[0]+r*np.cos(t))*N).astype(int)]
                z=z[~np.isnan(z)];v.append(np.median(np.abs(z-np.median(z))))
            best=min(best,(sum(v),q[0],q[1]))
    pk=best[1:]
'''+s[k:]
s=s.replace(",'| top',round(float(np.nanmax(w)),1)","")
open('scratch/mounds.py','w').write(s)
