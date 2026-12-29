import re
src=open('scratch/slope.py').read().split("    for lim in")[0]
src+='''
    for name,pt in SAD2[k].items():
        for sm in (1.0,1.5,2.5):
            H2=ni.gaussian_filter(np.polyval(c,g),sm); gy,gx=np.gradient(H2,0.5); S2=np.degrees(np.arctan(np.hypot(gx,gy)))
            i,j=int((pt[1]-v0)*10),int((pt[0]-u0)*10); r=[]
            for side in ('n','s'):
                M=np.ones_like(S2,bool); jj={'A':280,'B':288,'C':328}[k]; q=int((jj-v0)*10)
                if side=='n': M[q+3:]=False
                else: M[:q-3]=False
                f=(q-50 if side=='n' else q+50)
                for lim in np.arange(20,75,.5):
                    m=ni.label((S2<lim)&M)[0]
                    if m[i,j] and m[f,j]==m[i,j]: break
                r.append(float(lim))
            print(k,name,pt,'smooth',sm*.5,'yalm: least limit from north/south',r,'h',round(H2[i,j],1))
'''
src=src.replace("from scipy.sparse","#")
src=re.sub(r"^SAD=.*$","SAD2={'A':{'saddle':(252.3,280),'hill side':(250,280),'rock tip':(248,280),'east':(254.3,280)},'B':{'saddle':(275.5,288),'rock tip':(280,288),'east':(282.5,288),'west tip':(272,288)},'C':{'low':(260,328),'mid':(258,328),'rock':(256,328),'west low':(253.5,328),'east':(262,328)}}",src,flags=re.M)
exec(src)
