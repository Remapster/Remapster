import re
p='out/drawing.svg';s=open(p,newline='').read();n=0
for i in range(116,136):
    s,k=re.subn(r'(<path id="wall-%d"[^>]*?) data-pit="1"'%i,r'\1',s);n+=k
open(p,'w',newline='').write(s);print(n,s.count('data-pit'))
