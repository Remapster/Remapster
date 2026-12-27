import subprocess
def add(g,i,ls):
    d=' '.join(ls)
    subprocess.run(['./mgpy','svgq.py','add',g,f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>'],check=True)
v=lambda xs:[f'M{x},980 L{x},1004' for x in xs]
h=lambda ys:[f'M1076,{y} L1100,{y}' for y in ys]
add('stairs-west','stairs-west-upper',v(range(902,953,5)))
add('stairs-west','stairs-west-lower',v(range(837,888,5)))
add('stairs-east','stairs-east-upper',v(range(1096,1147,5)))
add('stairs-east','stairs-east-lower',v(range(1161,1212,5)))
add('entrance-corridor','stairs-corridor-lower',h(range(1230,1328,5)))
add('entrance-corridor','stairs-corridor-upper',h(range(1347,1360,5)))
