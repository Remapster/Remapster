import math,subprocess
c=[(872,984),(882,984),(892,982),(902,980.5),(920,979.5),(932,980),(945,981),(962,983)]
def off(d):
    out=[]
    for i,(x,y) in enumerate(c):
        a=c[max(i-1,0)];b=c[min(i+1,len(c)-1)];t=math.atan2(b[1]-a[1],b[0]-a[0])
        out.append(f"{x-d*math.sin(t):.0f},{y+d*math.cos(t):.0f}")
    return " ".join(out)
def ymid(x):
    for a,b in zip(c,c[1:]):
        if a[0]<=x<=b[0]: return a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])
ties=" ".join(f"M{x},{ymid(x)-7:.0f} V{ymid(x)+7:.0f}" for x in range(876,958,10))
E=[("tunnel",f'<path id="track-ties" data-layer="decorations" class="rm-s-detail" d="{ties}"/>'),
("tunnel",f'<polyline id="track-rail-n" data-layer="decorations" class="rm-s-detail" points="{off(-3)}"/>'),
("tunnel",f'<polyline id="track-rail-s" data-layer="decorations" class="rm-s-detail" points="{off(3)}"/>'),
("tunnel",'<path id="track-buffer" data-layer="decorations" class="rm-s-decoration" d="M962,975 V991"/>'),
("deck",'<rect id="crate-1" data-layer="decorations" class="rm-f-paper rm-s-decoration" x="1144" y="949" width="13" height="13"/>'),
("deck",'<rect id="crate-2" data-layer="decorations" class="rm-f-paper rm-s-decoration" x="1157" y="949" width="13" height="13"/>'),
("deck",'<polygon id="crate-3" data-layer="decorations" class="rm-f-paper rm-s-decoration" points="1161,1006 1170,1011 1165,1019 1156,1014"/>')]
for a,x in E: print(subprocess.run(["./mgpy","svgq.py","add",a,x],capture_output=True,text=True))
