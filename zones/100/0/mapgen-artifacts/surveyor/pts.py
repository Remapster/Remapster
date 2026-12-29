import sys
a=[float(x) for x in sys.argv[1:]]
u0,v0,u1,v1,s=a
o=[];v=v0
while v<=v1+1e-6:
    u=u0
    while u<=u1+1e-6: o+=[f"{u:.2f}",f"{v:.2f}"];u+=s
    v+=s
print(*o)
