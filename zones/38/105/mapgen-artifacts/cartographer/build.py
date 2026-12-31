import re
src=open('walls.svg').read()
A=[('wall-tfc14c','field-north','North field'),('wall-t006b7','field-east','East field'),('wall-te44a3','field-west','West field'),('wall-t42182','field-south','South field')]
def simp(p,e):
    if len(p)<3:return p
    (x1,y1),(x2,y2)=p[0],p[-1];L=((x2-x1)**2+(y2-y1)**2)**.5 or 1e-9
    d=[abs((x2-x1)*(y1-y)-(x1-x)*(y2-y1))/L for x,y in p];i=max(range(1,len(p)-1),key=lambda k:d[k])
    return [p[0],p[-1]] if d[i]<e else simp(p[:i+1],e)[:-1]+simp(p[i:],e)
o=''
for num,(id,g,n) in enumerate(A,1):
    d=re.search('id="%s".*? d="([^"]+)"'%id,src).group(1)
    p=[tuple(map(int,q)) for q in re.findall(r'(\d+),(\d+)',d)]
    k=max(range(len(p)),key=lambda i:(p[i][0]-p[0][0])**2+(p[i][1]-p[0][1])**2)
    s=simp(p[:k+1],1.6)[:-1]+simp(p[k:]+[p[0]],1.6)[:-1]
    print(n,len(p),len(s))
    D='M'+' L'.join('%d,%d'%q for q in s)+' Z'
    o+=f'<g id="{g}" data-name="{n}">\n<path id="floor-{num}" class="rm-f-floor_field" data-layer="floor-L0" d="{D}"/>\n<path id="{id}" class="rm-s-wall" data-layer="walls" d="{D}"/>\n</g>\n'
f=open('drawing.svg').read()
open('out/drawing.svg','w').write(f.replace('</svg>',o+'</svg>'))
