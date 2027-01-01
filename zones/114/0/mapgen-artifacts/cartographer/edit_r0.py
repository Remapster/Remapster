import re
p='out/drawing.svg';s=open(p).read()
def pts(d):return [tuple(map(int,a.split(','))) for a in re.findall(r'-?\d+,-?\d+',d)]
def area(q):return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(q,q[1:]+q[:1]))
m=re.search(r'<path id="floor-1"[^>]* d="([^"]+)"',s);d=m.group(1)
outer=area(pts(d.split('Z')[0]))
print('outer',outer,'pond',area(pts(d.split('Z')[1])))
new=d
for i in range(1,6):
    l=re.search(r'<path id="ledge-%d"[^>]* d="([^"]+)"'%i,s).group(1);q=pts(l)
    if area(q)*outer>0:q=q[::-1]
    new+=' M'+' L'.join('%d,%d'%a for a in q)+' Z'
s=s.replace(d,new)
for i in range(1,6):s=s.replace('id="ledge-%d" data-hole="1"'%i,'id="ledge-%d" data-pit="1"'%i)
add='''<path id="ledge-8" class="rm-s-wall_built" data-layer="walls" d="M1040,1067 L1046,1066 L1050,1068 L1052,1071 L1052,1076 L1049,1078 L1044,1078 L1040,1076"/>
<path id="ledge-9" class="rm-s-wall_built" data-layer="walls" d="M1013,1036 L1013,1044"/>
<path id="ledge-10" class="rm-s-wall_built" data-layer="walls" d="M972,1076 L980,1076"/>
'''
k='<path id="wall-42"';assert s.count(k)==1
s=s.replace(k,add+k);open(p,'w').write(s)
