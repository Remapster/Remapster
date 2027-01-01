import subprocess,sys
# id, area, name, orientation, wall centre, gap ends (after the 1.5 px square caps)
G=[("d4","sauromugue-champaign","h",547,541.5,546.5),("c7","fort","v",397,861.5,866.5),("c8","fort","v",398,957.5,962.5),("c10","fort","v",429,1341.5,1346.5)]
o=1.0
for k,a,d,c,p,q in G:
    for n,s in (("1",c-2.75),("2",c+1.25)):
        x0,x1,y0,y1=(p-o,q+o,s,s+1.5) if d=="h" else (s,s+1.5,p-o,q+o)
        xml=f'<path id="gate.{k}.{n}" data-layer="decorations" class="rm-f-ink" data-name="Shut gate" d="M{x0:g},{y0:g} L{x1:g},{y0:g} L{x1:g},{y1:g} L{x0:g},{y1:g} Z"/>'
        area=a if a!="fort" else "mountains"
        subprocess.run(["./mgpy","svgq.py","add",area,xml],check=True)
