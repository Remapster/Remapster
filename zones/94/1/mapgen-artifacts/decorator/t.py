import re,subprocess,math
base=open('scratch/keep.svg').read()
# axis points on house centrelines and unit direction
A=((586.6,1083.5),(601.9,1078.4)); B=((591.1,1096.6),(606.5,1091.5))
def seg(P,g):
    (a,b),(c,d)=P; n=math.hypot(c-a,d-b); u,v=(c-a)/n,(d-b)/n
    return f"M{a+u*g:.2f},{b+v*g:.2f} L{c-u*g:.2f},{d-v*g:.2f}"
for g in (1.25,2.5,3,3.5,4,5):
    s=re.sub(r'(id="culinarians-link-sides"[^>]* d=")[^"]*',lambda m:m[1]+seg(A,g)+' '+seg(B,g),base)
    open('out/decor.svg','w').write(s)
    subprocess.run(['./mg','compose','94/1','--preview','--role','decorator'],capture_output=True)
    print(g,seg(A,g),re.search(r'<path id="culinarians-link-sides"[^>]*>',open('preview/map.svg').read())[0])
open('out/decor.svg','w').write(base)
