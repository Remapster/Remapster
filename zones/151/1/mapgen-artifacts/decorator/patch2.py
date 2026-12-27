p='scratch/decor.py';t=open(p).read()
a=t.index("    p='M'+' L'"); b=t.index("\n",a)
t=t[:a]+"""    n=len(q);p=f'M{q[0][0]:.1f},{q[0][1]:.1f}'
    for i in range(n):
        o,u,v,w=q[i-1],q[i],q[(i+1)%n],q[(i+2)%n]
        p+=' C'+' '.join(f'{x:.1f},{y:.1f}' for x,y in ((u[0]+(v[0]-o[0])/6,u[1]+(v[1]-o[1])/6),(v[0]-(w[0]-u[0])/6,v[1]-(w[1]-u[1])/6),v))
    p+=' Z'"""+t[b:]
t=t.replace('*1.2','*0.8')
open(p,'w').write(t)
