import subprocess,sys
for g,n,b in [("north-passage","north",[("west",912,636,39,8),("east",969,636,39,8)]),
 ("northeast-passage","northeast",[("north",1340,720,8,39),("south",1340,777,8,39)]),
 ("southeast-passage","southeast",[("north",1340,1232,8,39),("south",1340,1289,8,39)])]:
    for s,x,y,w,h in b:
        subprocess.run([sys.executable,"svgq.py","add",g,f'<rect id="gate.{n}.{s}" data-layer="landmarks" class="rm-f-paper rm-s-building" x="{x}" y="{y}" width="{w}" height="{h}"/>'],check=True)
