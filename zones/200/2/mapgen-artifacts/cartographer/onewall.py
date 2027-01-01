import re
s=open('out/drawing.svg').read()
a=s.index('<g id="central-chambers"'); b=s.index('</g>',a); g=s[a:b]
def one(old,new):
    global g
    assert g.count(old)==1,old; g=g.replace(old,new)
# solid corners: outlines in the floor
one('L922,962 L896,962 L870,962 L870,955 L893,955 Z','L922,958 L893,958 Z')
one('M922,1022 L922,1043 L903,1043 L903,1050 L893,1050 L893,1029 L870,1029 L870,1022 L896,1022 Z','M922,1026 L922,1043 L903,1043 L903,1050 L893,1050 L893,1026 Z')
one('L963,934 L963,955 L986,955 L986,962 L960,962 L934,962 Z','L963,934 L963,958 L934,958 Z')
one('M934,1022 L960,1022 L986,1022 L986,1029 L963,1029 L963,1050','M934,1026 L963,1026 L963,1050')
for i in ('36','38','41','42','56','57','58','59'):
    g,n=re.subn(f'<path id="wall-{i}" .*\n','',g); assert n==1,i
new={'wall-t58f7e':'M870,958 L922,958','wall-39':'M922,1026 L870,1026','wall-40':'M934,958 L986,958','wall-t39884':'M986,1026 L934,1026',
'wall-32':'M893,934 L893,958','wall-te571a':'M893,1026 L893,1050','wall-t9c850':'M963,958 L963,934','wall-33':'M963,1050 L963,1026'}
def line(m):
    i,d=m[2],m[4]
    if i in new: d=new[i]
    elif i.startswith('wall') and 'data-hole' not in m[0]:
        d=re.sub(r',(955|962)\b',',958',d); d=re.sub(r',(1022|1029)\b',',1026',d)
    return m[1]+i+m[3]+d+'"'
g=re.sub(r'(<path id=")([^"]+)(".*? d=")([^"]+)"',line,g)
open('out/drawing.svg','w').write(s[:a]+g+s[b:])
