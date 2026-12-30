import subprocess
K=0.3
A={'nw':{'nw':(885,821,45),'sw':(885,843,-45),'se':(907,843,-135)},
'ne':{'ne':(1099,821,135),'se':(1099,843,-135),'sw':(1077,843,-45)},
'sw':{'nw':(885,1141,45),'sw':(885,1163,-45),'ne':(907,1141,135)},
'se':{'nw':(1077,1141,45),'ne':(1099,1141,135),'se':(1099,1163,-135)}}
for r,b in A.items():
  for c,(x,y,a) in b.items():
    s=f'<use id="drop-{r}-{c}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:.1f}" y="{y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({a} {x} {y})"/>'
    subprocess.run(['./mgpy','svgq.py','add','rotunda-'+r,s],check=True)
