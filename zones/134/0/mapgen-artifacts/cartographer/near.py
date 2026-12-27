import re
s=open('out/drawing.svg').read()
B={'west':(640,1340,712,1372),'south':(1055,1400,1085,1465),'xarc':(700,770,832,826),'gate':(1165,580,1325,600)}
for i,d in re.findall(r'<path id="([^"]+)"[^>]* d="([^"]+)"',s):
    t=d.split(); 
    for k,b in B.items():
        r=[(n,p) for n,p in enumerate(t) if (m:=re.match(r'[ML]?(\d+),(\d+)',p)) and b[0]<=int(m[1])<=b[2] and b[1]<=int(m[2])<=b[3]]
        if r and i.startswith(('floor-1','wall-t')) and i[6:]in('','1') or r and i.startswith('wall-t'): print(k,i,len(t),r)
