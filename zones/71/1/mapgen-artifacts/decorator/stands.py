import re
p='out/decor.svg'; s=open(p).read()
for n,x in (('nw',965),('n',1010),('ne',1055),('sw',965),('s',1010),('se',1055)):
    top=n[0]=='n'
    edge,end,far=(948.5,949.5,964) if top else (1099.5,1098.5,1084)
    new=(f'<path id="stand-{n}-fill" data-layer="landmarks" class="rm-f-paper" d="M{x},{edge} V{far} H{x+28} V{edge} Z"/>\n'
         f'<path id="stand-{n}" data-layer="landmarks" class="rm-s-decoration" d="M{x},{end} V{far} H{x+28} V{end}"/>')
    s,c=re.subn(rf'<path id="stand-{n}" [^>]*/>',new,s); assert c==1
open(p,'w').write(s)
