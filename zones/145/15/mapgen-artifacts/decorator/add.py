p='out/decor.svg'; s=open(p).read()
D='data-layer="decorations"'
ch=[]
for n,(x,y,w,h) in {'1':(788,786,6,4),'2':(799,784,6,4),'3':(807,786,6,4),'4':(784,794,4,6)}.items():
    ch.append(f'<rect id="basket-{n}" {D} class="rm-f-canopy rm-s-detail" x="{x}" y="{y}" width="{w}" height="{h}"/>')
for n,(x,y) in enumerate([(815,791),(786,804),(786,809),(792,815),(810,815),(815,808)],1):
    ch.append(f'<circle id="pot-{n}" {D} class="rm-f-ink_deco" cx="{x}" cy="{y}" r="2"/>')
stand=lambda i,x,y:f'<circle id="fire-stand-{i}" {D} class="rm-s-detail" cx="{x}" cy="{y}" r="3"/>\n<circle id="fire-stand-{i}-top" {D} class="rm-f-ink_deco" cx="{x}" cy="{y}" r="1"/>'
ch+=[stand('west',800,800),stand('east',864,800)]
ca=[f'<path id="rock-1" {D} class="rm-f-rock rm-s-decoration" d="M926,852 L928,849 L935,849 L937,852 L934,855 L929,855 Z"/>',stand('cave',865,864)]
for g,l in (('chambers',ch),('caves',ca)):
    a=s.index(f'<g id="{g}"'); a=s.index('\n',a)+1
    s=s[:a]+'\n'.join(l)+'\n'+s[a:]
open(p,'w').write(s)
