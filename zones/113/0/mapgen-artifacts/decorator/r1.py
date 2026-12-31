import subprocess
K=.32
for id,x,y in (('one-way.east-ledge-north',1087,944),('one-way.east-ledge-south',1089,977)):
    s=f'<use id="{id}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:.2f}" y="{y-21*K:.2f}" width="{112*K:.2f}" height="{40*K:.2f}" transform="rotate(90 {x} {y})"/>'
    print(s); subprocess.run(['./mgpy','svgq.py','add','main-field',s],check=True)
