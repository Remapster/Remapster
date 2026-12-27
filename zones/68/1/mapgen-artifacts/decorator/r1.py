import re,subprocess,sys
p='out/decor.svg';s=open(p).read()
s=re.sub(r'<rect id="(block\.\w+)"[^>]*/>','',s)
s=re.sub(r'<use id="drop[^>]*/>\n?','',s); s=re.sub(r'<path id="block[^>]*/>\n?','',s)
s=re.sub(r'\n{2,}','\n',s)
s=re.sub(r'(<path id="water.west-pond"[^>]* d=")[^"]*',r'\1M716,1059 L716,1044 L734,1033 L742,1038 L746,1047 L745,1053 L741,1056 L735,1056 L731,1053 L727,1053 L722,1058 Z',s) if 0 else s
open(p,'w').write(s)
def add(g,x):subprocess.run(["./mgpy","svgq.py","add",g,x],check=True)
for n,x,y,dx,dy in(("nw",1040,1104,1,1),("ne",1072,1104,-1,1),("se",1072,1136,-1,-1),("sw",1040,1136,1,-1)):
    # outer corner (x,y) rounded
    d=f"M{x},{y+8*dy} L{x},{y+3*dy} Q{x},{y} {x+3*dx},{y} L{x+8*dx},{y} L{x+8*dx},{y+8*dy} Z"
    add("pit-platform",f'<path id="block.{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{d}"/>')
for n,x,y,a in(("great-cave",921,1050,int(sys.argv[1])),("north-east-chamber",1113,986,int(sys.argv[2])),("south-east-cave",1177,1050,int(sys.argv[3]))):
    add("caves",f'<use id="drop.{n}" data-layer="decorations" href="#rm-one-way" x="{x-40}" y="{y-19}" width="101" height="36" transform="rotate({a} {x} {y})"/>')
