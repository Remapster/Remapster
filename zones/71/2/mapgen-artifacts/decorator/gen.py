# one square drawn once, mirrored to all four (T-07)
import re
p='out/decor.svg'; s=open(p).read()
sq={'pit-north-west':('nw',0,0),'pit-north-east':('ne',1,0),'pit-south-west':('sw',0,1),'pit-south-east':('se',1,1)}
for g,(k,mx,dy) in sq.items():
    X=lambda x:({934:1126,936:1124}.get(x,2061-x)) if mx else x
    Y=lambda y:y+256*dy
    def path(pts,close=False): return 'M'+' L'.join(f'{X(x)},{Y(y)}' for x,y in pts)+(' Z' if close else '')
    o=[]
    def add(id,layer,cls,d): o.append(f'<path id="{id}.{k}" data-layer="{layer}" class="{cls}" d="{d}"/>')
    for n,ys in (('n',range(829,863,5)),('s',range(930,965,5))):
        add('stairs-'+n,'stairs','rm-s-stair',' '.join(path([(800,y),(819,y)]) for y in ys))
    dec='rm-s-decoration'
    add('bay','decorations','rm-f-paper',path([(936,877),(977,877),(977,915),(936,915)],True))
    add('bay-middle','decorations',dec,path([(934,896),(979,896)]))
    add('stand-side','decorations',dec,path([(846,877),(846,915)]))
    add('gate-line-n','decorations',dec,path([(890,852),(915,852)]))
    add('gate-line-s','decorations',dec,path([(890,940),(915,940)]))
    add('stall-n','decorations','rm-f-paper '+dec,path([(839,821),(839,836),(863,836),(863,821)]))
    add('stall-s','decorations','rm-f-paper '+dec,path([(839,971),(839,956),(863,956),(863,971)]))
    s=re.sub(rf'(<g id="{g}"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(o)+'\n'+m[2],s,flags=re.S)
open(p,'w').write(s)
