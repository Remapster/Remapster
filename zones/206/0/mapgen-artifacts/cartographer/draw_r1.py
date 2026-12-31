import re
m=lambda pts:[(x,2056-y) for x,y in reversed(pts)]
d=lambda p:"M"+" L".join(f"{x},{y}" for x,y in p)
cor=[(829,981),(1280,981)]
rw=[(1280,981),(1326,898)]
pn=[(1326,898),(1351,896),(1371,918),(1390,930),(1400,929),(1407,921),(1405,899),(1396,870),(1408,850)]
rn=[(1408,850),(1504,850),(1588,898),(1635,981)]
pe_n=[(1635,981),(1625,1002),(1595,1008),(1575,1018),(1572,1028)]
pe=pe_n+m(pe_n)[1:]
north=cor+rw[1:]+pn[1:]+rn[1:]+pe_n[1:]
floor=north+m(north)[1:]
F='class="rm-f-floor_field"'
w=lambda i,p:f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>\n'
g=('<g id="arena" data-name="Qu\'Bia Arena">\n'
 f'<path id="floor-1" {F} data-layer="floor-L0" d="{d(floor)} Z"/>\n'
 f'<path id="floor-2" {F} data-layer="context" d="M829,981 L752,981 L752,1075 L829,1075 Z"/>\n'
 +w('wall-t0d03f',cor)+w('wall-t77630',rw)+w('wall-ta2b37',pn)+w('wall-tf2fd4',rn)+w('wall-t5338e',pe)
 +w('wall-t97cd0',m(rn))+w('wall-t0d770',m(pn))+w('wall-t36ce1',m(rw))+w('wall-t9f1b3',m(cor))+'</g>\n')
s=open('out/drawing.svg').read()
s=re.sub(r'<g id="(entrance-hall|arena)".*?</g>\n','',s,flags=re.S)
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
