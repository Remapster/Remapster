import subprocess
H={'north-hall':((1024,576),(890,576)),'west-hall':((512,960),(512,1094)),'east-hall':((1536,960),(1536,826)),'south-west-hall':((768,1536),(902,1536)),'south-east-hall':((1280,1536),(1414,1536))}
for g,((x,y),(a,b)) in H.items():
    P=lambda i,j:f'{x+i} {y+j}'
    d=(f'M{P(-9,-10)} L{P(9,-10)} A6.5 6.5 0 1 1 {P(10,-9)} L{P(10,9)} A6.5 6.5 0 1 1 {P(9,10)} '
       f'L{P(-9,10)} A6.5 6.5 0 1 1 {P(-10,9)} L{P(-10,-9)} A6.5 6.5 0 1 1 {P(-9,-10)} Z')
    for s in (f'<path id="{g}.middle" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{d}"/>',
      f'<rect id="{g}.device" data-layer="decorations" class="rm-f-paper rm-s-decoration" x="{x-3}" y="{y-3}" width="6" height="6"/>',
      f'<circle id="{g}.arm-ring" data-layer="decorations" class="rm-f-paper rm-s-decoration" cx="{a}" cy="{b}" r="6"/>'):
        subprocess.run(['./mgpy','svgq.py','add',g,s],check=True)
