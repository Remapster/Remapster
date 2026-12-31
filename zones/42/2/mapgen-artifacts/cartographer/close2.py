import re
p='out/drawing.svg'; s=open(p).read()
def get(i): return re.search(r'<path id="%s" [^>]*? d="([^"]*)"'%i,s)
def put(i,d):
    global s
    m=get(i); s=s[:m.start(1)]+d+s[m.end(1):]
def between(d,a,b):
    t=re.sub('[ML]','',d).split(); i=t.index(a); return t[i:t.index(b,i)+1]
line=lambda t:'M'+' L'.join(t)
N=['953,639']+between(get('wall-tf89b1')[1],'957,643','1092,659')+['1096,654']
E=['1115,674']+between(get('wall-1')[1],'1105,686','1120,746')+['1126,751']
S=['1110,771']+between(get('wall-2')[1],'1105,766','1056,837')
W=['933,660']+between(get('wall-3')[1],'941,670','980,744')+['958,765']
B=['974,786']+between(get('wall-4')[1],'996,767','1042,837')
for i,t in (('wall-tf89b1',N),('wall-1',E),('wall-2',S),('wall-3',W),('wall-4',B)): put(i,line(t))
# closings, each with one mid point bowed 1-2 px into the tunnel
nw,ne,se,sw='941,648','1107,663','1119,762','965,776'
fl=get('floor-1')[1]; holes=fl[fl.index('Z')+1:]
ring=N+[ne]+E+[se]+S+B[::-1]+[sw]+W[::-1]+[nw]
put('floor-1',line(ring)+' Z'+holes)
ids=[int(x) for x in re.findall(r'id="wall-(\d+)"',s)]; n=max(ids)+1
new=''
for a,m,b in ((W[0],nw,N[0]),(N[-1],ne,E[0]),(E[-1],se,S[0]),(B[0],sw,W[-1])):
    new+='<path id="wall-%d" data-layer="walls" class="rm-s-wall" d="%s"/>\n'%(n,line([a,m,b])); n+=1
k=s.index('<path id="wall-35"'); s=s[:k]+new+s[k:]
open(p,'w').write(s); print(new, ring)
