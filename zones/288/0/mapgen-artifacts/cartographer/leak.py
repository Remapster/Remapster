import io,contextlib
src=open('scratch/flood.py').read().split('for deg in')[0]
exec(src)
f=np.load('scratch/f35.npy')
lim=math.tan(math.radians(35))*.3125+.09
# contacts: reached strip cell next to reached R cell with step<=lim
t=np.zeros_like(f)
for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
    o=np.roll(Rm&f,(dy,dx),(0,1));z=np.roll(H,(dy,dx),(0,1))
    t|=S&f&o&(abs(H-z)<=lim)
g=nd.binary_dilation(t,iterations=3);lab,n=nd.label(g)
print('contacts',n)
# for each strip piece (S & above 1.5y) which are reached when flooding with an erosion for body radius?
for er in(1,2,3):
  for deg in(40,45,50):
    L_=math.tan(math.radians(deg))*.3125+.09
    gy=np.maximum(abs(H-np.roll(H,1,0)),abs(H-np.roll(H,-1,0)));gx=np.maximum(abs(H-np.roll(H,1,1)),abs(H-np.roll(H,-1,1)))
    good=ok&nd.minimum_filter(ok,3)&(np.hypot(gx,gy)<=math.tan(math.radians(deg))*.3125+.09)
    e=nd.binary_erosion(good,iterations=er)
    lb,_=nd.label(e,np.ones((3,3)));s=np.bincount(lb[Rm&e]);s[0]=0;m=s.argmax()
    w=nd.binary_dilation(lb==m,iterations=er)&good
    hi=S&(H>1.7)
    print('body',er*.3125,'deg',deg,'R',round((w&Rm).sum()/(Rm&ok).sum(),3),'high strip',round((w&hi).sum()/hi.sum(),3))
    np.save(f'scratch/b{er}_{deg}.npy',w)
