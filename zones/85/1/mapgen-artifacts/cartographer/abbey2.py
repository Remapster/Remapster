import re
P='out/drawing.svg'; s=open(P).read()
f1=re.search(r'<path id="floor-1" [^>]*>',s)[0]; f2=re.search(r'<path id="floor-2" [^>]*>',s)[0]
i=f1.index(' M1017,1062 L1014'); h=f1[i:f1.index('"/>')]
s=s.replace(f1,f1.replace(h,'')).replace(f2,f2.replace('"/>',h+'"/>'))
s=s.replace('M776,1108 L776,1114','M776,1108 L776,1115').replace('M776,1126 L776,1132','M776,1125 L776,1132')
open(P,'w').write(s)
