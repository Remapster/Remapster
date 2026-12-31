import re
s=open('out/decor.svg').read()
def grp(i,body):
    global s
    s=re.sub(r'(<g id="%s"[^>]*>\n).*?(</g>)'%i,lambda m:m[1]+body+m[2],s,flags=re.S)
hall=''
hall+='<path id="stairs-platform" class="rm-s-stair" data-layer="stairs" d="%s"/>\n'%' '.join(f'M{x},1013 L{x},1035' for x in (664,669,674,679,684,689))
hall+='<circle id="platform-seal" class="rm-s-detail" data-layer="landmarks" cx="633" cy="1024" r="17"/>\n'
hall+='<circle id="platform-seal-inner" class="rm-s-detail" data-layer="landmarks" cx="633" cy="1024" r="9"/>\n'
for n,y in (('north',960),('south',1088)):
    hall+=f'<path id="machine-{n}" class="rm-f-paper rm-s-building" data-layer="landmarks" d="M910,{y-10} A19,19 0 1 0 910,{y+10}"/>\n'
    hall+=f'<circle id="machine-{n}-disc" class="rm-s-detail" data-layer="landmarks" cx="893" cy="{y}" r="12"/>\n'
grp('hall',hall)
grp('landing','<path id="stairs-landing" class="rm-s-stair" data-layer="stairs" d="%s"/>\n'%' '.join(f'M{x},1005 L{x},1043' for x in range(865,961,5)))
open('out/decor.svg','w').write(s)
