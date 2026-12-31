import subprocess
A={}
def c(area,id,x,y,r,cls="rm-f-paper rm-s-building",lay="landmarks"):
    A.setdefault(area,[]).append(f'<circle id="{id}" data-layer="{lay}" class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')
for i,(x,y) in enumerate([(998,523),(1050,523),(1101,574),(1101,625),(1050,677),(998,677),(947,625),(947,574)],1): c("north-hall",f"column-north-{i}",x,y,6)
n=0
for y in (952,1016):
    for x in (858,934,986,1062,1114,1190):
        n+=1; c("central-hall",f"column-central-{n}",x,y,5)
for i,(x,y) in enumerate([(685,710),(622,773)],1):
    c("northwest-hall",f"column-northwest-{i}",x,y,3.5); c("northeast-hall",f"column-northeast-{i}",2048-x,y,3.5)
c("west-chamber","platform-ring-west",896,1521,19,"rm-s-detail"); c("east-chamber","platform-ring-east",1152,1521,19,"rm-s-detail")
for a,l in A.items():
    for s in l: subprocess.run(["./mgpy","svgq.py","add",a,s],check=True)
