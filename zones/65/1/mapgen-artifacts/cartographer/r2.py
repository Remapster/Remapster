import re
s=open('out/drawing.svg').read()
def one(i): 
    m=re.search(rf'<path id="{re.escape(i)}"[^>]*/>\n?',s);assert m,i;return m
def sub(i,a,b):
    global s
    m=one(i);assert m[0].count(a)==1,(i,a,m[0][:400]);s=s[:m.start()]+m[0].replace(a,b)+s[m.end():]
def after(i,x):
    global s
    m=one(i);s=s[:m.end()]+x+'\n'+s[m.end():]
print(one('wall-12')[0][-60:],one('wall-13')[0][:140],one('floor-9')[0])
m=one('floor-1')[0]
print([x for x in re.findall(r'(?:\S+ ){3}L?1212,1471(?: \S+){4}',m)],[x for x in re.findall(r'(?:\S+ ){3}L?1221,1471(?: \S+){4}',m)])
for f in('floor-32','floor-33'): sub(f,'data-layer="context"','data-layer="context" data-covered="yes"')
sub('wall-12','1212,1471','1210,1472');sub('wall-13','1221,1471','1222,1472 L1222,1463')
m=one('floor-1')
if re.search(r'1221,1471 L1212,1471',m[0]): sub('floor-1','L1221,1471 L1212,1471','L1222,1463 L1222,1472 L1210,1472')
else: sub('floor-1','L1212,1471 L1221,1471','L1210,1472 L1222,1472 L1222,1463')
m=one('floor-9');s=s[:m.start()]+re.sub(r' d="[^"]*"',' d="M1210,1472 L1222,1472 L1222,1505 L1210,1505Z"',m[0])+s[m.end():]
J=[('wall-38','890,768 893,768','902,768 899,768'),('wall-4','544,1178 544,1181','544,1190 544,1187'),('wall-14','1211,1344 1213,1344','1222,1344 1219,1344'),('wall-12','1210,1472 1213,1472','1222,1472 1219,1472')]
n=106
for w,a,b in J:
    for p in(a,b):
        after(w,f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="M{p.replace(" "," L")}"/>');n+=1
open('out/drawing.svg','w').write(s)
