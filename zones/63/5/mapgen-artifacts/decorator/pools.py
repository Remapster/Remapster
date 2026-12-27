import re,subprocess
s=open('drawing.svg').read()
def d(i): return re.search(r'<path id="%s"[^>]* d="([^"]+)"'%i,s).group(1)
for n,i in enumerate("wall-t844ff wall-td67ba wall-t45bb2 wall-ta3f04 wall-5 wall-6 wall-t9f463".split(),1):
    p=d(i); print(i,p); extra=''
    if i=='wall-t9f463': p+=' '+d('wall-7'); extra=' fill-rule="evenodd"'; print(d('wall-7'))
    subprocess.run(['./mgpy','svgq.py','add','lebros-cavern','<path id="lava-pit-%d" data-layer="water" class="rm-f-canopy"%s d="%s"/>'%(n,extra,p)],check=True)
