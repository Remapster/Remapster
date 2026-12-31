import re,math
s=open('map.svg').read()
print(len(re.findall(r'id="door-[^"]*-bar"',s)),len(re.findall(r'id="door-[^"]*-arrow"',s)))
want=[(1158,992,'e'),(1184,1030,'s'),(1146,1056,'w'),(1094,1056,'w'),(1056,1158,'s'),(1018,1184,'w'),(992,1146,'n'),(992,1094,'n'),(890,1056,'w'),(864,1018,'n'),(902,992,'e'),(954,992,'e'),(992,890,'n'),(1030,864,'e'),(1056,902,'s'),(1056,954,'s')]
bars=[tuple(4*float(q) for q in m) for m in re.findall(r'id="door-[^"]*-bar"[^>]*? x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',s)]
arr=re.findall(r'id="door-[^"]*-arrow"([^>]*)>',s)
A=[]
for a in arr:
  g=lambda k:float(re.search(r' %s="([\d.]+)"'%k,a)[1])
  t=re.search(r'rotate\((\d+) ([\d.]+) ([\d.]+)\)',a)
  r=tuple(map(float,t.groups())) if t else (0,0,0)
  A.append((4*g('x'),4*g('y'),4*g('width'),4*g('height'),r[0],4*r[1],4*r[2]))
for X,Y,d in want:
  h=d in'ns'
  b=(X-3.5,Y-1.5,7,3) if h else (X-1.5,Y-3.5,3,7)
  a={'e':(X-5.8,Y-6.3,33.6,12,0,0,0),'s':(X,Y-12.1,33.6,12,90,X,Y-5.8),'w':(X+5.8,Y-6.3,33.6,12,180,X+5.8,Y),'n':(X,Y-.5,33.6,12,270,X,Y+5.8)}[d]
  print(X,Y,d,any(all(abs(p-q)<.06 for p,q in zip(b,z)) for z in bars), any(all(abs(p-q)<.06 for p,q in zip(a,z)) for z in A))
print(arr[0]); print(re.findall(r'id="wall-tedf09"[^>]*',s))
