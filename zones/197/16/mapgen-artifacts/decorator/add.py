import subprocess
for g,i,X,Y,K,A,m in [('north-tunnels','one-way.g6',931.2,804.4,.35,-74,-1),('south-tunnels','one-way.g9',867,1117.1,.45,44,1),('south-tunnels','one-way.h9',1051.6,1121.8,.45,31,1)]:
    t=f'rotate({A} {X} {Y})'+(f' translate(0 {round(2*Y,2)}) scale(1 -1)' if m<0 else '')
    u=f'<use href="#rm-one-way" id="{i}" data-layer="decorations" x="{round(X-44*K,2)}" y="{round(Y-21*K,2)}" width="{round(112*K,2)}" height="{round(40*K,2)}" transform="{t}"/>'
    subprocess.run(['./mgpy','svgq.py','add',g,u],check=True)
