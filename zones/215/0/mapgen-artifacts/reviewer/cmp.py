import re
def g(f):
    t=open(f).read(); d={}
    for m in re.finditer(r'<[a-z]+\b[^>]*?\bid="([^"]+)"[^>]*>',t,re.S):
        p=re.search(r'\bd="([^"]+)"',m[0]); d[m[1]]=p[1] if p else ''
    return d
a,o=g('drawing.svg'),g('original.svg'); m=g('map.svg')
for i in 'wall-682 wall-t43ee9.1 wall-627 wall-t97330 wall-t97330.1'.split():
    print(i,'\n DR',a.get(i),'\n MAP',m.get(i),'\n OR',o.get(i))
