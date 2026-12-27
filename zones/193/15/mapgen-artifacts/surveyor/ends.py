import re
s=open("views/walls-all.svg").read()
P=[]
for d in re.findall(r'\bd="([^"]+)"',s):
  n=[float(x) for x in re.findall(r'-?\d+\.?\d*',d)]
  P.append((list(zip(n[::2],n[1::2])),re.sub(r'[-\d., ]','',d)[:8]))
for x,y in((928,512),(960,800),(1184,704),(1056,1152),(1152,1440),(704,1504),(1408,349)):
  print(x,y,[(p[0],p[-1]) for p,_ in P if min(abs(p[0][0]-x)+abs(p[0][1]-y),abs(p[-1][0]-x)+abs(p[-1][1]-y))<45])
