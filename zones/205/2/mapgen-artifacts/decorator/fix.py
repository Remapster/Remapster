import re
p='out/decor.svg';s=open(p,encoding='utf-8').read()
v=[(978,981),(1024,968),(1060,984),(1072,1022),(1060,1056),(1045,1088),(1012,1071),(966,1048),(980,1018)]
m=[((a[0]+b[0])//2,(a[1]+b[1])//2) for a,b in zip(v,v[1:]+v[:1])]
d=f"M{m[-1][0]},{m[-1][1]} "+" ".join(f"Q{a[0]},{a[1]} {b[0]},{b[1]}" for a,b in zip(v,m))+" Z"
s=re.sub(r'(id="shaft-glow".*? d=")[^"]*',lambda k:k[1]+d,s)
s=s.replace('cy="1145" r="7"','cy="1145" r="6"').replace('cy="1145" r="2.5"','cy="1145" r="2"')
open(p,'w',encoding='utf-8').write(s)
