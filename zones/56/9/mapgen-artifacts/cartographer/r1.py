import re,json
s=open('out/drawing.svg').read()
new=[("G-8 rocks","935,1037 928,1045 928,1049 931,1050 934,1049 937,1050 941,1049 942,1047 940,1043 941,1038"),
("","922,1063 923,1069 926,1069 929,1064 926,1061 924,1061"),("","917,1050 915,1052 917,1057 919,1057 921,1056 922,1053 920,1050"),
("I-7","1112,912 1107,916 1107,919 1110,922 1114,922 1117,920 1116,914"),("","1136,917 1133,920 1134,924 1138,925 1141,922 1140,918"),("","1128,936 1122,939 1123,944 1132,945 1135,942 1134,938")]
P=[[tuple(map(int,p.split(','))) for p in t.split()] for _,t in new]
sgn=lambda c:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(c,c[1:]+c[:1]))>0
fl=re.search(r'id="floor-1"[^>]*? d="([^"]+)"',s).group(1)
R=[[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',x)] for x in fl.split('Z') if x.strip()]
print('exterior',sgn(R[0]),'holes',{sgn(r) for r in R[1:]}); want=sgn(R[1])
P=[c if sgn(c)==want else c[::-1] for c in P]
D=['M'+' L'.join(f'{x},{y}' for x,y in c)+' Z' for c in P]
k=max(map(int,re.findall(r'id="wall-(\d+)"',s)))
W=[f'<path id="wall-{k+1+i}" class="rm-s-wall" data-layer="walls" d="{d}"/>' for i,d in enumerate(D)]
s=s.replace(fl,fl+' '+' '.join(D)); 
i=s.index('</g>',s.index('<g id="tunnels"')); s=s[:i]+'\n'.join(W)+'\n'+s[i:]
s=s.replace('L726,1056 L717,1056"','L726,1056 L720,1056"').replace('L746,1056 L755,1056"','L746,1056 L752,1056"')
open('out/drawing.svg','w').write(s); print([f'wall-{k+1+i}' for i in range(6)])
