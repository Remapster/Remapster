import subprocess,json
K=0.3
A=[('hall-north-w',980,938,0),('hall-north-e',1004,960,180),('hall-south-w',980,1026,0),('hall-south-e',1004,1048,180),
('hall-west-n',940,980,90),('hall-west-s',960,1004,-90),('hall-east-n',1026,980,90),('hall-east-s',1046,1004,-90)]
for n,x,y,a in A:
  subprocess.run(['./mgpy','svgq.py','add','great-hall',f'<use id="drop-{n}" data-layer="decorations" href="#rm-one-way" x="{x-44*K:.1f}" y="{y-21*K:.1f}" width="{112*K:.1f}" height="{40*K:.1f}" transform="rotate({a} {x} {y})"/>'],check=True)
