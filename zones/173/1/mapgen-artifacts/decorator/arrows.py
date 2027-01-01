p='out/decor.svg'; t=open(p).read(); K=.55
s=''
for i,X,Y,r in [('drop-gallery-west',380,1187,90),('drop-gallery-north',768,1057,90),('drop-gallery-south-west',772,1118,-90),('drop-gallery-south-east',896,1120,-90)]:
  assert i not in t
  s+=f'<use id="{i}" data-layer="decorations" href="#rm-one-way" x="{X-44*K:.1f}" y="{Y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({r} {X} {Y})"/>\n'
a='<g id="cavern" data-name="Cavern ledges">\n'
assert t.count(a)==1
open(p,'w').write(t.replace(a,a+s))
