import re
p='out/drawing.svg';s=open(p).read()
P=[(833,801),(844,790),(857,782),(870,776),(883,773),(909,773),(922,776),(935,782),(948,790),(959,801)]
B=[(877,826),(878,818),(882,812),(889,808),(896,806),(903,808),(910,812),(914,818),(915,826)]
cnt=0
def rep(pts,new_y,r):
    global s,cnt
    for m in (0,1):
        q=[(2048-x if m else x,y) for x,y in pts]
        for o in (q,q[::-1]):
            t=' L'.join(f'{x},{y}' for x,y in o)
            a,b=o[0],o[-1]; sw=1 if a[0]<b[0] else 0
            n=f'{a[0]},{new_y} A{r},{r} 0 0 {sw} {b[0]},{new_y}'
            c=s.count(t);cnt+=c;s=s.replace(t,n);print(m,a,c)
rep(P,801,85);rep(B,825,19)
open(p,'w').write(s)
