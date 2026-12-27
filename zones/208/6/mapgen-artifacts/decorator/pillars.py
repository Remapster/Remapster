import subprocess
def run(*a): subprocess.run(["./mgpy","svgq.py",*a],check=True)
O=[(-3,-12),(6,-11),(12,-4),(11,5),(5,11),(-4,12),(-11,6),(-12,-4)]
I=[(-1,-6),(5,-4),(6,2),(1,6),(-5,4),(-6,-2)]
for n,cx,cy,f in (("north",1087,832,1),("south",1087,1216,-1)):
    run("rm","root-pillar-%s"%n,"root-pillar-%s-roots"%n)
    for s,P in (("",O),("-column",I)):
        d="M"+" L".join("%d,%d"%(cx+f*x,cy+y) for x,y in P)+" Z"
        run("add","caves",'<path id="root-pillar-%s%s" data-layer="decorations" class="rm-f-paper rm-s-decoration" d="%s"/>'%(n,s,d))
