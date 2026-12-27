import subprocess
def f(area,name,vert,a,b,n,lo,hi):
    for i in range(n):
        p=round(a+(b-a)*i/(n-1))
        x=(p,lo,p,hi) if vert else (lo,p,hi,p)
        subprocess.run(['./mgpy','svgq.py','add',area,f'<path id="stair-{name}-{i+1}" data-layer="stairs" class="rm-s-stair" d="M{x[0]},{x[1]} L{x[2]},{x[3]}"/>'],check=True)
f('north-hall','north',1,788,800,4,858,870)
f('south-hall','south',1,788,800,4,1114,1126)
f('east-corridor','upper',1,1045,1069,6,916,940)
f('east-corridor','middle',0,981,1005,6,1108,1132)
f('east-corridor','lower',1,1173,1197,6,1044,1068)
