import re
p='out/decor.svg';s=open(p).read()
st={'tree-bare-1':(22,73,46,75),'tree-bare-2':(16.5,55,35,57)}
for i,fx,fy,h,k in [('tree.1',847,692,'tree-bare-1',.82),('tree.3',713,732,'tree-bare-2',1.05),('tree.7',1219,820,'tree-bare-2',1.08)]:
    ax,ay,w,H=[v*k for v in st[h]]
    s,n=re.subn(r'<use id="%s"[^>]*/>'%re.escape(i),f'<use id="{i}" data-layer="decorations" height="{H:.1f}" href="#rm-{h}" width="{w:.1f}" x="{fx-ax:.1f}" y="{fy-ay:.1f}"/>',s);assert n==1
assert '#rm-tree"' not in s
open(p,'w').write(s)
