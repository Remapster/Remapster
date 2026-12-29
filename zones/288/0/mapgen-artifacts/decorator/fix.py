import re
p="out/decor.svg"; s=open(p).read()
def tree(i,x,y,k,m):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-conifer" x="{x-16*k:.1f}" y="{y-54*k:.1f}" width="{32*k:.1f}" height="{56*k:.1f}"{t}/>'
for a in [("tree-11",849,1296,1.0,0),("tree-13",853,1331,.9,1)]:
    s,n=re.subn(rf'<use id="{a[0]}"[^>]*/>',tree(*a),s); assert n==1,a
open(p,"w").write(s)
