import numpy as np
H=np.load('scratch/H.npy');A=np.load('scratch/R1.7.npy')>0;W=np.load('scratch/RW1.7.npy')>0
v,u=np.mgrid[0:2048,0:2048]/4
upper=(H>150)
M=np.where((((u<176)&(v>220))|((v>295)&(u<276)))&~upper,W,A)
# ridge falls strip: keep as reached whatever A says
np.save('scratch/M.npy',M)
regs={'W':(96,220,172,306),'SW':(172,302,276,396),'SE':(272,266,366,372),'NE':(312,176,412,270),'N':(244,132,330,206),'NW':(156,156,236,300),'H8':(236,208,280,284)}
for n,(a,b,c,d) in regs.items():
    s=(u>=a)&(u<c)&(v>=b)&(v<d)&~np.isnan(H)
    r=H[s&M];o=H[s&~M]
    print(n,'reach',r.size/16,np.percentile(r,[0,1,50,90,97,99,99.9,100]).round(1),'out',o.size/16,np.percentile(o,[0,1,3,10,50,99]).round(1))
