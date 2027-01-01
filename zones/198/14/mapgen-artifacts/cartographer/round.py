import re
f='out/drawing.svg';t=open(f).read()
a='A27,27 0 1 1 1541,1317'
t,n=re.subn(r'(id="wall-t6181a"[^>]* d=")[^"]*"',lambda m:m[1]+'M1541,1307 '+a+'"',t)
t,k=re.subn(r'(id="floor-3"[^>]*L1541,1307) .*? L1541,1317 ',lambda m:m[1]+' '+a+' ',t)
print(n,k);open(f,'w').write(t)
