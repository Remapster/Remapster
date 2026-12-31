import re
p='out/decor.svg'; s=open(p).read()
def path(d,closed):
    o=[]
    for a,b,c,e in [((837,1375),(820,1365),(815,1374),(832,1384)),((891,1375),(908,1365),(913,1374),(896,1384)),((858,1429),(858,1449),(870,1449),(870,1429))]:
        f=lambda q:f"{q[0]+d},{q[1]}"
        o.append(f"M{f(a)} L{f(b)} L{f(c)} L{f(e)} Z" if closed else f"M{f(a)} L{f(b)} M{f(c)} L{f(e)}")
    return ' '.join(o)
for n,d in(('west',0),('east',320)):
    for i,c in((f'beams-fill-{n}',1),(f'beams-{n}',0)):
        s,k=re.subn(r'(<path[^>]*\bid="'+i+r'"[^>]*\bd=")[^"]*',lambda m:m[1]+path(d,c),s); assert k==1,(i,k)
open(p,'w').write(s)
