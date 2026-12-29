exec(open('scratch/gaps.py').read().split("tru=w&(s<50)")[0])
ld,n=nd.label(dr);z=np.bincount(ld.ravel());z[0]=0
print('drawn pieces over 15 px2',[(int(z[i][path]),tuple((o+np.argwhere(ld==i).mean(0)[::-1]/k).round())) for i in np.argsort(-z)[:14] if z[i]>15*k*k])
at=lambda x,y,r=2.5:[int(i) for i in np.unique(ld[int((y-r-o[1])*k):int((y+r-o[1])*k),int((x-r-o[0])*k):int((x+r-o[0])*k)]) if i and z[i]>15*k*k]
main=int(z.argmax())
for l in open('brief.md'):
    m=re.match(r'\| (_07\w) \| \((\d+), (\d+)\)',l)
    if m: 
        a=at(int(m[2]),int(m[3])); 
        if main not in a: print('miasma',m[1],m[2],m[3],'floor pieces',a)
bad=0
for x,y,yaw,wd,kd in json.load(open('scratch/open.json')):
    t=np.radians(yaw);L=LineString([(x-np.sin(t)*4,y+np.cos(t)*4),(x+np.sin(t)*4,y-np.cos(t)*4)])
    if W.intersects(LineString([(x,y),(x+.01,y)])) : print('line on the way under',kd,round(x),round(y));bad+=1
print('arches with a line on them',bad)
