f="""
bz=np.zeros(hh.shape,bool)
for x0,y0,x1,y1 in [(563,1330,600,1398),(940,1380,1004,1421),(1064,1350,1140,1389),(1250,1350,1328,1389)]: bz[(y0-V0)*4:(y1-V0)*4,(x0-U0)*4:(x1-U0)*4]=1
gnd=(hh>0)|(bz&(hh>-.35))
"""
s=open('scratch/draw.py').read()
s=s.replace("g=lambda x:x[::1,::1]\n",f).replace("(hh>-.35)[::2","gnd[::2"); open('scratch/draw.py','w').write(s)
m=open('scratch/m3.py').read().replace("def disk(n)",f+"def disk(n)").replace("low=(hh>-.35)&","low=gnd&"); open('scratch/m3.py','w').write(m)
