trees=[ # area, id, x,y foot, scale, mirror
("north-glade","tree-1",716,725,1.08,0),("north-glade","tree-2",748,822,1.0,1),
("west-loop","tree-3",595,887,1.05,0),("west-loop","tree-4",785,917,.95,1),
("west-loop","tree-5",692,1045,1.1,1),("middle-glade","tree-6",820,1014,1.08,0),
("southwest-glade","tree-7",624,1164,1.05,1),("northeast-glade","tree-8",948,1008,1.0,0),
("northeast-glade","tree-9",1007,981,1.1,1),("northeast-glade","tree-10",1011,1048,.92,0),
("south-glade","tree-11",852,1301,1.05,0),("south-glade","tree-12",788,1392,1.08,1),
("south-glade","tree-13",851,1328,.9,1),("south-glade","tree-14",883,1368,.93,0),
("south-way","tree-15",975,1392,1.0,1),("south-way","tree-16",1069,1423,1.05,0),
("south-way","tree-17",1135,1397,.95,1),("center-east","tree-18",1197,1200,1.1,0),
("east-glade","tree-19",1326,1232,1.08,1),("east-glade","tree-20",1294,1303,.95,0),
("southeast-glade","tree-21",1328,1454,1.05,1),("southeast-glade","tree-22",1397,1461,1.0,0),
("southeast-glade","tree-23",1264,1551,1.08,0)]
import subprocess,sys
for a,i,x,y,s,m in trees:
    w,h=32*s,56*s
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    e=f'<use id="{i}" data-layer="decorations" href="#rm-conifer" x="{x-16*s:.1f}" y="{y-54*s:.1f}" width="{w:.1f}" height="{h:.1f}"{t}/>'
    r=subprocess.run(["./mgpy","svgq.py","add",a,e],capture_output=True,text=True)
    if r.returncode: print(i,r.stdout,r.stderr)
