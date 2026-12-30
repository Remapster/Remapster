"""Replace conifers by tree-giant and trunks (and ring conifers) by crystal-cluster.
Feet are read from the committed decor (git HEAD of the run start), so it can be rerun."""
import re,subprocess
BASE="c58157d"
src=subprocess.run(["git","show",BASE+":./out/decor.svg"],capture_output=True,text=True,check=True).stdout
FEET={}   # id -> (x,y,k,mirror) overrides
exec(open("scratch/override.py").read())
def use(i,href,x,y,k,m,w,h,ax,ay):
    t=f' transform="translate({2*x:g} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="decorations" href="#{href}" x="{x-ax*k:.1f}" y="{y-ay*k:.1f}" width="{w*k:.1f}" height="{h*k:.1f}"{t}/>'
RING={"tree-10","tree-13","tree-14"}
SHORT={2,5,6,9,15,18,26,28,34,36,37}
def tree(m):
    i=m[1]; x,y,w=float(m[2]),float(m[3]),float(m[4]); k=w/32
    X,Y=round(x+16*k),round(y+54*k); mir='scale(-1' in m[0]
    if i in RING: return use(i,"rm-crystal-cluster",*FEET.get(i,(X,Y,1.0,mir)),20,45,9.8,43)
    return use(i,"rm-tree-giant",*FEET.get(i,(X,Y,round(min(k,1.1),2),mir)),54,121,29.8,119)
def trunk(m):
    n=int(m[1]); X=int(m[2])+7; b=int(m[3]); tip=int(m[4])
    if n in SHORT: k=.92; Y=round(tip+41*k+.5)
    else: k=[1.0,.95,.92][n%3]; Y=b
    return use(f"trunk-{n}","rm-crystal-cluster",*FEET.get(f"trunk-{n}",(X,Y,k,n%2)),20,45,9.8,43)
s,a=re.subn(r'<use id="([\w-]+)"[^>]*href="#rm-conifer" x="([\d.]+)" y="([\d.]+)" width="([\d.]+)"[^>]*/>',tree,src)
s,b=re.subn(r'<path id="trunk-(\d+)"[^>]* d="M(\d+),(\d+) [^L]*L\d+,(\d+) [^>]*/>',trunk,s)
print(a,b); assert (a,b)==(24,37)
open("out/decor.svg","w").write(s)
