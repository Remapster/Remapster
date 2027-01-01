import re
s=open('drawing.svg').read()
def d(i): return re.findall(r'-?\d+,-?\d+',re.search(r'id="%s"[^>]* d="([^"]*)"'%i,s).group(1))
bed=d('wall-2')+['977,961']+d('wall-3')+['1074,961']+d('wall-4')+d('wall-5')+['1087,1071']
L=['<path id="water.stream" data-layer="water" class="rm-f-pond" d="M'+' L'.join(bed)+' Z"/>']
for n,i in (('west',6),('middle',7),('south',8),('south-east',9)):
    L.append('<path id="water.pond-%s" data-layer="water" class="rm-f-pond" d="M%s Z"/>'%(n,' L'.join(d('wall-%d'%i))))
p='out/decor.svg';t=open(p).read()
a='<g id="cave" data-name="Cave">\n'
assert a in t and 'water.stream' not in t
open(p,'w').write(t.replace(a,a+'\n'.join(L)+'\n'))
