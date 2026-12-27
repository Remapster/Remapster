import subprocess
# middle of the machine, direction of the opening (towards the arm)
R={'north-hall':(890,576,1,0),'west-hall':(512,1094,0,-1),'east-hall':(1536,826,0,1),'south-west-hall':(902,1536,-1,0),'south-east-hall':(1414,1536,-1,0)}
for g,(x,y,c,s) in R.items():
    P=lambda i,j:f'{x+i*c-j*s:g} {y+i*s+j*c:g}'
    d=(f'M{P(5,-3.5)} A6 6 0 1 0 {P(5,3.5)} M{P(-6,0)} L{P(-12,0)} M{P(3,-5)} L{P(6,-10)} M{P(3,5)} L{P(6,10)}')
    subprocess.run(['./mgpy','svgq.py','rm',f'{g}.arm-ring'],check=True)
    subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="{g}.arm-ring" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{d}"/>'],check=True)
