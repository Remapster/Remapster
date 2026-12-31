import re,subprocess
s=open('out/decor.svg').read()
s,n=re.subn(r'<path id="ladder-[1-6]"[^>]*/>\n?','',s); print('removed',n)
open('out/decor.svg','w').write(s)
K=0.4
# middle of each ledge line (28-33); angle = direction from high floor to low
A=[('pit-hall-north','climb-1',888.5,774.5,135),('pit-hall-east','climb-2',1158.5,775.5,45),
('north-east-hall','climb-3',1414.5,632.5,-45),('west-hall-south','climb-4',390.5,1159.5,45),
('pit-hall-south','climb-5',889.5,1272.5,-135),('south-east-hall','climb-6',1414.5,1272.5,-45)]
for g,i,x,y,r in A:
    e=f'<use id="{i}" data-layer="decorations" href="#rm-two-way" x="{x-56*K:.1f}" y="{y-20*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({r} {x} {y})"/>'
    p=subprocess.run(['./mgpy','svgq.py','add',g,e],capture_output=True,text=True); print(p.stdout.strip(),p.stderr.strip())
