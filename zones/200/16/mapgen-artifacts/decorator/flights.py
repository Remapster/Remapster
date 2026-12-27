p='out/decor.svg'; L=open(p).read().split('\n'); o=[]
for l in L:
    if l.startswith('<path id="stair-'):
        n=int(l.split('"')[1][6:])
        if n%5==1: o.append('<g id="flight-%d">'%(n//5+1))
        o.append(l)
        if n%5==0: o.append('</g>')
    else: o.append(l)
open(p,'w').write('\n'.join(o))
